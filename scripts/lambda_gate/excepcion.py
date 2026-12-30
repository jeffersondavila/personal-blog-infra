"""Excepción aprobada para desplegar Task/033 con hallazgos conocidos y sin corregir.

El 2026-12-29 el propietario aceptó el riesgo de los hallazgos de Pillow, de Terraform y del
provider de AWS que S-09 ya aceptaba en CI, solo para las dos fases de esa tarea. Aceptar no es
corregir: siguen presentes y el gate los imprime en cada ejecución.

Un hallazgo pasa solo si se cumple todo:

1. la fase es una de `FASES`;
2. coincide campo por campo con la lista del artefacto, y el artefacto es el del SHA-256 anotado;
3. no ha pasado su último día (UTC);
4. S-09 lo sigue aceptando hoy para ese mismo artefacto, con sus propias reglas y fechas.

La lista está escrita aquí a propósito. Ampliar S-09 no amplía lo que se puede desplegar, y
retirar allí una aceptación también la retira aquí.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
import json
from pathlib import Path
import subprocess
import sys

from scripts.security import vulnerability_gate as s09

from .plan import GateError, require

FASES = frozenset({"actualizacion-lambda", "api"})


@dataclass(frozen=True)
class Excepcion:
    """Hallazgos admitidos en un artefacto exacto hasta el final del día `vence` (UTC)."""

    clave_s09: str
    sha256: str
    vence: date
    hallazgos: frozenset[tuple[str, ...]]


EXCEPCIONES = {
    # CVE, paquete, versión instalada y versión corregida. pip-audit no publica la gravedad.
    "lock": Excepcion(
        "requirements.lock", "0ade5176f705c424633c514cc868cd383fef18e8f260fce1b18ac8a32b6d78f3", date(2027, 1, 9),
        frozenset({("CVE-2026-137940", "pillow", "13.0.0", "")}),
    ),
    # La identidad de S-09: CVE, paquete, gravedad, versión instalada, versión corregida, binario y ruta.
    "terraform": Excepcion(
        "terraform", "4638628058e71a55212b1c563712eac03b902128f40740f3dc8174df12135061", date(2027, 1, 31),
        frozenset({
            ("CVE-2026-97044", "stdlib", "HIGH", "v1.26.10", "1.26.12, 1.27.5", "terraform", ""),
            ("CVE-2026-97048", "stdlib", "HIGH", "v1.26.10", "1.26.12, 1.27.5", "terraform", ""),
            ("CVE-2026-97049", "stdlib", "HIGH", "v1.26.10", "1.26.12, 1.27.5", "terraform", ""),
            ("CVE-2026-97053", "stdlib", "HIGH", "v1.26.10", "1.26.12, 1.27.5", "terraform", ""),
            ("CVE-2026-97044", "golang.org/x/net", "HIGH", "v0.62.0", "0.64.0", "terraform", ""),
            ("CVE-2026-116591", "github.com/klauspost/compress", "HIGH", "v1.19.1", "1.20.2", "terraform", ""),
        }),
    ),
    "provider": Excepcion(
        "provider-aws", "2ffb6b2caaf320b61b406cff192d6e4303b64e32990b69384a056fe5af3d015b", date(2027, 1, 31),
        frozenset({
            ("CVE-2026-97044", "stdlib", "HIGH", "v1.27.3", "1.26.12, 1.27.5", "terraform-provider-aws_v6.72.0_x5", ""),
            ("CVE-2026-97048", "stdlib", "HIGH", "v1.27.3", "1.26.12, 1.27.5", "terraform-provider-aws_v6.72.0_x5", ""),
            ("CVE-2026-97049", "stdlib", "HIGH", "v1.27.3", "1.26.12, 1.27.5", "terraform-provider-aws_v6.72.0_x5", ""),
            ("CVE-2026-97050", "stdlib", "HIGH", "v1.27.3", "1.27.5", "terraform-provider-aws_v6.72.0_x5", ""),
            ("CVE-2026-97053", "stdlib", "HIGH", "v1.27.3", "1.26.12, 1.27.5", "terraform-provider-aws_v6.72.0_x5", ""),
            ("CVE-2026-97044", "golang.org/x/net", "HIGH", "v0.62.0", "0.64.0", "terraform-provider-aws_v6.72.0_x5", ""),
        }),
    ),
}


def _baseline(infra: Path) -> dict:
    return json.loads((infra / "security/vulnerability-baseline.json").read_text(encoding="utf-8"))


def _comprobar(fase: str, artefacto: str, sha256: str | None, hallazgos: set[tuple[str, ...]], codigo: str) -> Excepcion:
    """Reglas 1 a 3. `codigo` es el del bloqueo ordinario: el de cualquier hallazgo fuera de la lista."""
    excepcion = EXCEPCIONES.get(artefacto)
    require(fase in FASES and excepcion is not None and hallazgos and hallazgos <= excepcion.hallazgos, codigo)
    require(sha256 == excepcion.sha256, "EXCEPCION_OTRO_ARTEFACTO")
    require(s09._hoy() <= excepcion.vence, "EXCEPCION_VENCIDA")
    return excepcion


def _imprimir(excepcion: Excepcion, hallazgos: set[tuple[str, ...]]) -> None:
    for hallazgo in sorted(hallazgos):
        print(f"ACEPTADO TEMPORALMENTE, NO CORREGIDO (vence después del {excepcion.vence} UTC): "
              + " | ".join(filter(None, (excepcion.clave_s09, *hallazgo))))


def admitir_en_binario(fase: str, infra: Path, artefacto: str, sha256: str | None, accionables: list[dict]) -> None:
    """Hallazgos HIGH o CRITICAL con corrección publicada, según Trivy."""
    hallazgos = {s09.identidad(hallazgo) for hallazgo in accionables}
    excepcion = _comprobar(fase, artefacto, sha256, hallazgos, "TRIVY_ACCIONABLES")
    aceptados = [
        hallazgo for entrada in _baseline(infra)["images"]
        if entrada["key"] == excepcion.clave_s09 and entrada["expected_sha256"] == sha256
        for hallazgo in entrada["accepted_findings"]
    ]
    try:
        for hallazgo in aceptados:
            s09.validar_aceptacion_temporal(excepcion.clave_s09, hallazgo)
    except s09.GateError:
        raise GateError("EXCEPCION_SIN_S09") from None
    require(hallazgos <= {s09.identidad(hallazgo) for hallazgo in aceptados}, "EXCEPCION_SIN_S09")
    _imprimir(excepcion, hallazgos)


def admitir_en_dependencias(fase: str, backend: Path, informe: Path, sha256: str, dependencias: list[dict]) -> None:
    """Hallazgos de pip-audit, de cualquier gravedad. La regla 4 la aplica el control S-09 del backend."""
    hallazgos = {
        ("+".join(sorted(i for i in {uno["id"], *uno["aliases"]} if i.startswith("CVE-"))) or uno["id"],
         dependencia["name"].lower(), dependencia["version"], ", ".join(uno["fix_versions"]))
        for dependencia in dependencias for uno in dependencia["vulns"]
    }
    excepcion = _comprobar(fase, "lock", sha256, hallazgos, "PIP_AUDIT_INCOMPLETO_O_CON_HALLAZGOS")
    control = subprocess.run(
        [sys.executable, "-E", "-s", "-B", "-m", "scripts.auditar_dependencias", "lock", excepcion.clave_s09, str(informe), "1"],
        capture_output=True, timeout=90, cwd=backend,
    )
    require(control.returncode == 0, "EXCEPCION_SIN_S09")
    _imprimir(excepcion, hallazgos)
