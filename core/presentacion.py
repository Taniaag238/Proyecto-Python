"""Separar la obtención interna de pistas de su presentación narrativa."""
from story.evidence_catalog import EVIDENCIAS
from story.campaign import decision_actual

# Resultados con información concreta que antes se expresaba como registro.
REEMPLAZOS = {
    (2, 1): 'La fecha y el usuario son 17/10/1998 y V13_ADMIN.',
    (70, 1): 'Miguel se fija en la posición de la roca y el tronco antes de seguir.',
    (71, 0): 'Los dos destellos se repiten con una pausa irregular.',
    (72, 0): 'El número del sector es 04.',
    (76, 0): 'Las tres versiones no coinciden.',
    (79, 0): 'El cable se prolonga hacia la parte alta de la ladera.',
    (86, 1): 'La placa pertenece a una instalación auxiliar.',
    (89, 1): 'Hay rastros cuya antigüedad no puede determinar.',
    (92, 1): 'La flecha indica el sector 04.',
    (95, 0): 'El ritmo coincide con los dos tonos del resguardo.',
    (100, 1): 'Los compartimentos están numerados.',
    (106, 1): 'El ruido continúa sin un origen claro.',
    (108, 0): 'La observación humana parece modificar la señal.',
    (114, 0): 'El cable coincide con el trazado del plano.',
    (115, 1): 'La voz contradice lo que pueden comprobar a simple vista.',
    (117, 1): 'La flecha apunta hacia el camino que acaban de recorrer.',
    (119, 0): 'La torre sobresale entre las copas.',
    (124, 0): 'Miguel no recuerda haber escrito esa frase.',
    (125, 1): 'Las versiones no permiten identificar a un responsable.',
    (127, 0): 'Hay seis tarjetas y solo cinco ganchos.',
    (128, 0): 'La hora coincide con la del teléfono.',
    (139, 0): 'E. Vargas figura en la lista de guardia.',
    (140, 1): 'El portón no permite llegar a la carretera.',
    (142, 0): 'La voz no basta como credencial.',
    (156, 0): 'Las fechas corresponden al periodo de las pruebas.',
    (156, 1): 'Los nombres corresponden al personal de la instalación.',
    (156, 2): 'La autorización procede de Samuel.',
    (166, 0): 'Samuel autorizó continuar la prueba.',
    (171, 1): 'El paso está obstruido.',
    (185, 1): 'La advertencia distingue el canal exterior de la fuente.',
    (197, 1): 'Los recuerdos no coinciden por completo.',
    (214, 0): 'Las fechas de la pantalla no coinciden con el presente.',
    (218, 1): 'La alteración podría afectar la percepción, no el espacio físico.',
    (233, 0): 'El reloj del teléfono sigue avanzando.',
    (234, 0): 'El informe describe recuerdos inducidos, no viajes en el tiempo.',
    (260, 1): 'La escalera desemboca en una puerta exterior.',
    (292, 0): 'Miguel mantiene la distancia mientras observa la antena.',
}

# Solo se ocultan frases de resultado que describen el acto de archivar, no los
# hechos, diálogos, efectos o decisiones. El guardado conserva el texto original.
PREFIJOS = ('Conserva ', 'Conservan ', 'Registra ', 'Registran ', 'Documenta ',
            'Documentan ', 'Anota ', 'Anotan ', 'Fotografía ', 'Fotografían ',
            'Guarda ', 'Guardan ', 'Captan ', 'Captura ')

def resultado_visible(estado, tiene_imagen):
    if not estado.pendiente or not estado.historial:
        return estado.resultado
    i = estado.historial[-1]['opcion']
    n = estado.indice + 1
    # Las fichas obtenidas se conservan incluso al cargar un guardado antiguo.
    efectos = decision_actual(estado)[3][i][2]
    claves = set(efectos.get('evidencias', ()))
    claves.update(k for k in estado.evidencias if k in EVIDENCIAS
                  and EVIDENCIAS[k]['decision'] == n
                  and EVIDENCIAS[k]['condicion'].startswith(chr(65+i)+':'))
    claves.intersection_update(estado.evidencias)
    if not claves or any(tiene_imagen(k) for k in claves):
        return estado.resultado
    partes = estado.resultado.split('\n\n')
    primero = partes[0]
    if (n, i) in REEMPLAZOS:
        primero = REEMPLAZOS[n, i]
    elif primero.startswith(PREFIJOS) and '\n' not in primero:
        primero = ''
    return '\n\n'.join(filter(None, [primero, *(p for p in partes[1:] if p not in (
        'Miguel guarda una nota.', 'Miguel anota lo escuchado.', 'Miguel fotografía la etiqueta.',
        'Miguel: Mejor guardar estos datos por si sirven después.',
    ))]))
