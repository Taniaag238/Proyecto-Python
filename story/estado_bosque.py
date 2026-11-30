"""Consecuencias de juego asociadas a las decisiones del bosque."""
from dataclasses import replace


LESIONES = {'lesion_miguel_leve': 'Miguel', 'lesion_fernanda_leve': 'Fernanda'}
RUMBOS = {
    'ruta_incierta': 'sin_confirmar',
    'ruta_riesgosa': 'arriesgada',
    'desorientacion_bosque': 'desorientado',
    **dict.fromkeys((
        'acceso_alto', 'desvio_marcado', 'rumbo_por_terreno', 'marcas_confirmadas',
        'ruta_bosque_verificada', 'cable_lado_alto', 'pisadas_seguras',
        'sector_cinta_acotado', 'acceso_relevo_orientado',
    ), 'orientado'),
}


def estado_para_narrativa(estado):
    # La escena consulta estos flags como estado actual. El guardado conserva su historial.
    flags_activos = {
        'fatiga_bosque': bool(estado.cansancio),
        'desorientacion_bosque': estado.orientacion == 'desorientado',
        'ruta_riesgosa': estado.orientacion == 'arriesgada',
    }
    flags_activos.update({flag: nombre in estado.lesiones for flag, nombre in LESIONES.items()})
    flags = [flag for flag in estado.flags if flag not in flags_activos]
    flags.extend(flag for flag, activo in flags_activos.items() if activo)
    return replace(estado, flags=flags)


def aplicar_consecuencias(estado, opcion, efectos):
    numero = estado.indice + 1
    flags = efectos.get('flags', ())
    # Tras el rescate, recuperar equipo exige esfuerzo si Miguel sigue afectado.
    if numero == 85 and 'bateria_recuperada' in flags:
        estado.estabilidad -= int(bool(estado.cansancio))
        if estado.lesiones.get('Miguel') in ('leve', 'atendida_parcial'):
            estado.estabilidad -= 2
    for flag in flags:
        if flag in RUMBOS:
            estado.orientacion = RUMBOS[flag]
        if flag in LESIONES:
            estado.lesiones[LESIONES[flag]] = 'leve'
    if 'fatiga_bosque' in flags:
        estado.cansancio = 1
    if numero == 83:
        if opcion == 2:
            estado.cansancio = 0
        tratamiento = tratamiento_de(flags)
        if tratamiento:
            estado.lesiones = dict.fromkeys(estado.lesiones, tratamiento)


def tratamiento_de(flags):
    if 'lesion_atendida' in flags:
        return 'atendida'
    if 'lesion_atendida_parcial' in flags:
        return 'atendida_parcial'
    return None


def recuperar_estado_bosque(datos):
    """Migra guardados v1 que solo registraban flags e historial."""
    flags = datos.get('flags', ())
    historial = {paso['id']: paso['opcion'] for paso in datos.get('historial', ())}
    tratamiento = tratamiento_de(flags) or 'leve'
    datos.setdefault('lesiones', {
        nombre: tratamiento for flag, nombre in LESIONES.items() if flag in flags
    })
    datos.setdefault('cansancio', int('fatiga_bosque' in flags and historial.get('DEC-083') != 2))
    rumbo = 'sin_confirmar'
    for numero, efecto_por_opcion in (
        (67, ('ruta_incierta', 'acceso_alto', 'desvio_marcado')),
        (71, (None, 'desorientacion_bosque', 'rumbo_por_terreno')),
        (72, (None, 'marcas_confirmadas', None)),
        (75, ('ruta_bosque_verificada', 'ruta_riesgosa', 'ruta_bosque_verificada')),
        (78, (None, 'ruta_bosque_verificada', 'desorientacion_bosque')),
        (79, (None, 'cable_lado_alto', None)),
        (80, ('ruta_bosque_verificada' if 'cable_lado_alto' in flags else None,
              None, 'ruta_bosque_verificada')),
        (81, ('pisadas_seguras', None, None)),
        (88, ('sector_cinta_acotado', 'acceso_relevo_orientado', None)),
    ):
        opcion = historial.get(f'DEC-{numero:03}')
        if opcion in (0, 1, 2):
            flag = efecto_por_opcion[opcion]
            if flag in flags:
                rumbo = RUMBOS[flag]
    datos.setdefault('orientacion', rumbo)
