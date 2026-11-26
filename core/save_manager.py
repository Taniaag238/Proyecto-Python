import json
from pathlib import Path
from dataclasses import asdict
from core.game_engine import GameState
RUTA=Path.home()/'.frecuencia_muerta'/'capitulo1.json'
def guardar(estado, ruta=RUTA):
    ruta=Path(ruta); ruta.parent.mkdir(parents=True,exist_ok=True)
    temporal=ruta.with_suffix('.tmp'); temporal.write_text(json.dumps({'version':1,'estado':asdict(estado)},ensure_ascii=False,indent=2),encoding='utf-8'); temporal.replace(ruta)
def cargar(ruta=RUTA):
    datos=json.loads(Path(ruta).read_text(encoding='utf-8'))
    if datos['version']!=1: raise ValueError('Versión incompatible')
    estado=GameState(**datos['estado'])
    if not 0<=estado.indice<=60 or len(estado.historial)!=estado.indice+int(estado.pendiente) or (estado.indice==60 and estado.pendiente): raise ValueError('Partida inválida')
    return estado
