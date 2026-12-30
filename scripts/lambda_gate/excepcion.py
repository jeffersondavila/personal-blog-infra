"""Excepción aprobada para los dos cambios de Task/034 con hallazgos conocidos y sin corregir.

El 2026-12-30 el propietario aceptó (DH-034-11) el riesgo de los hallazgos de Terraform y del provider
de AWS que S-09 ya acepta en CI, solo para el aviso por correo y para una actualización de la Lambda.
Aceptar no es corregir: siguen presentes y el gate los imprime en cada ejecución. Pillow no está
incluido: se despliega con su versión corregida. La excepción de Task/033 ya se usó.

Un hallazgo pasa solo si se cumple todo:

1. la fase es una de `FASES`;
2. coincide campo por campo con la lista del artefacto, y el artefacto es el del SHA-256 anotado;
3. no ha pasado su último día (UTC);
4. S-09 lo sigue aceptando hoy para ese mismo artefacto, con sus propias reglas y fechas.

En `actualizacion-lambda` hay una quinta, que comprueba el gate al leer el plan: el ZIP que se sustituye
es el de Task/033. Desplegado otro, la excepción ya se usó. La de `aviso-api` se agota sola: el tópico
solo se crea una vez.

La lista está escrita aquí a propósito. Ampliar S-09 no amplía lo que se puede desplegar, y
retirar allí una aceptación también la retira aquí.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
import json
from pathlib import Path

from scripts.security import vulnerability_gate as s09

from .plan import GateError, require

FASES = frozenset({"actualizacion-lambda", "aviso-api"})
#: El ZIP desplegado hoy, que la única actualización admitida sustituye.
ZIP_DE_TASK033 = "b3f16353c535c147425ded1d5395bc0ece40eadf4a5fe32fb3f5c1636d606b63"


@dataclass(frozen=True)
class Excepcion:
    """Hallazgos admitidos en un artefacto exacto hasta el final del día `vence` (UTC)."""

    clave_s09: str
    sha256: str
    vence: date
    hallazgos: frozenset[tuple[str, ...]]


EXCEPCIONES = {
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
