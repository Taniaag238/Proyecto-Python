DECISIONES = [('Antes de salir',
  '21:32',
  'Fernanda se aparta de la ventana y busca su chaqueta. Alonso coloca una mano sobre el picaporte, sin '
  'abrirlo.\n'
  'Fernanda: Si el camino se vino abajo, prefiero saberlo ahora.\n'
  'Alonso: De acuerdo, pero nadie pierde de vista la cabaña.\n'
  'Tania: Por favor, no se alejen.',
  [('Ir con Fernanda',
    'Miguel y Fernanda salen con una luz; los demás esperan dentro.',
    {'Fernanda': 5, 'flags': ['inspeccion_fernanda']}),
   ('Ir con Lorenzo',
    'Miguel y Lorenzo salen hacia el camino.',
    {'Lorenzo': 5, 'flags': ['inspeccion_lorenzo']}),
   ('Esperar en la entrada',
    'Fernanda y Lorenzo inspeccionan el camino mientras Miguel espera en la entrada.',
    {'Tania': 3, 'flags': ['inspeccion_entrada']})]),
 ('El camino bloqueado',
  '21:39',
  'La inspección confirma lo peor: la carretera está cubierta de tierra, piedras y troncos. El coche sigue '
  'intacto, pero no hay espacio para pasar.\n'
  'Fernanda: No vamos a mover todo eso entre cinco.\n'
  'Miguel piensa en las personas que podrían estar esperando noticias de ellos.',
  [('Buscar un sendero',
    'Miguel consulta el mapa de la zona, que sigue disponible en la cabaña si no lo lleva consigo. Hay un '
    'sendero de servicio, pero todavía no saben si es transitable.',
    {'flags': ['ruta_alternativa_conocida']}),
   ('Buscar cobertura', 'El teléfono no encuentra ninguna red.', {'flags': ['sin_cobertura']}),
   ('Volver a resguardo', 'Miguel propone regresar al interior.', {'Fernanda': 3})]),
 ('Entre los árboles',
  '21:43',
  'Antes de cerrar la puerta, Miguel distingue un punto rojo entre las ramas. Parpadea dos veces, se apaga y '
  'vuelve a aparecer. No parece moverse con el viento.\n'
  'Lorenzo: ¿Será una luz de emergencia?',
  [('Fotografiar la luz',
    'Miguel consigue registrar un punto rojo entre las ramas.',
    {'evidencias': ['luz_intermitente']}),
   ('Observar su dirección', 'La luz parece proceder del sector de V-13.', {'flags': ['direccion_luz_v13']}),
   ('Alejarse', 'Miguel pierde de vista la luz y se resguarda.', {})]),
 ('Sin comunicación',
  '21:49',
  'Con la puerta cerrada, los cinco dejan sus teléfonos sobre la mesa. Alonso intenta enviar un mensaje sin '
  'éxito.\n'
  'Fernanda: ¿Y si alguien intenta localizarnos?\n'
  'Alonso: Tendremos que encontrar otra forma de pedir ayuda.',
  [('Revisar los celulares',
    'Uno de los teléfonos muestra una hora incorrecta.',
    {'flags': ['hora_celular_anomala']}),
   ('Consultar a Alonso', 'Alonso explica que sin red no puede enviar mensajes.', {'Alonso': 4}),
   ('Proponer usar la radio',
    'Alonso: Esa radio solo recibe. Necesitamos un transmisor.',
    {'flags': ['buscar_transmisor']})]),
 ('Pasar la noche',
  '21:55',
  'El agua sigue bajando por el camino. Salir a pie ahora sería arriesgarse a otro desprendimiento.\n'
  'Fernanda: No quiero que nadie salga solo.\n'
  'Lorenzo: Tampoco podemos quedarnos esperando sin hacer nada.',
  [('Asegurar la cabaña',
    'Revisan los cierres antes de reunirse.',
    {'Fernanda': 5, 'flags': ['accesos_asegurados']}),
   ('Buscar comunicación', 'Alonso propone buscar otros equipos.', {'Alonso': 4}),
   ('Investigar lo ocurrido', 'Lorenzo señala los vínculos con la estación.', {'Lorenzo': 4})]),
 ('Demasiadas coincidencias',
  '22:00',
  'Lorenzo mira hacia el pasillo donde está la computadora.\n'
  'Lorenzo: La radio, los archivos, esa estación... todo tiene relación con este lugar.\n'
  'Lorenzo: Tania, ¿cómo encontraste la cabaña?\n'
  'Tania aprieta las manos sobre sus rodillas. Fernanda deja de ordenar las provisiones.',
  [('Pedir una explicación', 'Tania baja la mirada antes de responder.', {'Tania': -2}),
   ('Hablar con calma', 'Miguel le pide que se tome su tiempo.', {'Tania': 5}),
   ('Dejar hablar a Lorenzo', 'Lorenzo insiste en conocer el origen de la cabaña.', {'Lorenzo': 3})]),
 ('Elena Vargas',
  '22:05',
  'Tania tarda en levantar la mirada.\n'
  'Tania: Mi abuela trabajaba en V-13. Se llamaba Elena Vargas. Mi familia casi nunca hablaba de ella.\n'
  'Alonso: ¿Y esta casa?\n'
  'Tania: Era un lugar donde se alojaba cuando trabajaba aquí.',
  [('Preguntar por su trabajo', 'Tania: Investigaba señales. No sé mucho más.', {'flags': ['trabajo_elena']}),
   ('Preguntar qué le ocurrió',
    'Tania: Desapareció en 1998. Nunca encontraron una explicación.',
    {'flags': ['desaparicion_elena']}),
   ('Relacionar los hallazgos',
    'Miguel pregunta si los documentos de V-13 podrían pertenecer a su abuela. Tania admite que es posible.',
    {'Tania': 2})]),
 ('El verdadero motivo',
  '22:10',
  'Tania: Encontré unos documentos hace meses. Pensé que podría recuperar algo suyo durante el viaje.\n'
  'Fernanda: Nos dijiste que veníamos a descansar.\n'
  'Tania: Lo sé. No tenía idea de que esto iba a pasar.\n'
  'Miguel entiende que una disculpa no resolverá lo que está ocurriendo, pero tampoco quiere que el grupo se '
  'divida.',
  [('Apoyar a Tania', 'Miguel le asegura que buscarán respuestas juntos.', {'Tania': 8}),
   ('Reprochar el secreto', 'Miguel le dice que debió advertirles.', {'Fernanda': 2, 'Tania': -6}),
   ('Centrarse en salir', 'Miguel propone resolver primero cómo salir de allí.', {'Alonso': 3})]),
 ('El sobre',
  '22:15',
  'Tania trae su mochila y extrae un sobre doblado. Dentro hay una fotografía familiar y una carta '
  'incompleta. Sostiene ambos documentos unos segundos antes de dejarlos sobre la mesa.\n'
  'Tania: Es casi todo lo que tengo de ella.',
  [('Leer la carta',
    'La carta dice: Samuel insiste en continuar. Ya no estoy segura de que estemos escuchando lo que '
    'creemos.',
    {'evidencias': ['carta_elena']}),
   ('Revisar la fotografía',
    'Tania identifica a Elena en una fotografía familiar.',
    {'evidencias': ['fotografia_familiar']}),
   ('Preguntar por el sobre',
    'Tania explica que lo encontró entre documentos de su familia.',
    {'Tania': 4})]),
 ('La llave',
  '22:20',
  'Del fondo del sobre cae una llave. Su etiqueta dice RESIDENCIA AUXILIAR — NIVEL INFERIOR.\n'
  'Lorenzo: La puerta del pasillo.\n'
  'Tania: No sabía si debía abrirla.\n'
  'Alonso: Si hay equipos de la estación abajo, quizá encontremos algo para comunicarnos.',
  [('Pedir la llave', 'Tania entrega la llave a Miguel.', {'inventario': {'llave_sotano': 1}}),
   ('Pedir que acompañe', 'Tania acepta ir hasta la puerta.', {'Tania': 5}),
   ('Dejar que ella abra', 'Tania se ofrece a abrir el candado.', {'Tania': 3})]),
 ('La puerta cerrada',
  '22:24',
  'El candado cede con la llave. El aire que sube de las escaleras huele a madera húmeda y metal. Miguel '
  'ilumina los primeros peldaños.\n'
  'Fernanda: Uno baja contigo. Los demás esperamos aquí hasta que sepamos que es seguro.',
  [('Ir con Alonso', 'Alonso baja con Miguel.', {'Alonso': 5, 'flags': ['sotano_alonso']}),
   ('Ir con Lorenzo', 'Lorenzo baja con Miguel.', {'Lorenzo': 5, 'flags': ['sotano_lorenzo']}),
   ('Ir con Fernanda', 'Fernanda baja con Miguel.', {'Fernanda': 5, 'flags': ['sotano_fernanda']})]),
 ('El nivel inferior',
  '22:29',
  'Al llegar al último peldaño, Miguel descubre una habitación más amplia de lo que esperaba. Hay '
  'estanterías metálicas y una mesa de trabajo. Una capa de polvo cubre casi todo, salvo una estrecha franja '
  'junto a la pared.',
  [('Revisar documentos', 'Miguel encuentra un registro de personal.', {'evidencias': ['registro_personal']}),
   ('Examinar cajas', 'Encuentra material de mantenimiento.', {'flags': ['material_mantenimiento']}),
   ('Inspeccionar equipos', 'Identifica conexiones de comunicaciones.', {'flags': ['conexiones_sotano']})]),
 ('La lista de nombres',
  '22:34',
  'Entre los papeles de la mesa hay una carpeta de personal. Samuel Ortega figura como director y Elena '
  'Vargas como investigadora. En la portada aparece PROYECTO UMBRAL. Varias páginas han sido arrancadas.\n'
  'Miguel se pregunta si la ausencia de esas páginas fue deliberada.',
  [('Investigar al director',
    'Miguel conserva el nombre de Samuel y una anotación que lo responsabiliza de autorizar las pruebas.',
    {'evidencias': ['director_proyecto']}),
   ('Buscar notas de Elena',
    'Miguel conserva una anotación firmada por Elena que solicita revisar el procedimiento.',
    {'evidencias': ['participacion_elena']}),
   ('Investigar Umbral',
    'Miguel conserva la portada y el código de clasificación del proyecto.',
    {'evidencias': ['proyecto_umbral']})]),
 ('El interruptor',
  '22:39',
  'Una vez comprobado que las escaleras son seguras, Alonso se acerca al panel eléctrico; los demás esperan '
  'cerca.\n'
  'Alonso: Este circuito no parece conectado al de arriba. Antes de tocar nada quiero saber de dónde recibe '
  'energía.',
  [('Inspeccionar el panel', 'Alonso identifica una batería auxiliar.', {'flags': ['bateria_identificada']}),
   ('Revisar conexiones', 'Identifican el circuito de la terminal.', {'flags': ['circuito_terminal']}),
   ('No manipularlo', 'Dejan intacto el panel.', {})]),
 ('La pared marcada',
  '22:44',
  'La luz del teléfono alcanza unas letras irregulares sobre la pared: NO REPITAS LO QUE ESCUCHAS. NO LE '
  'DIGAS QUIÉN ERES.\n'
  'Fernanda: Eso no parece una instrucción de mantenimiento.\n'
  'Nadie encuentra una explicación convincente.',
  [('Fotografiarla',
    'Miguel conserva una fotografía de la advertencia.',
    {'evidencias': ['advertencia_sotano']}),
   ('Relacionar los hallazgos',
    'Miguel recuerda las advertencias de V-13.',
    {'flags': ['advertencias_relacionadas']}),
   ('Avisar al grupo', 'Miguel muestra la inscripción a los demás.', {'Fernanda': 3})]),
 ('Detrás de la estantería',
  '22:50',
  'Los cables de la pared terminan en una caja metálica detrás de una estantería. La placa dice V-13 — '
  'TERMINAL AUXILIAR 02.\n'
  'Alonso: Tiene una antena. Puede que esto sea lo que necesitamos para pedir ayuda.\n'
  'Lorenzo: O lo que no deberíamos encender.',
  [('Buscar instrucciones', 'Encuentra una hoja de operación.', {'evidencias': ['manual_terminal']}),
   ('Examinar controles',
    'Identifica los mandos de recepción y transmisión.',
    {'flags': ['controles_terminal']}),
   ('Pedir diagnóstico a Alonso', 'Alonso comprueba las conexiones.', {'Alonso': 4})]),
 ('La terminal auxiliar',
  '22:55',
  'Alonso confirma que la batería auxiliar conserva carga. La terminal tiene un receptor y un micrófono con '
  'un pulsador de transmisión.\n'
  'Alonso: Escuchar no es lo mismo que transmitir. Podemos probar sin decir nada.',
  [('Activar recepción', 'Miguel activa el receptor sin transmitir.', {'exposicion': 2}),
   ('Revisar instrucciones',
    'Alonso explica el procedimiento y activa la recepción.',
    {'flags': ['procedimiento_terminal']}),
   ('Dejar que Alonso la prepare', 'Alonso activa el receptor.', {'Alonso': 5})]),
 ('Una frecuencia activa',
  '23:00',
  'El monitor tarda unos segundos en mostrar el canal 13. La señal parece demasiado estable para una '
  'estación abandonada.\n'
  'Lorenzo: ¿Y si todavía hay alguien trabajando allí?\n'
  'Alonso: Primero comprobemos qué estamos recibiendo.',
  [('Ajustar recepción', 'La señal se vuelve más clara.', {'exposicion': 3}),
   ('Registrar el canal', 'Miguel anota el canal activo.', {'evidencias': ['canal_activo']}),
   ('Reducir volumen', 'Alonso baja el volumen sin apagar el equipo.', {})]),
 ('La primera voz',
  '23:05',
  'Voz desconocida: Residencia auxiliar... ¿Hay alguien en la residencia auxiliar?\n'
  'Fernanda se inclina hacia el altavoz. Por primera vez desde el derrumbe, parece posible que alguien pueda '
  'ayudarlos.\n'
  'Tania: Esperen. No sabemos quién es.',
  [('Pedir identificación',
    'Miguel pulsa el transmisor. Miguel: ¿Con quién estamos hablando?',
    {'exposicion': 4, 'flags': ['contacto_terminal']}),
   ('Solicitar ayuda',
    'Miguel explica que el camino está bloqueado y pide asistencia.',
    {'exposicion': 6, 'flags': ['contacto_terminal', 'solicitud_auxilio']}),
   ('Escuchar sin responder',
    'Miguel hace una señal para que nadie toque el micrófono. La voz continúa.',
    {})]),
 ('El operador',
  '23:10',
  'Operador: Soy operador de V-13. No abandonen la residencia. Necesito saber cuántas personas hay.\n'
  'Alonso mira el pulsador del micrófono.\n'
  'Fernanda: Si puede enviar ayuda, necesita saber cuántos somos.\n'
  'Tania: ¿Por qué no pregunta qué nos pasó?',
  [('Revelar cuántos son',
    'Miguel comunica que son cinco. Tania aparta la mirada.',
    {'exposicion': 5, 'flags': ['numero_revelado', 'contacto_terminal'], 'Tania': -2}),
   ('Preguntar por V-13',
    'Miguel pregunta si la estación sigue operativa. El operador solo menciona una orden de mantenimiento.',
    {'flags': ['operador_mantenimiento', 'contacto_terminal']}),
   ('No revelar información', 'Miguel mantiene el micrófono cerrado.', {})]),
 ('Una fecha equivocada',
  '23:15',
  'Operador: El mantenimiento llegará mañana. Orden emitida el diecisiete de octubre de mil novecientos '
  'noventa y ocho.\n'
  'Alonso: ¿Noventa y ocho?\n'
  'Miguel mira a Tania. La posibilidad de que alguien esté repitiendo una grabación antigua parece más '
  'razonable que aceptar esa fecha.',
  [('Grabar transmisión', 'Miguel registra el fragmento.', {'evidencias': ['comunicacion_1998']}),
   ('Cuestionar al operador',
    'Miguel pregunta por qué menciona 1998. Solo recibe interferencia.',
    {'exposicion': 5}),
   ('Apagar el receptor',
    'Miguel apaga el receptor. El indicador del canal 13 se extingue y el sótano queda en silencio.',
    {'exposicion': -2, 'flags': ['receptor_interrumpido']})]),
 ('Una pregunta imposible',
  '23:18',
  'Operador: ¿Elena está con ustedes?\n'
  'Tania se aferra al borde de la mesa. Hasta ese momento, la voz había parecido seguir un procedimiento. '
  'Ahora menciona a alguien que desapareció hace décadas.',
  [('Preguntar por Elena', 'La voz repite el nombre sin explicar nada.', {'exposicion': 5}),
   ('Mirar a Tania', 'Miguel busca la reacción de Tania.', {'Tania': 3}),
   ('No responder', 'El grupo permanece en silencio.', {})]),
 ('La voz de Elena',
  '23:22',
  'Voz desconocida: Samuel, tienes que detener la prueba. No está respondiendo. Está aprendiendo.\n'
  'Tania: Se parece a la voz de mi abuela. La escuché en unas cintas cuando era niña. Pero no puedo '
  'asegurarlo.\n'
  'Miguel observa que Tania no se atreve a acercarse al altavoz.',
  [('Acompañarla', 'Miguel permanece a su lado.', {'Tania': 6}),
   ('Preguntar si la reconoce', 'Tania recuerda antiguas grabaciones familiares.', {'Tania': 2}),
   ('Silenciar el altavoz',
    'Miguel baja el volumen a cero. El indicador de recepción sigue parpadeando.',
    {'Tania': -2, 'exposicion': -2, 'flags': ['altavoz_silenciado']})]),
 ('El nombre de Miguel',
  '23:26',
  'Voz desconocida: Miguel.\n'
  'Alonso deja de examinar el panel. La voz ya no parece dirigirse a un operador de 1998.\n'
  'Fernanda: No le contestes.\n'
  'Miguel siente la necesidad de entender cómo lo conoce.',
  [('Exigir una explicación',
    'Miguel pulsa el transmisor y pregunta cómo conoce su nombre. La terminal no responde.',
    {'estabilidad': -5, 'exposicion': 10, 'flags': ['contacto_terminal']}),
   ('Desconectar micrófono', 'Miguel desconecta el micrófono.', {'flags': ['microfono_desconectado']}),
   ('Alejarse de la terminal', 'Miguel retrocede y recupera la calma.', {'estabilidad': 2})]),
 ('La transmisión registrada',
  '23:30',
  'Alonso encuentra un registro en la memoria interna.\n'
  'Alonso: Podemos conservarlo sin volver a transmitir. Pero no sabemos si todo lo que acabamos de escuchar '
  'está realmente en el archivo.\n'
  'Lorenzo: Entonces es nuestra oportunidad de comprobarlo.',
  [('Escucharlo con auriculares',
    'Alonso conecta los auriculares de Miguel a la salida de la terminal. En el registro, Miguel distingue una segunda voz debajo de la primera.',
    {'evidencias': ['segunda_voz_terminal'], 'exposicion': 4}),
   ('Copiar el registro',
    'Alonso exporta el archivo a una memoria auxiliar.',
    {'evidencias': ['registro_transmision'], 'inventario': {'memoria_terminal': 1}}),
   ('Conservar sin escuchar',
    'Alonso protege el registro contra borrado.',
    {'flags': ['registro_conservado']})]),
 ('La última advertencia',
  '23:35',
  'El monitor cambia sin que nadie pulse los controles: RECEPCIÓN CONFIRMADA. IDENTIFICACIÓN INCOMPLETA. NO '
  'ESTABLECER CONTACTO VISUAL.\n'
  'Fernanda: Ya encontramos lo que había aquí. Subamos.\n'
  'Miguel mira la batería y luego el mensaje. No sabe si apagar el equipo será suficiente.',
  [('Fotografiar mensaje', 'Miguel conserva el mensaje.', {'evidencias': ['advertencia_contacto_visual']}),
   ('Desconectar batería',
    'Alonso desconecta la batería auxiliar. El monitor se apaga. Deja el cable suelto a la vista antes de subir.',
    {'flags': ['bateria_desconectada']}),
   ('Subir con el grupo', 'Fernanda guía al grupo hacia la sala.', {'Fernanda': 3})]),
 ('Algo en la ventana',
  '23:40',
  'De vuelta en la sala, Fernanda señala el cristal. Una forma oscura se distingue junto a los árboles. '
  'Miguel se acerca, pero la lluvia borra sus contornos.\n'
  'Fernanda: Estaba ahí. No era una rama.',
  [('Iluminar el exterior',
    'Miguel distingue una figura durante un instante y toma una fotografía.',
    {'evidencias': ['figura_exterior']}),
   ('Revisar accesos', 'Miguel y Fernanda comprueban los cierres.', {'Fernanda': 5}),
   ('Apartarse de ventanas', 'Miguel pide que nadie se acerque al cristal.', {'exposicion': -2})]),
 ('Tres golpes',
  '23:45',
  'Tres golpes lentos resuenan en la puerta principal.\n'
  'Lorenzo: ¿Y si es alguien de la estación?\n'
  'Alonso: No sabemos si esa estación sigue funcionando.\n'
  'Fernanda: Nadie abra hasta que sepamos quién está ahí.',
  [('Preguntar quién es', 'Miguel pregunta sin abrir. No obtiene respuesta inmediata.', {'exposicion': 5}),
   ('Mirar por la ventana', 'Miguel distingue una forma imprecisa.', {'estabilidad': -3, 'exposicion': 4}),
   ('Mantener silencio', 'El grupo permanece lejos de la puerta.', {'Fernanda': 3, 'Tania': 3})]),
 ('Una voz familiar',
  '23:50',
  'Voz exterior: Miguel, abre. Soy yo.\n'
  'Miguel reconoce la voz de Lorenzo antes de comprender lo imposible de la situación. Lorenzo está junto a '
  'Alonso, con los ojos fijos en la puerta.\n'
  'Lorenzo: Yo no he dicho nada.\n'
  'Tania: Aléjense de la entrada.',
  [('Bloquear la puerta', 'Miguel y Fernanda refuerzan el cierre.', {'Fernanda': 5}),
   ('Alejar al grupo', 'Miguel reúne a todos lejos de la entrada.', {'Tania': 4}),
   ('Registrar la voz',
    'Miguel activa la grabadora del teléfono sin acercarse a la puerta. Conserva un fragmento de la '
    'imitación.',
    {'evidencias': ['imitacion_lorenzo'], 'exposicion': 6})]),
 ('La señal continúa',
  '23:58',
  'Los golpes cesan. Desde el sótano llega un tono electrónico. Alonso baja unos peldaños y alcanza a ver el '
  'monitor activo. Regresa sin acercarse más.\n'
  'Alonso: Sigue llegando una señal de V-13.\n'
  'Fernanda: No podemos esperar aquí indefinidamente.\n'
  'Lorenzo: Quizá la estación tenga respuestas.\n'
  'Tania: O quizá sea justo adonde quiere que vayamos.',
  [('Investigar V-13 al amanecer',
    'Lorenzo acepta preparar la ruta.',
    {'Lorenzo': 5, 'flags': ['objetivo_v13']}),
   ('Buscar una ruta de escape',
    'Fernanda propone revisar el sendero cuando sea seguro.',
    {'Fernanda': 5, 'flags': ['objetivo_escape']}),
   ('Investigar documentos',
    'Alonso y Tania reúnen los documentos.',
    {'Alonso': 4, 'Tania': 2, 'flags': ['objetivo_documentos']})])]
PREGUNTAS = ['¿Cómo organizará Miguel la inspección?', '¿Qué alternativa buscará Miguel?', '¿Qué hará ante la luz desconocida?', '¿Cómo intentará conseguir ayuda?', '¿Qué propone Miguel mientras esperan?', '¿Cómo intervendrá Miguel?', '¿Qué quiere saber sobre Elena?', '¿Cómo reaccionará a la confesión?', '¿Qué examinará Miguel?', '¿Quién abrirá el sótano?', '¿Con quién bajará Miguel?', '¿Qué investigará primero?', '¿Qué información registrará?', '¿Qué hará con el panel?', '¿Cómo reaccionará a la advertencia?', '¿Cómo investigará el equipo?', '¿Cómo utilizarán la terminal?', '¿Qué hará con la señal?', '¿Responderá a la transmisión?', '¿Qué información proporcionará?', '¿Cómo reaccionará ante la fecha?', '¿Cómo responderá Miguel?', '¿Cómo ayudará a Tania?', '¿Qué hará al escuchar su nombre?', '¿Qué hará con el registro?', '¿Qué hará antes de subir?', '¿Cómo investigará la presencia?', '¿Cómo reaccionará a los golpes?', '¿Cómo protegerá al grupo?', '¿Qué propone Miguel para continuar?']
TRANSICIONES = ['La inspección se limita al tramo más cercano de la carretera.', 'Antes de que todos entren, Miguel vuelve la vista hacia el bosque.', 'Todos regresan a la sala.', 'La lluvia continúa.', 'Lorenzo vuelve a mirar a Tania.', 'Tania respira hondo.', 'Fernanda intenta entender el motivo del viaje.', 'Tania busca algo en su mochila.', 'Un objeto metálico se desliza entre los papeles.', 'El grupo se dirige al pasillo.', 'Los demás esperan hasta que Miguel confirma que pueden acercarse.', 'Una carpeta queda abierta sobre la mesa.', 'Alonso se acerca al panel.', 'La luz del teléfono descubre unas letras en la pared.', 'Detrás de la estantería hay cables.', 'Alonso comprueba la alimentación.', 'El indicador de recepción parpadea.', 'La interferencia disminuye.', 'El grupo espera junto al altavoz.', 'La voz menciona una orden de mantenimiento.', 'Alonso vigila el indicador del canal.', 'El indicador de recepción parpadea.', 'El indicador del monitor sigue activo.', 'Alonso examina la memoria.', 'El monitor cambia de mensaje.', 'El grupo cierra la puerta del sótano.', 'La sala queda en silencio.', 'Nadie abre la puerta.', 'Los golpes se detienen.', 'El grupo acuerda permanecer junto hasta que sea posible salir con seguridad.']
FINAL = '00:00 — La cabaña\nMiguel comprueba la hora. Nadie tiene ganas de dormir. A través del cristal distingue la luz roja de la montaña. Esta vez no parpadea.\nMiguel: Cuando salgamos, nadie se separa.\nFIN DEL CAPÍTULO II — LA PRIMERA TRANSMISIÓN\nPróximo capítulo: Señales en el bosque.'


def adaptar_escena(indice, escena, flags):
    """Aplica las consecuencias de elecciones anteriores a la escena actual."""
    if indice == 51 and 'receptor_interrumpido' in flags:
        return (
            'El sótano sigue en silencio. Alonso comprueba que el interruptor quedó en APAGADO. '
            'Antes de que retire la mano, el indicador del canal 13 se enciende y la voz vuelve por el altavoz.\n\n'
            + escena
        )
    if indice == 53 and 'altavoz_silenciado' in flags:
        return (
            'El altavoz sigue mudo. Sobre el indicador de recepción aparece una palabra.\n'
            'CABIN_OS: MIGUEL\n'
            'Alonso aparta las manos del panel.\n'
            'Fernanda: No le contestes.\n'
            'Miguel mira el micrófono. Quiere saber cómo llegó su nombre a la pantalla.'
        )
    if indice == 59 and 'bateria_desconectada' in flags:
        return (
            'Los golpes cesan. El tono electrónico llega desde el televisor de la sala. '
            'Alonso se asoma al sótano. El monitor sigue apagado y el cable de la batería cuelga donde lo dejó.\n'
            'En el televisor aparece una línea de texto.\n'
            'Televisor: V-13 / CANAL 13 / RECEPCIÓN CONFIRMADA.\n'
            'Fernanda: No podemos esperar aquí indefinidamente.\n'
            'Lorenzo: Quizá la estación tenga respuestas.\n'
            'Tania: O quizá sea justo adonde quiere que vayamos.'
        )
    return escena
