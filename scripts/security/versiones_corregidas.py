"""Dice si ya salieron versiones oficiales corregidas de Pillow, Terraform y el provider de AWS.

Uso: python -B scripts/security/versiones_corregidas.py
Solo lectura: consulta PyPI, HashiCorp y GitHub sin credenciales, y no escribe nada.
Los requisitos de Terraform y del provider salen de sus aceptaciones en el baseline de S-09.
Que una version cumpla no basta para adoptarla. Deciden Trivy y pip-audit:
docs/runbooks/adoptar-versiones-corregidas.md.

Codigo de salida: 0, las tres cumplen; 1, falta alguna; 2, no se pudo comprobar.
"""

import json
import re
import sys
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PILLOW_AFECTADA = "13.0.0"
#: Clave del baseline -> nombre visible y producto de HashiCorp.
PRODUCTOS = {"terraform": ("Terraform", "terraform"), "provider-aws": ("Provider de AWS", "terraform-provider-aws")}
PLATAFORMAS = {("linux", "amd64"), ("windows", "amd64")}
RUEDA_DE_LAMBDA = re.compile(r"-cp312-cp312-manylinux\S*x86_64\.whl$")


class SinComprobar(Exception):
    """Una respuesta que no se entiende nunca cuenta como version corregida."""


def leer(url):
    with urllib.request.urlopen(url, timeout=20) as respuesta:
        return respuesta.read()


def numero(version):
    partes = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)", version)
    if not partes:
        raise SinComprobar(f"version que no se puede comparar: {version!r}")
    return tuple(map(int, partes.groups()))


def corregida(version, correcciones):
    """`correcciones` trae una version por rama: cuenta la de la misma rama, o una rama posterior a todas."""
    propia, ramas = numero(version), [numero(una.strip()) for una in correcciones.split(",")]
    misma = [una for una in ramas if una[:2] == propia[:2]]
    return any(propia >= una for una in misma) if misma else propia > max(ramas)


def candidatas(publicadas, fijada):
    """La mas nueva de la misma version mayor y la mas nueva de la rama fijada."""
    actual = numero(fijada)
    nuevas = [una for una in publicadas if re.fullmatch(r"\d+\.\d+\.\d+", una) and numero(una) > actual]
    mayores = [una for una in nuevas if numero(una)[0] == actual[0]]
    rama = [una for una in mayores if numero(una)[:2] == actual[:2]]
    return sorted({max(grupo, key=numero) for grupo in (mayores, rama) if grupo}, key=numero, reverse=True)


def version_del_modulo(go_mod, modulo):
    """Version que se compila, o None si el modulo ya no se usa."""
    nombre = re.escape(modulo)
    if re.search(rf"^\s*(?:replace\s+)?{nombre}(?:\s+v\S+)?\s+=>", go_mod, re.M):
        raise SinComprobar(f"{modulo} esta sustituido en go.mod")
    versiones = set(re.findall(rf"^\s*(?:require\s+)?{nombre}\s+(v\S+)", go_mod, re.M))
    if len(versiones) > 1 or not re.search(r"^module\s+\S+", go_mod, re.M):
        raise SinComprobar("go.mod no tiene el formato esperado")
    return versiones.pop() if versiones else None


def revisar_hashicorp(producto, fijada, hallazgos, leer):
    publicaciones = json.loads(leer(f"https://api.releases.hashicorp.com/v1/releases/{producto}?limit=20"))
    adoptables = [una["version"] for una in publicaciones
                  if not una["is_prerelease"] and una["license_class"] == "oss" and una["status"]["state"] == "supported"
                  and PLATAFORMAS <= {(b["os"], b["arch"]) for b in una["builds"]}]
    if not publicaciones:
        raise SinComprobar("HashiCorp no devolvio ninguna version")
    exigencias = {}
    for hallazgo in hallazgos:
        exigencias.setdefault(hallazgo["package"], set()).add(hallazgo["fixed_version"])
    for version in candidatas(adoptables, fijada):
        fuente = f"https://raw.githubusercontent.com/hashicorp/{producto}/v{version}/"
        go, go_mod = leer(fuente + ".go-version").decode().strip(), leer(fuente + "go.mod").decode()
        faltan = []
        for paquete, correcciones in sorted(exigencias.items()):
            usada = go if paquete == "stdlib" else version_del_modulo(go_mod, paquete)
            if usada is None or all(corregida(usada, una) for una in correcciones):
                continue
            minimas = {una.strip() for grupo in correcciones for una in grupo.split(",")}
            minimas = sorted((m for m in minimas if all(corregida(m, una) for una in correcciones)), key=numero)
            nombre = "Go" if paquete == "stdlib" else paquete
            faltan.append(f"{nombre} {usada.removeprefix('v')}; hace falta al menos {' o '.join(minimas)}")
        yield version, faltan


def revisar_pillow(leer):
    publicadas = json.loads(leer("https://pypi.org/pypi/pillow/json"))["releases"]
    if PILLOW_AFECTADA not in publicadas:
        raise SinComprobar("PyPI no devolvio las versiones esperadas")
    adoptables = [version for version, archivos in publicadas.items() if any(not uno["yanked"] for uno in archivos)]
    for version in candidatas(adoptables, PILLOW_AFECTADA):
        datos = json.loads(leer(f"https://pypi.org/pypi/pillow/{version}/json"))
        avisos = [uno for uno in datos["vulnerabilities"] if not uno.get("withdrawn")]
        faltan = [f"PyPI le atribuye {', '.join(uno['aliases'] or [uno['id']])}" for uno in avisos]
        if not any(RUEDA_DE_LAMBDA.search(uno["filename"]) and not uno["yanked"] for uno in datos["urls"]):
            faltan.append("no hay paquete para Lambda (Python 3.12, Linux x86_64)")
        yield version, faltan


def ejecutar(baseline, leer=leer):
    pendientes = [("Pillow", PILLOW_AFECTADA, lambda: revisar_pillow(leer))]
    nuevas = adoptadas = sin_comprobar = 0
    for entrada in baseline["images"]:
        if entrada["key"] not in PRODUCTOS:
            continue
        nombre, producto = PRODUCTOS[entrada["key"]]
        fijada, hallazgos = entrada["reference"].rpartition(":")[2], entrada["accepted_findings"]
        if not hallazgos:
            print(f"{nombre} {fijada}: ya adoptada, sin hallazgos aceptados")
            adoptadas += 1
            continue
        pendientes.append((nombre, fijada, lambda p=producto, f=fijada, h=hallazgos: revisar_hashicorp(p, f, h, leer)))
    for nombre, fijada, revisar in pendientes:
        try:
            resultados = list(revisar())
        except (OSError, ValueError, KeyError, TypeError, AttributeError, SinComprobar) as error:
            print(f"{nombre}: NO SE PUDO COMPROBAR ({type(error).__name__}: {error})")
            sin_comprobar += 1
            continue
        if not resultados:
            print(f"{nombre}: no hay ninguna posterior a la {fijada}")
        for version, faltan in resultados:
            print(f"{nombre} {version}: {'NO CUMPLE' if faltan else 'CUMPLE'}")
            for motivo in faltan:
                print(f"  - {motivo}")
        nuevas += any(not faltan for _, faltan in resultados)
    print(f"Cumplen {nuevas + adoptadas} de 3.")
    if nuevas:
        print("Como adoptarlas: docs/runbooks/adoptar-versiones-corregidas.md")
    return 2 if sin_comprobar else 0 if nuevas + adoptadas == 3 else 1


if __name__ == "__main__":
    sys.exit(ejecutar(json.loads((RAIZ / "security/vulnerability-baseline.json").read_text(encoding="utf-8"))))
