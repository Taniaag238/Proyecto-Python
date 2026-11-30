import json
from pathlib import Path
from dataclasses import asdict
from core.game_engine import GameState
from story.campaign import DECISIONES
from story.estado_bosque import recuperar_estado_bosque
from story.future_rules import MUERTES
RUTA=Path.home()/'.frecuencia_muerta'/'capitulo1.json'
def guardar(estado, ruta=RUTA):
    ruta=Path(ruta); ruta.parent.mkdir(parents=True,exist_ok=True)
    temporal=ruta.with_suffix('.tmp'); temporal.write_text(json.dumps({'version':1,'estado':asdict(estado)},ensure_ascii=False,indent=2),encoding='utf-8'); temporal.replace(ruta)
def cargar(ruta=RUTA):
    datos=json.loads(Path(ruta).read_text(encoding='utf-8'))
    if datos['version']!=1: raise ValueError('Versión incompatible')
    valores = datos['estado']
    if {'lesiones', 'cansancio', 'orientacion'} - valores.keys():
        recuperar_estado_bosque(valores)
    estado=GameState(**valores)
    fin = len(DECISIONES)
    if not 0<=estado.indice<=fin or len(estado.historial)!=estado.indice+int(estado.pendiente) or (estado.indice==fin and estado.pendiente): raise ValueError('Partida inválida')
    for numero, paso in enumerate(estado.historial, 1):
        if paso['id'] != f'DEC-{numero:03}' or not 0 <= paso['opcion'] < len(DECISIONES[numero - 1][3]):
            raise ValueError('Historial de decisiones inválido')
    for numero, persona in MUERTES.items():
        confirmado = 'muerte_' + persona.lower() in estado.flags
        if (not estado.vivos[persona]) != confirmado or (confirmado and len(estado.historial) < numero):
            raise ValueError('Supervivencia incompatible con el historial')
    return estado
