"""Continuidad emocional y epílogos; no modifica efectos ni el formato de guardado."""

REACCIONES_RESCATE = {
    136: ('Lorenzo', 'Miguel recuerda la cena y las ganas de Lorenzo de descubrir algo nuevo. '
          'Por un instante quiere señalarle el camino que acaba de encontrar. '
          'Le cuesta aceptar que ya no harán juntos el camino de vuelta.'),
    195: ('Fernanda', 'Miguel busca por costumbre a Fernanda para comprobar que nadie se ha quedado atrás. '
          'Esta vez le toca a él mirar hacia el final de la fila. Le pesa que ella ya no esté para hacer lo mismo por él.'),
    231: ('Alonso', 'Miguel se vuelve hacia el lugar donde esperaba encontrar a Alonso. '
          'Echa de menos que alguien le discuta la primera explicación. '
          'Antes de seguir, se obliga a distinguir lo que vio de lo que solo supone.'),
    257: ('Tania', 'Miguel piensa en la respuesta que Tania vino a buscar. '
          'Tiene delante las palabras de Elena y ya no puede compartirlas con ella.'),
}

SECUELAS_CAMARA = {
    290: 'Está fuera de la cámara, pero el zumbido que sintió allí sigue en sus oídos. '
         'Haber alcanzado el corredor no ha borrado el golpe que recibió al retirarse.',
    291: 'Al llegar al portón, tiene que cerrar la mano dos veces antes de que ceda el temblor.',
    293: 'Al acercarse al límite del perímetro, le cuesta sentir las puntas de los dedos. '
         'Miguel sigue atento al terreno para no perder el paso.',
    295: 'En la vía de servicio, la respiración se le entrecorta incluso cuando se detiene. '
         'Espera a que se calme y puede volver a moverse, aunque el alivio dura poco.',
    298: 'Mientras ordena los hechos para el informe, Miguel pierde el hilo a mitad de una frase. '
         'Vuelve al último detalle que recuerda con claridad y empieza de nuevo.',
    299: 'Ya no le basta una pausa breve para recuperar el aliento. Miguel se toma su tiempo antes de decidir qué hacer con las pruebas.',
}


def opcion(s,n):
    return next((p['opcion'] for p in s.historial if p['id']==f'DEC-{n:03}'),None)

def escena_extra(s,n):
    f=set(s.flags); v=s.vivos; partes=[]
    def habla(p,alto,bajo):
        if v.get(p): partes.append(f'[{p}]: '+(alto if s.confianza.get(p,50)>=60 else bajo))
    if n==66:
        reserva = 'Sé que les debo una explicación. No esperaba que el viaje terminara así.'
        apoyo = 'Gracias por no obligarme a hablar antes. No quería que acabáramos aquí.'
        habla('Tania', reserva if opcion(s, 21) == 1 or 'tania_presionada' in f else apoyo, reserva)
    if n==91:
        partes.append('Antes de ponerse en marcha, Miguel mira las manos embarradas de sus amigos. Hace unas horas estaban cenando juntos; ahora cada tramo del camino exige una decisión.')
    if n==111:
        habla('Tania','Cuando te dije que necesitaba respuestas, hablaba de Elena. Debí confiar en ustedes desde el principio.' if 'apoyo_emocional_tania' in f else 'No quería venir sola. Eso no justifica haberles ocultado el motivo.','Sé que están enfadados. No voy a pedirles que me perdonen mientras seguimos atrapados.')
    if n==118:
        habla('Fernanda','Cuando volvamos, quiero una cena normal. Sin mapas ni radios.','Cinco minutos sin hablar de esa estación. Por favor.')
    if n==122:
        habla('Lorenzo','Me prometiste que vendríamos juntos. No quiero que esa promesa nos obligue a seguir si es peligroso.' if 'promesa_visitar_estacion' in f else 'Creía que encontrar algo desconocido sería emocionante. Ahora solo quiero que salgamos.','No voy a fingir que no tengo miedo. Pero tampoco quiero que decidamos a ciegas.')
    if n in REACCIONES_RESCATE:
        p, recuerdo = REACCIONES_RESCATE[n]
        if v.get(p):
            habla(p,'Gracias por no dejarme atrás. Necesito un momento antes de seguir.','Estoy aquí. No quiero hablar todavía de lo que acaba de pasar.')
        else:
            partes.append(recuerdo)
    if n==156:
        partes.append('La documentación distingue tres etapas: recepción de una señal desconocida, pruebas de respuesta y observación prolongada. El objetivo inicial era estudiar una comunicación anómala, no fabricar una persona. La última etapa se autorizó pese a las objeciones de Elena.')
    if n==175:
        partes.append('El esquema muestra un circuito auxiliar independiente del suministro de los equipos de sala. No demuestra que haya funcionado sin interrupción desde 1998: solo que ahora sostiene el transmisor. No pueden deducir quién lo mantuvo ni durante cuánto tiempo.')
    if n==185:
        habla('Alonso','No tengo una explicación para todo esto. Pero sí podemos comprobar qué circuito sigue activo.','No me pidan que explique las voces. Puedo comprobar el circuito, nada más.')
    if n==219:
        partes.append('La imagen no devuelve al grupo a la cabaña. El reloj del teléfono sigue avanzando. Lo que ven puede ser una reconstrucción o una posibilidad, no una segunda oportunidad.')
    if n==243:
        partes.append('El último registro del 17 de octubre sitúa a Elena en control antes de la alerta de las 23:47:12. No existe aquí un parte posterior que confirme su salida o su muerte. Tampoco hay constancia del destino final de Samuel. La ausencia de ambos registros no convierte sus voces en supervivientes.')
    if n==245:
        partes.append('Las autorizaciones muestran que Samuel interpretaba la imitación como un avance de la investigación. Elena la consideraba una pérdida de control. Su desacuerdo explica por qué se mantuvo la observación, pero no permite saber qué le ocurrió al director después.')
    if n==266:
        for p in ('Fernanda','Alonso','Lorenzo','Tania'):
            if v.get(p):
                habla(p,{'Fernanda':'No tienes que cargar con todos nosotros tú solo.','Alonso':'Si algo no encaja, lo comprobamos juntos.','Lorenzo':'No necesito otra prueba si eso significa perder a alguien.','Tania':'Si salimos, quiero contar lo que hizo Elena, no solo cómo desapareció.'}[p],{'Fernanda':'Concentrémonos en salir.','Alonso':'Sigamos el procedimiento.','Lorenzo':'Ya no quiero acercarme más.','Tania':'Todavía no sé cómo explicar todo esto.'}[p])
    if n==277:
        partes.append('Miguel recuerda que la computadora lo nombró antes de que comprendiera el peligro. Desde entonces la señal ha intentado obtener sus respuestas y reproducir sus decisiones. No sabe por qué lo eligió primero; sí entiende que seguir contestando le proporciona más material para imitarlo.')
    if n == 297:
        perdidas = sum(not v.get(p) for p, _ in REACCIONES_RESCATE.values())
        if perdidas == 1:
            partes.append('Al repasar los nombres, Miguel se detiene en el de quien falta. Dice el nombre una vez y sigue.')
        elif perdidas > 1:
            partes.append('Miguel repasa los nombres despacio. Entre un nombre y el siguiente deja tiempo para recordar a cada persona.')
    if n in SECUELAS_CAMARA and 'riesgo_muerte_miguel' in f:
        partes.append(SECUELAS_CAMARA[n])
    return '\n\n'.join(partes)

def epilogo(s,titulo):
    vivos=[p for p,b in s.vivos.items() if b]; muertos=[p for p,b in s.vivos.items() if not b]
    f=set(s.flags)
    textos={
    'FRECUENCIA MUERTA': 'La comprobación independiente confirma que el transmisor ha dejado de emitir. El silencio ya no depende de apagar una pantalla. La contención que Elena intentó en 1998 finalmente se completa. Eso no demuestra que la entidad haya desaparecido para siempre, pero sí que esta instalación ha dejado de sostenerla.',
    'SILENCIO INCIERTO': 'Los indicadores se apagan y las voces cesan. Sin una comprobación independiente, nadie puede distinguir un cierre definitivo de una pausa. La montaña permanece en silencio, pero la advertencia de Elena sigue vigente.',
    'V-13 SIGUE ACTIVA': 'La luz de la torre continúa encendida. La instalación conserva la capacidad de emitir; salir de su alcance no equivale a contenerla. La decisión pendiente ya no puede resolverse regresando sin preparación.',
    'LA SEÑAL CONTINÚA': 'Una emisión ha alcanzado el canal exterior. Incluso si después se interrumpe el transmisor, no es posible retirar lo que ya salió. El límite que Elena quiso proteger ha sido atravesado; no se sabe quién recibió la señal.',
    'EL ECO CRUZA EL UMBRAL': 'Miguel alcanza el perímetro, pero su exposición cerca del transmisor y la falta de verificación dejan abierta la posibilidad de una sustitución. La apariencia y la voz que conserva no bastan para resolverla.'}
    partes=[textos[titulo]]
    if titulo == 'EL ECO CRUZA EL UMBRAL' and 'senal_propagada' in f:
        partes.append('Además, el registro confirma que una emisión alcanzó el canal exterior.')
    if vivos:
        partes.append('Al terminar el recorrido, '+(', '.join(vivos[:-1])+' y '+vivos[-1] if len(vivos)>1 else vivos[0])+' permanece con vida.' if len(vivos)==1 else 'Al terminar el recorrido, siguen con vida '+', '.join(vivos)+'.')
    else: partes.append('Ninguno de los cinco logra sobrevivir. No queda un testigo que pueda explicar lo ocurrido desde dentro.')
    destinos={'Miguel':'La responsabilidad de las decisiones no termina al alcanzar el perímetro.','Alonso':'Conserva la diferencia entre lo que pudo comprobar y lo que no sabe explicar.','Lorenzo':'La curiosidad ya no le parece una razón suficiente para arriesgar otra vida.','Fernanda':'Comprende que proteger a los demás también significa aceptar su ayuda.','Tania':'Conoce el intento de Elena por detener Umbral, aunque no puede certificar su destino.'}
    for p in vivos:
        if p=='Miguel' and titulo=='EL ECO CRUZA EL UMBRAL': continue
        partes.append(p+': '+destinos[p]+(' La confianza construida con Miguel permanece.' if p!='Miguel' and s.vivos['Miguel'] and s.confianza.get(p,0)>=65 else ' Quedan conversaciones pendientes.' if p!='Miguel' and s.vivos['Miguel'] and s.confianza.get(p,0)<35 else ''))
    if muertos: partes.append('Quienes faltan: '+', '.join(muertos)+'. Ninguna grabación ni imagen modifica esas pérdidas.')
    if 'final_advertencia' in f: partes.append('La última elección conserva la advertencia: no responder a una voz propia ni aceptar una identidad sin comprobarla.')
    elif 'final_memoria' in f: partes.append('La última elección conserva los nombres de los cinco, no solo los de quienes regresaron.')
    remates={'FRECUENCIA MUERTA':'El reloj sigue avanzando. Por primera vez, las 23:47:12 pertenecen únicamente al pasado.','SILENCIO INCIERTO':'El silencio permanece. No hay una respuesta que permita llamarlo victoria.','V-13 SIGUE ACTIVA':'En lo alto de la torre, la luz roja continúa parpadeando. La estación sigue esperando una respuesta.','LA SEÑAL CONTINÚA':'En el registro del canal exterior queda una recepción sin identificar.','EL ECO CRUZA EL UMBRAL':'En el límite del bosque, Miguel se detiene. Pronuncia «No debimos venir» con la misma pausa de la voz del televisor. No queda claro si recuerda aquella noche o si la está reproduciendo.'}
    partes.append(remates[titulo]); return '\n\n'.join(partes)
