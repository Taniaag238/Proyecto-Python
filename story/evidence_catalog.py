"""Metadatos de las evidencias de los capítulos III–X."""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
with (RAIZ / 'EVIDENCIAS.json').open(encoding='utf-8-sig') as archivo:
    EVIDENCIAS = {ficha['clave']: ficha for ficha in json.load(archivo)}


def es_documento(clave):
    return EVIDENCIAS.get(clave, {}).get('clase') == 'documento'


def archivo_disponible(ficha):
    ruta = RAIZ / ficha['archivo']
    return ruta if ruta.is_file() else None
