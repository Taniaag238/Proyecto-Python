"""Resource selection; decision indices are zero based."""
from dataclasses import replace
from pathlib import Path

from story.campaign import CAPITULOS, DECISIONES, DECISIONES_POR_CAPITULO, INICIO_III, INICIO_IV
from story.chapter_03 import FONDOS
from story.future_rules import corte_activo
from story.evidence_catalog import EVIDENCIAS as CATALOGO_RECURSOS, archivo_disponible

DIRECTORIO_FONDOS = Path(__file__).resolve().parents[1] / 'assets' / 'backgrounds'
FONDOS_PROVISIONALES = {
    'forest_service_trail': 'forest_red_light',
    'forest_maintenance_sign': 'forest_red_light',
    'forest_footprints': 'forest_red_light',
    'forest_fork': 'forest_red_light',
    'forest_repeated_mark': 'forest_red_light',
    'forest_fallen_pole': 'forest_red_light',
    'forest_landslide': 'road_landslide',
    'forest_ravine': 'road_landslide',
    'forest_maintenance_shelter': 'cabin_exterior',
    'shelter_interior': 'basement_interior',
    'shelter_recent_note': 'basement_documents',
    'bosque': 'forest_red_light',
    'puente': 'road_landslide',
    'resguardo': 'cabin_exterior',
    'relevo_exterior': 'cabin_exterior',
    'relevo_interior': 'basement_interior',
    'relevo_archivo': 'basement_documents',
    'perimeter_forest': 'forest_red_light',
    'perimeter_slope': 'road_landslide',
    'perimeter_guardhouse': 'basement_interior',
    'perimeter_fence': 'cabin_exterior',
    'perimeter_gate': 'cabin_exterior',
    'v13_exterior': 'cabin_exterior_dark',
    'v13_perimeter': 'cabin_exterior_dark',
    'service_road': 'road',
    'v13_archive': 'basement_documents',
    'v13_reserved_archive': 'basement_documents',
    'v13_time_archive': 'basement_terminal',
    'v13_control': 'basement_terminal',
    'v13_observation': 'basement_terminal',
    'v13_distribution': 'basement_terminal',
    'v13_test_chamber': 'basement_interior',
    'v13_lobby': 'basement_interior',
    'v13_blind_room': 'basement_interior',
    'v13_corridor': 'cabin_hallway_dark',
    'v13_archive_corridor': 'cabin_hallway_dark',
    'v13_emergency_corridor': 'cabin_hallway_dark',
    'v13_flooded_corridor': 'cabin_hallway_dark',
}
FONDOS_EXTERIORES = {
    'bosque', 'puente', 'relevo_exterior', 'perimeter_forest', 'perimeter_slope',
    'perimeter_fence', 'perimeter_gate', 'v13_exterior', 'v13_perimeter', 'service_road',
}
EXTERIORES_DIURNOS_V13 = {126, *range(130, 136), *range(137, 151)}


FONDOS_NUEVOS = {
    clave: fondo
    for fondo, claves in {
        'forest_day': ('forest_service_trail', 'forest_maintenance_sign', 'forest_footprints',
                       'forest_fork', 'forest_repeated_mark', 'forest_fallen_pole',
                       'forest_landslide', 'forest_ravine', 'bosque', 'puente',
                       'perimeter_forest', 'perimeter_slope', 'service_road'),
        'relay_exterior': ('forest_maintenance_shelter', 'resguardo', 'relevo_exterior'),
        'relay_interior': ('shelter_interior', 'shelter_recent_note', 'relevo_interior', 'relevo_archivo'),
        'station_exterior': ('perimeter_fence', 'perimeter_gate', 'v13_exterior', 'v13_perimeter'),
        'station_archive': ('v13_archive', 'v13_reserved_archive', 'v13_time_archive'),
        'station_control': ('v13_control', 'v13_distribution', 'v13_observation'),
        'station_chamber': ('v13_test_chamber',),
        'station_corridor': ('perimeter_guardhouse', 'v13_lobby', 'v13_blind_room', 'v13_corridor', 'v13_archive_corridor',
                             'v13_emergency_corridor', 'v13_flooded_corridor'),
    }.items()
    for clave in claves
}
AUDIOS_POR_DECISION = {}
for ficha in CATALOGO_RECURSOS.values():
    if ficha['tipo'] == 'audio' and ficha['multimedia_prioritario']:
        AUDIOS_POR_DECISION.setdefault(ficha['decision'], []).append(ficha)


def eventos_nuevos(estado, evidencias_nuevas=()):
    eventos = []
    for ficha in AUDIOS_POR_DECISION.get(estado.indice + 1, ()):
        clave = ficha['clave']
        fase = ficha['reproduccion']
        if fase == 'al entrar en la escena':
            if estado.pendiente or (clave == 'traslado_pendiente' and not estado.inventario.get('radio_onda_corta')):
                continue
        elif fase == 'al obtener la evidencia':
            if not estado.pendiente or clave not in evidencias_nuevas or clave not in estado.evidencias:
                continue
            if ficha['condicion'][0] != chr(65 + estado.historial[-1]['opcion']):
                continue
        else:
            continue
        ruta = archivo_disponible(ficha)
        if ruta:
            eventos.append(ruta.stem)
    return eventos

def fondo_disponible(fondo):
    if (DIRECTORIO_FONDOS / f'{fondo}.png').is_file():
        return fondo
    nuevo = FONDOS_NUEVOS.get(fondo)
    if nuevo and (DIRECTORIO_FONDOS / f'{nuevo}.png').is_file():
        return nuevo
    return FONDOS_PROVISIONALES.get(fondo, fondo)


BACKGROUNDS=['cabin_computer']*6+['cabin_kitchen']*3+['cabin_computer','cabin_living_room','cabin_bedroom','cabin_hallway','cabin_basement','cabin_living_room','cabin_living_room','cabin_kitchen','cabin_living_room','cabin_living_room','cabin_living_room','cabin_living_room','cabin_exterior','cabin_living_room','cabin_living_room','cabin_hallway','cabin_living_room','cabin_stairs','cabin_tv','cabin_tv','cabin_tv','cabin_exterior']
def resources(s, *, limite=len(DECISIONES), evidencias_nuevas=()):
    n=s.indice; o=s.historial[-1]['opcion'] if s.pendiente else -1
    numero = n + 1
    if n == limite:
        fondo, oscuro, _, _ = resources(replace(s, indice=n - 1, pendiente=False))
        return fondo, oscuro, [], []
    dark=n>=22 and not s.generador_encendido
    if n >= INICIO_IV:
        indice = min(n, len(DECISIONES) - 1)
        capitulo, local = divmod(indice, DECISIONES_POR_CAPITULO)
        fondo = CAPITULOS[capitulo].FONDOS[local]
        ambiente = 'forest_wind' if fondo in FONDOS_EXTERIORES else 'basement_ambience'
        fondo = fondo_disponible(fondo)
        if numero in EXTERIORES_DIURNOS_V13 and (DIRECTORIO_FONDOS / 'station_exterior_day.png').is_file():
            fondo = 'station_exterior_day'
        if 291 <= numero <= 295 and corte_activo(s.flags):
            # Cerca del portón aún se ve la torre. En la vía de servicio queda atrás.
            fondo = 'station_tower_off' if numero < 295 and (DIRECTORIO_FONDOS / 'station_tower_off.png').is_file() else 'forest_day'
        antes_del_alba = numero >= 291 and fondo == 'forest_day'
        return fondo, antes_del_alba, [ambiente], eventos_nuevos(s, evidencias_nuevas)
    if n >= INICIO_III:
        local = n - INICIO_III
        fondo = FONDOS[local]
        if fondo in ('shelter_interior', 'shelter_recent_note'):
            fondo = 'basement_interior'
        if local == 10:  # DEC-071: ya amaneció; la luz roja se describe en la narración.
            fondo = 'forest_day'
        if 80 <= numero <= 85 and (DIRECTORIO_FONDOS / 'forest_slope.png').is_file():
            fondo = 'forest_slope'
        if fondo == 'forest_maintenance_shelter' and (DIRECTORIO_FONDOS / 'maintenance_shelter.png').is_file():
            fondo = 'maintenance_shelter'
        if local < 6:
            return fondo_disponible(fondo), dark, ['cabin_ambience', 'rain_light' if local >= 3 else 'rain_heavy'], eventos_nuevos(s, evidencias_nuevas)
        events = ['radio_interference'] if local == 7 and o in (0, 1) and s.inventario.get('radio_onda_corta') else []
        if local == 20 and o < 0:
            events = ['landslide']
        ambiente = 'basement_ambience' if fondo in ('shelter_interior', 'shelter_recent_note', 'basement_interior') else 'forest_wind'
        return fondo_disponible(fondo), False, [ambiente], events + eventos_nuevos(s, evidencias_nuevas)
    if n>=30:
        bg='cabin_living_room'
        if n==30 and o in (0,1): bg='cabin_exterior'
        if n==31 and 'inspeccion_entrada' not in s.flags: bg='road_landslide'
        if n==32: bg='forest_red_light'
        if n==40: bg='basement_stairs'
        if 41<=n<=45: bg='basement_documents' if n==42 else 'basement_interior'
        if 46<=n<=55: bg='basement_terminal'
        if n==56: bg='cabin_window_shadow'
        if n in (57,58): bg='cabin_front_door_dark'
        if n==59: bg='cabin_living_room'
        if n==59 and 'bateria_desconectada' in s.flags: bg='cabin_tv'
        loops=['cabin_ambience','rain_heavy']
        if bg in ('cabin_exterior','road_landslide','forest_red_light'): loops=['forest_wind','rain_heavy']
        if 40<=n<=55: loops=['basement_ambience']
        if 47<=n<=55 or (n==46 and o>=0):
            if not (n==55 and o==1): loops.append('terminal_hum')
        if 47<=n<=54 and not (n==50 and o==2) and 'altavoz_silenciado' not in s.flags: loops.append('radio_static')
        if s.generador_encendido and not 40<=n<=55: loops.append('generator')
        events=[]
        if o<0:
            events={30:['landslide','miguel_echo'],47:['channel_lock'],48:['operator_first'],49:['operator_identification'],50:['operator_1998'],51:['operator_elena'],52:['elena_warning'],53:['terminal_miguel'],57:['three_knocks'],58:['lorenzo_echo'],59:['terminal_final_tone']}.get(n,[])
        else:
            events={ (46,0):['terminal_start'],(46,1):['terminal_start'],(46,2):['terminal_start'],(50,1):['radio_interference'],(51,0):['operator_elena_repeat'],(54,0):['hidden_voice']}.get((n,o),[])
        if n==51 and o<0 and 'receptor_interrumpido' in s.flags:
            events=['terminal_start',*events]
        if n==53 and 'altavoz_silenciado' in s.flags:
            events=[]
        # New backgrounds already depict nighttime or dim interiors.
        return bg,dark and bg=='cabin_living_room',loops,events
    bg=BACKGROUNDS[n]
    if n==11 and o in (1,2): bg='cabin_stairs'
    if n==23 and o==0: bg='generator_shed'
    if n==21: bg='cabin_living_room'
    if n==26 and o==2: bg='cabin_living_room'
    if n==30: bg='cabin_living_room'
    if n==23 and o==0: dark=False
    loops=['cabin_ambience']
    if bg in ('cabin_exterior','generator_shed'): loops=['forest_wind']
    if n<6 or (n==9 and s.estado_computadora=='encendida'): loops.append('computer_hum')
    if 17<=n<=20: loops.append('rain_light')
    if n>=21: loops.append('rain_heavy')
    if n>=23 and s.generador_encendido: loops.append('generator')
    if n==25 and o!=2: loops.append('radio_static')
    if 27<=n<=29: loops.append('tv_static')
    events=[]
    if o<0:
        events={4:['prueba_04'],5:['terminal_alert'],21:['thunder'],22:['power_outage','whisper_miguel'],24:['tania_echo'],26:['footsteps'],27:['tv_glitch'],28:(['tv_glitch'] if 'prediccion_alterada' in s.flags else ['glass_break','tv_glitch']),29:['emergency_alert'],30:['landslide','miguel_echo']}.get(n,[])
    else:
        if n<6 or n==9: events.append('computer_click')
        if (n==1 and o==2) or (n==2 and o==0): events.append('computer_error')
        if n==4 and o==0: events.append('prueba_04_replay')
        if n==13 and o==2: events.append('door_rattle')
        if n==23 and o==0: events.append('generator_start')
        if n==24 and o==2: events.append('miguel_imitation')
        if n==25 and o in (0,1): events.append(['radio_warning','radio_protocol'][o])
        if n==27 and o==2: events.append('tv_glitch')
        if n==25 and o==0 and 'protocolo_emergencia_v13' in s.evidencias: events.append('radio_extra')
        if n==25 and o==0 and s.exposicion>=20: events.append('whisper_miguel')
        if n==22 and o==2 and 'eco_respondido' in s.flags: events.append('eco_pregunta')
        if n in (24,28) and o in ((2,) if n==24 else (0,)) and 'eco_respondido' in s.flags: events.append('eco_gracias')
    return bg,dark,loops,events
