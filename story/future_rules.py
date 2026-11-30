"""Continuidad de las decisiones 091–300."""
from copy import deepcopy
from story.narrativa_revisada import TEXTOS

RESCATES = {
    135: ('Lorenzo', 'rescate_lorenzo', 'cooperacion_lorenzo'),
    194: ('Fernanda', 'rescate_fernanda', 'contacto_fernanda'),
    230: ('Alonso', 'rescate_alonso', 'contacto_alonso'),
    256: ('Tania', 'rescate_tania', 'contacto_tania'),
}
MUERTES = {numero: datos[0] for numero, datos in RESCATES.items()} | {300: 'Miguel'}
PRIORIDADES = {
    91: {'objetivo_cinta_relevo': 'buscar el relevo', 'objetivo_cinta_reagrupar': 'reorganizarse',
         'objetivo_cinta_registro': 'revisar el registro'},
    121: {'objetivo_proteger_cinta': 'proteger la cinta', 'objetivo_salida_v': 'buscar salida',
          'objetivo_v13_v': 'investigar V-13'},
    151: {'objetivo_comunicaciones': 'buscar comunicaciones', 'objetivo_archivo': 'buscar archivo',
          'objetivo_evacuacion': 'buscar salida'},
    181: {'objetivo_aislar': 'aislar la señal', 'objetivo_prueba': 'buscar pruebas',
          'objetivo_retirada': 'evacuar'},
    211: {'objetivo_tiempo': 'buscar el archivo de tiempo', 'objetivo_salida_viii': 'verificar la salida',
          'objetivo_silencio': 'evitar pantallas'},
    241: {'objetivo_carta': 'buscar la carta', 'objetivo_control_ix': 'buscar control',
          'objetivo_evacuacion_ix': 'preparar evacuación'},
    271: {'objetivo_contener_x': 'contener primero', 'objetivo_evacuacion_x': 'evacuar primero',
          'objetivo_verificar_x': 'verificar identidad'},
}

DESCANSOS = {(93, 1), (224, 0), (261, 2)}
RUTAS_CONFIRMADAS = {'rumbo_iv', 'paso_seguro_iv', 'puente_seguro', 'rumbo_v13',
                     'ruta_segura_vii', 'rumbo_viii', 'salida_verificada', 'paso_final_seguro'}


def corte_activo(flags):
    return 'principal_detenido' in flags and 'reactivacion_final' not in flags


def herida_activa(estado, persona):
    return estado.lesiones.get(persona) in ('leve', 'atendida_parcial')


def aplicar_continuidad(estado, opcion, efectos):
    n = estado.indice + 1
    flags = set(efectos.get('flags', ()))
    if 'fatiga_iv' in flags:
        estado.cansancio = min(2, estado.cansancio + 1)
    if (n, opcion) in DESCANSOS:
        estado.cansancio = max(0, estado.cansancio - 1)
    if 'revision_vi' in flags:
        for persona in estado.lesiones:
            if estado.vivos.get(persona) and estado.lesiones[persona] == 'leve':
                estado.lesiones[persona] = 'atendida_parcial'
    if flags & RUTAS_CONFIRMADAS or (n, opcion) == (117, 2):
        estado.orientacion = 'orientado'
    elif 'riesgo_puente' in flags or (n, opcion) in {(221, 2), (223, 2), (287, 2)}:
        estado.orientacion = 'desorientado'
    if n == 102:
        estado.inventario['cinta_04'] = 1
        estado.portador_cinta = 'Tania' if opcion == 1 else 'Miguel'
    if n == 112:
        estado.portador_cinta = ('Miguel', 'Tania', 'Alonso')[opcion]
    if n + 1 in RESCATES and estado.portador_cinta == RESCATES[n + 1][0]:
        estado.portador_cinta = 'Miguel'


# Intervenciones personales. Las voces imitadas, archivos e imágenes se conservan.
def adaptar(estado, decisiones, inicio):
    n = estado.indice + 1
    titulo, hora, texto, base = decisiones[n - inicio]
    texto = TEXTOS.get(n, texto)
    opciones = list(deepcopy(base))
    f = set(estado.flags)
    vivos = estado.vivos
    acompanantes = [persona for persona, presente in vivos.items() if presente and persona != 'Miguel']

    def cambiar(i, etiqueta=None, resultado=None, efectos=None):
        a, b, c = opciones[i]
        opciones[i] = (a if etiqueta is None else etiqueta, b if resultado is None else resultado,
                       c if efectos is None else efectos)

    def flag(i, valor):
        opciones[i][2].setdefault('flags', []).append(valor)

    def muerte(i, persona):
        flag(i, 'muerte_' + persona.lower())
        opciones[i][2]['vivos'] = {**vivos, persona: False}
        resultado = opciones[i][1].rstrip('.') + '. '
        if persona == 'Miguel':
            cambiar(i, resultado=resultado + 'Las lesiones sufridas al cruzar el mecanismo de la cámara empeoran en la vía de servicio. Miguel no sobrevive al peligro de la cámara.')
        else:
            detalle = {
                'Lorenzo': 'Desde el lateral firme, Miguel ve cómo la plataforma se desploma con Lorenzo. Al alcanzar un punto desde el que puede verlo, comprueba que no respira.',
                'Fernanda': 'Desde el paso lateral, Miguel ve a Fernanda atrapada por el mecanismo. Cuando logra acercarse, comprueba que no respira.',
                'Alonso': 'Desde el paso seco, Miguel ve a Alonso arrastrado contra la puerta. Cuando logra alcanzarlo, comprueba que no respira.',
                'Tania': 'Desde el acceso lateral, Miguel alcanza a Tania tras el cierre del mecanismo. Comprueba que no respira.',
            }[persona]
            cambiar(i, resultado=detalle + f' {persona} ha muerto.')

    prioridad = next((v for k, v in PRIORIDADES.get(n, {}).items() if k in f), None)
    if prioridad:
        texto += '\nLa prioridad acordada fue ' + prioridad + '.'

    if n in (193, 229, 255):
        persona = RESCATES[n + 1][0]
        texto += '\n' + {
            193: 'Fernanda queda del lado de la cámara.',
            229: 'Alonso queda del lado del corredor inundado.',
            255: 'Tania queda del lado del archivo.',
        }[n]
        if estado.portador_cinta == persona:
            for i, (_, resultado, _) in enumerate(opciones):
                cambiar(i, resultado=f'{persona} deja la cinta con Miguel antes de separarse. {resultado}')
    if n in RESCATES:
        persona, seguro, cooperacion = RESCATES[n]
        preparado = bool({seguro, cooperacion} & f)
        contacto = cooperacion in f
        dificultad = (5 if estado.cansancio else 0) + (5 if herida_activa(estado, persona) else 0)
        umbral = 45 + dificultad - (5 if contacto else 0)
        if preparado and estado.confianza.get(persona, 50) >= umbral:
            cambiar(1, resultado=f'La cooperación permite que {persona} regrese')
            flag(1, opciones[0][2]['flags'][0])
        else:
            muerte(1, persona)
        muerte(2, persona)

    if n == 91:
        if estado.cansancio:
            texto += '\nEl cansancio obliga a dosificar el esfuerzo.'
        if any(vivos.get(p) and herida_activa(estado, p) for p in estado.lesiones):
            texto += '\nLas heridas condicionan el ritmo.'
    if n == 92 and not ({'placa_sector_04', 'poste_comunicaciones', 'esquema_instalaciones'} & set(estado.evidencias)):
        cambiar(0, 'Comprobar el código de la flecha', 'Acotan el sector con la referencia visible')
    if n == 94:
        cambiar(1, resultado='Identifican los tablones dañados y cruzan por el rodeo firme')
    if n == 94 and (estado.cansancio or herida_activa(estado, 'Miguel') or estado.orientacion == 'desorientado'):
        opciones[2][2]['estabilidad'] -= 2
    if n == 98:
        cambiar(2, 'Relacionar el traslado', 'Relacionan lo leído en el resguardo con el estuche')
    if n == 103:
        cambiar(1, resultado='Guardan la cinta mientras comprueban si pueden reproducirla fuera del circuito')
    if n == 106:
        texto = ('Alonso ya ha detenido el aparato. ' if len(estado.historial) >= 105 and estado.historial[104]['opcion'] == 2 else 'Alonso detiene el aparato. ') + texto
    if n == 115 and estado.portador_cinta:
        cambiar(0, resultado=f'{estado.portador_cinta} comprueba que la cinta sigue a salvo')
    if n == 117 and not (estado.inventario.get('mapa_sector_v13') or 'ev077_plano_del_enlace' in estado.evidencias):
        cambiar(0, 'Recordar el plano del relevo', 'Contrastan la flecha con el trazado que vieron allí')
    if n in (136, 231, 257, 290):
        texto += '\nPresentes: ' + ', '.join(p for p, vivo in vivos.items() if vivo) + '.'
    if n == 154:
        texto += ' La enfermería queda junto al único paso despejado hacia las otras salas. Antes de cruzarla, Miguel decide qué buscar primero.'
        cambiar(0, 'Priorizar el archivo', 'Buscarán los expedientes después de atravesar la enfermería.')
        cambiar(1, 'Priorizar el control', 'Buscarán los mandos; el paso hacia control atraviesa la enfermería.')
        cambiar(2, 'Priorizar la revisión de heridas', 'Se detendrán en la enfermería para comprobar su estado.')
    if n == 155:
        prioridad = next((mensaje for clave, mensaje in (
            ('ruta_archivo', 'De camino al archivo, atraviesan la enfermería.'),
            ('ruta_control', 'El acceso directo a control está obstruido; pasan por la enfermería hacia el corredor del archivo.'),
            ('ruta_enfermeria', 'Tal como acordaron, se detienen primero en la enfermería.')) if clave in f), '')
        texto = prioridad + ' ' + texto
    if n == 156 and 'ruta_control' in f:
        texto = 'El corredor hacia control pasa junto al archivo. Antes de seguir, Miguel se detiene ante los expedientes que podrían explicar los mandos. ' + texto
    if n == 164:
        if 'transcripcion_cinta' not in f:
            cambiar(1, 'Recordar la advertencia', 'Recuerdan lo que oyeron en el relevo')
        cambiar(0, 'Mantener la cinta fuera del circuito', 'Evitan conectarla al reproductor de control')
    if n == 181 and any(vivos.get(p) and herida_activa(estado, p) for p in estado.lesiones):
        texto += '\nLas lesiones sin curación completa obligan a reducir el ritmo.'
    if n == 185:
        texto += ('\n[Alonso]: La señal no debe salir del complejo.' if vivos.get('Alonso')
                  else '\nMiguel recuerda la advertencia de Alonso.')
    if n == 204 and 'repetidor_aislado' in f:
        texto = 'Una frase conocida vuelve a sonar: «Observación en curso». El corte parcial no ha eliminado la fuente.'
    if n == 204 and 'repetidor_aislado' not in f:
        texto = 'Una frase conocida vuelve a sonar: «Observación en curso». El repetidor sigue activo.'
    if n == 219 and 'prediccion_alterada' in f:
        texto += '\nMiguel recuerda que le pidió a Alonso que dejara el vaso sobre la mesa.'
    if n == 221:
        cambiar(0, resultado='El recuento en el corredor aclara quién está realmente presente')
        ausente = next((p for p, presente in vivos.items() if not presente), None)
        if ausente:
            texto += f' La imagen muestra a {ausente}. Su ausencia física sigue confirmada.'
    if n == 252:
        cambiar(0, resultado='Miguel recuerda a Tania que la voz no demuestra que Elena siga viva.' if vivos.get('Tania') else 'Miguel no confunde la voz con una prueba de supervivencia de Elena.')
    if n == 261 and not estado.inventario.get('linterna'):
        cambiar(0, 'Reservar la luz disponible', 'Preparan la salida con la iluminación que queda')
    if n == 273 and 'salida_senal_bloqueada' in f:
        titulo = 'El canal aislado'
        texto = 'El canal exterior sigue aislado. La consola permite comprobar ese aislamiento antes de intentar el cierre principal.'
        cambiar(2, 'Dejar el aislamiento como está', 'El canal sigue aislado', {})
    if n == 277:
        texto = 'Una imagen de Miguel pide abrir el canal exterior. Miguel reconoce su rostro, pero no recuerda haber dado esa orden.'
    if n == 278:
        from story import chapter_03
        eleccion = next((paso['opcion'] for paso in estado.historial if paso['id'] == 'DEC-061'), None)
        if eleccion in (0, 1, 2):
            frase = chapter_03.DECISIONES[0][3][eleccion][1].replace('[Miguel]', '[Voz de Miguel]')
            texto += '\n' + frase
    if n == 280 and 'proximidad_final' not in f:
        cambiar(2, 'Observar desde el corredor', 'La distancia impide el contacto sostenido directo', {'exposicion': 3})
    elif n == 280 and estado.exposicion + opciones[2][2]['exposicion'] >= 65:
        flag(2, 'observacion_final_intensa')
    if n == 282:
        if all(vivos.values()):
            texto = 'La señal promete devolver a quienes faltan si permanece encendida. Miguel repasa el recuento: los cinco siguen con vida.'
            cambiar(0, resultado='Rechazan la oferta: el recuento contradice a la voz')
        cambiar(2, resultado='Aceptan la oferta y dejan la señal activa por el momento')
    if n == 284:
        for i, requisitos in enumerate((
            {'plan_remoto', 'control_remoto', 'manual_corte', 'aislamiento_preparado'},
            {'plan_local', 'corte_principal_preparado', 'cierre_local'},
        )):
            if f & requisitos:
                flag(i, 'principal_detenido')
                cambiar(i, resultado='La consola acepta la orden. Falta comprobar el estado del transmisor')
            else:
                flag(i, 'corte_fallido')
                cambiar(i, resultado='La orden no se confirma; falta preparación')
    if n in (285, 292):
        i = 0 if n == 285 else 2
        if corte_activo(f):
            cambiar(i, resultado='Confirman que el transmisor se ha detenido')
        else:
            cambiar(i, resultado='Comprueban que el transmisor continúa activo',
                    efectos={'flags': ['principal_activo_confirmado']})
    if n == 292:
        texto += ('\nLa luz está apagada.' if corte_activo(f) else '\nLa luz sigue encendida.')
    if n == 294:
        texto += '\nUna voz desde la estación pronuncia el nombre de Miguel.'
    if n == 286 and not corte_activo(f):
        cambiar(2, 'Intentar reactivar', 'El circuito ya está activo', {'exposicion': 6})
    if n in (281, 290, 293):
        i = 1 if n == 290 else 0
        flag(i, 'identidad_verificada')
        cambiar(i, resultado='Contrastan posiciones y recuerdos antes de seguir')
    if n in (274, 295):
        i = 2
        if 'salida_senal_bloqueada' in f:
            cambiar(i, resultado='El aislamiento impide que salga la emisión')
        elif not corte_activo(f):
            flag(i, 'senal_propagada')
            cambiar(i, resultado='La emisión sale por el canal exterior')
        else:
            cambiar(i, resultado='El transmisor detenido no sostiene la señal')
    if n == 289:
        texto = ('El mecanismo de la puerta sigue moviéndose por su alimentación auxiliar. '
                 'El paso hacia la cámara es peligroso incluso si la emisión ha cesado. '
                 'Miguel puede salir por el corredor firme o arriesgarse a revisar el acceso local.')
        if 'riesgo_miguel' in f:
            cambiar(2, 'Volver hacia la cámara', 'Miguel vuelve al acceso local. Al retirarse, el mecanismo lo golpea; consigue llegar al corredor, pero queda herido.')
        else:
            cambiar(2, 'Acercarse a la cámara', 'Miguel se desvía hacia el acceso local. Al retirarse, el mecanismo lo golpea; consigue llegar al corredor, pero queda herido.')
        cambiar(0, resultado='Miguel toma el corredor firme sin acercarse al mecanismo.')
        cambiar(1, resultado='Miguel permanece del lado seguro y facilita el paso de quienes siguen con él.')
    if n == 282 and not acompanantes:
        cambiar(0, resultado='Miguel rechaza la oferta: una voz no puede devolver a sus amigos.')
        cambiar(2, resultado='Miguel acepta la oferta y deja la señal activa por el momento.')
    if n == 300 and 'riesgo_muerte_miguel' in f:
        texto += ' Las lesiones del acceso local han empeorado durante la marcha; Miguel apenas puede mantenerse en pie.'
    if n == 300 and 'riesgo_muerte_miguel' in f and not {'miguel_a_salvo', 'ayuda_final'} & f:
        for i in range(len(opciones)):
            muerte(i, 'Miguel')
    # Etiquetas concretas: la acción es comprensible sin anunciar almacenamiento.
    etiqueta_registro = {160: 'Observar el fotograma', 166: 'Examinar la orden de Samuel', 170: 'Examinar el nombre borrado', 182: 'Observar el reflejo', 184: 'Comparar la voz', 189: 'Escuchar el llamado', 200: 'Examinar el nombre duplicado', 202: 'Comprobar el cambio de sonido', 209: 'Escuchar la frase de Miguel', 212: 'Comparar la frase repetida', 214: 'Examinar las fechas', 217: 'Comparar la conversación', 220: 'Examinar la invitación', 221: 'Observar la figura en pantalla', 226: 'Comparar las dos advertencias', 227: 'Examinar la orden de evacuación', 232: 'Escuchar la predicción', 239: 'Escuchar la repetición', 243: 'Examinar la última ubicación', 245: 'Escuchar la negativa de Samuel', 248: 'Examinar la promesa de ayuda', 252: 'Escuchar la voz de Elena', 264: 'Escuchar la llamada', 268: 'Examinar el aviso de cierre', 270: 'Repasar la advertencia', 273: 'Comprobar el estado del canal', 274: 'Escuchar la promesa de rescate', 277: 'Examinar el rostro en pantalla', 278: 'Escuchar el recuerdo', 281: 'Examinar la evaluación de identidad', 282: 'Escuchar la oferta', 286: 'Escuchar el retorno de la voz', 294: 'Escuchar la última voz'}
    if n in etiqueta_registro:
        for i, (etiqueta, _, _) in enumerate(opciones):
            if etiqueta == "Registrar":
                cambiar(i, etiqueta_registro[n])
    if not acompanantes:
        texto, opciones = adaptar_miguel_solo(n, texto, opciones)
    # No atribuir intervenciones reales ni confianza a personas fallecidas.
    for persona, vivo in vivos.items():
        if vivo:
            continue
        etiqueta_viva = f'[{persona}]:'
        segmentos = texto.replace(' ' + etiqueta_viva, '\n' + etiqueta_viva).splitlines()
        texto = '\n'.join('Miguel recuerda a ' + persona + '.' if linea.startswith(etiqueta_viva)
                          else linea for linea in segmentos)
        for i, (etiqueta, resultado, efectos) in enumerate(opciones):
            if persona in efectos:
                efectos.pop(persona)
                if persona in etiqueta:
                    etiqueta = 'Comprobar por cuenta propia'
                if persona in resultado:
                    resultado = 'Miguel realiza la comprobación sin contar con quien falta.'
                opciones[i] = (etiqueta, resultado, efectos)
    return titulo, hora, texto, tuple(opciones)


def adaptar_miguel_solo(n, texto, opciones):
    escenas = {
        263: 'Miguel busca cómo verificar el estado desde una zona segura.',
        271: texto.replace('Miguel llega al corredor', 'Miguel llega solo al corredor', 1),
        290: texto.replace('Miguel comprueba quién logró salir de control',
                           'Miguel comprueba que logró salir solo de control', 1),
    }
    cambios = {
        (257, 1): ('Revisar la copia de respaldo', 'Miguel identifica qué información necesita para preparar la salida.'),
        (263, 0): ('Comprobar desde zona segura', 'Miguel identifica una referencia independiente para comprobar el cierre.'),
        (281, 0): ('Contrastar hechos y posiciones', 'Miguel contrasta sus recuerdos con referencias físicas'),
        (290, 1): ('Comprobar su posición', 'Miguel comprueba su posición y la secuencia de hechos'),
        (293, 0): ('Verificar el paso', 'Miguel contrasta el recorrido con referencias físicas'),
        (265, 1): ('Repasar la regla de identificación', 'Miguel recuerda que una voz familiar no basta para confirmar una identidad.'),
        (266, 0): ('Recordar a los demás', 'Recupera la calma'),
        (267, 0): ('Avanzar con cautela', 'Mantiene a la vista el regreso'),
        (270, 2): ('Priorizar la verificación de identidad', 'Miguel decide contrastar sus recuerdos y referencias antes de salir.'),
        (271, 1): ('Registrar las ausencias', 'Confirma el recuento'),
        (259, 2): ('Dar por cierta la sospecha', 'La duda debilita su juicio'),
        (287, 0): ('Mantener el rumbo', 'Sigue el corredor de emergencia'),
        (288, 1): ('Coordinar el paso con la puerta', 'Prepara el cruce'),
        (289, 1): ('Ponerse a cubierto', 'Miguel se aparta del mecanismo y espera a que el paso quede libre.'),
        (291, 2): ('Esperar en el portón', 'Mantiene el portón a la vista'),
        (293, 1): ('Cruzar con cautela', 'Mantiene el rumbo'),
        (295, 1): ('Esperar en zona segura', 'Permanece a cubierto'),
        (297, 1): ('Recordar en voz alta', 'Encuentra consuelo'),
    }
    texto = escenas.get(n, texto).replace('El grupo contrasta', 'Miguel contrasta').replace(
        'El grupo revisa energía disponible', 'Miguel revisa la energía disponible')
    return texto, [(*cambios.get((n, i), (etiqueta, resultado_individual(resultado))), efectos)
                   for i, (etiqueta, resultado, efectos) in enumerate(opciones)]


VERBOS_GRUPO = {
    'Abren': 'Abre', 'Aceptan': 'Acepta', 'Aplican': 'Aplica', 'Bloquean': 'Bloquea',
    'Confirman': 'Confirma', 'Conservan': 'Conserva', 'Comprueban': 'Comprueba',
    'Evitan': 'Evita', 'Fijan': 'Fija', 'Identifican': 'Identifica', 'Intentan': 'Intenta',
    'Interrumpen': 'Interrumpe', 'Mantienen': 'Mantiene', 'Marcan': 'Marca',
    'No confirman': 'No confirma', 'No obtienen': 'No obtiene', 'Preparan': 'Prepara',
    'Priorizan': 'Prioriza', 'Protegen': 'Protege', 'Recuperan': 'Recupera',
    'Reducen': 'Reduce', 'Registran': 'Registra', 'Renuncian': 'Renuncia',
    'Respetan': 'Respeta', 'Restablecen': 'Restablece', 'Se desvían': 'Se desvía',
}


def resultado_individual(texto):
    for plural, singular in VERBOS_GRUPO.items():
        if texto.startswith(plural + ' ') or texto == plural:
            return singular + texto[len(plural):]
    return texto


def desenlace(estado):
    f = set(estado.flags)
    detenido = corte_activo(f)
    sustitucion = (not detenido and {'proximidad_final', 'observacion_final_intensa'} <= f
                   and estado.vivos['Miguel']
                   and not {'identidad_verificada', 'sesion_cerrada', 'aislar_contacto'} & f)
    if sustitucion:
        titulo = 'EL ECO CRUZA EL UMBRAL'
    elif 'senal_propagada' in f:
        titulo = 'LA SEÑAL CONTINÚA'
    elif detenido and 'corte_verificado' in f:
        titulo = 'FRECUENCIA MUERTA'
    elif detenido:
        titulo = 'SILENCIO INCIERTO'
    else:
        titulo = 'V-13 SIGUE ACTIVA'
    presentes = ', '.join(p for p, vivo in estado.vivos.items() if vivo) or 'Nadie'
    ausentes = ', '.join(p for p, vivo in estado.vivos.items() if not vivo) or 'Ninguno'
    from story.profundidad import epilogo
    return '\n'.join((titulo, epilogo(estado, titulo), f'Supervivientes: {presentes}.', f'Fallecidos: {ausentes}.'))
