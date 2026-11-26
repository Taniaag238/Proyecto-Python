DECISIONES = [('La curiosidad',
  '18:47',
  'Miguel tomó el ratón mientras Alonso y Lorenzo se acercaban al escritorio. El ventilador de la '
  'computadora zumbaba en la sala.\n'
  '\n'
  'Lorenzo: ¿Qué crees que guardaban aquí?\n'
  '\n'
  'Alonso: No reconozco este sistema. Parece hecho a medida.',
  [('Abrir archivos',
    'Miguel abre el explorador. Aparecen documentos de mantenimiento con nombres que no reconoce.\n'
    '\n'
    'Lorenzo: Al menos no está vacía.',
    {'flags': ['archivos_revisados']}),
   ('Pedir ayuda a Alonso',
    'Miguel: Alonso, ¿puedes revisar esto?\n'
    '\n'
    'Alonso comprueba la configuración.\n'
    '\n'
    'Alonso: Es un sistema local. No tiene conexión a ninguna red.',
    {'Alonso': 5, 'flags': ['sistema_revisado']}),
   ('Revisar fotografías con Lorenzo',
    'Miguel abre la galería junto a Lorenzo. Las imágenes muestran instalaciones y personas desconocidas.\n'
    '\n'
    'Lorenzo: Esto parece material de trabajo, no fotos familiares.',
    {'Lorenzo': 5, 'flags': ['fotografias_revisadas']})]),
 ('La fecha imposible',
  '18:49',
  'Alonso abre la información del sistema. La fecha no coincide con la del teléfono de Miguel.\n'
  '\n'
  'CABIN_OS: Versión 1.04 · 17/10/1998 · 23:47:12 · V13_ADMIN · Red inactiva · EcH=0\n'
  '\n'
  'Miguel: ¿Por qué aparece una fecha de 1998?\n'
  '\n'
  'Alonso: Podría ser la batería interna, pero esa fecha es demasiado específica.\n'
  '\n'
  'Lorenzo: ¿Y si esa fecha tiene algo que ver con los archivos?',
  [('Preguntar por la fecha',
    'Miguel: ¿Una batería puede causar eso?\n'
    '\n'
    'Alonso: Sí, aunque normalmente vuelve a una fecha predeterminada.',
    {'Alonso': 3}),
   ('Anotar fecha y usuario',
    'Miguel anota la fecha y el usuario en su teléfono.\n'
    '\n'
    'Miguel: Mejor guardar estos datos por si sirven después.',
    {'evidencias': ['fecha_1998']}),
   ('Corregir la fecha',
    'Miguel intenta cambiar la fecha.\n'
    '\n'
    'CABIN_OS: ERROR 013 — RELOJ PROTEGIDO.\n'
    '\n'
    'Alonso: Qué raro. Ni siquiera permite ajustarlo.',
    {'flags': ['reloj_protegido']})]),
 ('La carpeta protegida',
  '18:51',
  'El explorador muestra DOCUMENTOS, FOTOGRAFIAS, MANTENIMIENTO, GRABACIONES y UMBRAL. Esta última tiene un '
  'candado.\n'
  '\n'
  'Lorenzo: ¿Y esa carpeta?\n'
  '\n'
  'Alonso: Parece restringida.',
  [('Abrir UMBRAL',
    'Miguel pulsa UMBRAL.\n'
    '\n'
    'CABIN_OS: ACCESO RESTRINGIDO. Usuario V13_ADMIN. Introduzca contraseña.\n'
    '\n'
    'Miguel cancela la solicitud.',
    {'flags': ['acceso_umbral_solicitado']}),
   ('Consultar a Alonso',
    'Alonso revisa las propiedades.\n'
    '\n'
    'Alonso: Tiene una protección independiente. No vamos a abrirla sin credenciales.',
    {'Alonso': 4, 'flags': ['proteccion_identificada']}),
   ('Revisar documentos',
    'Miguel abre el registro de mantenimiento.\n'
    '\n'
    'Registro: Responsable E. Vargas. Referencia V-13. Protocolo P04. Consultar documentación física.\n'
    '\n'
    'Miguel guarda una nota.',
    {'evidencias': ['registro_mantenimiento']})]),
 ('Una fotografía antigua',
  '18:54',
  'La imagen IMG_017.jpg, fechada el 17/10/1998, muestra a varios trabajadores delante de una torre.\n'
  '\n'
  'Lorenzo: Se parece a la que vimos desde la carretera.',
  [('Ampliar fotografía',
    'Miguel amplía una identificación.\n'
    '\n'
    'Registro: E. VARGAS — PERSONAL DE INVESTIGACIÓN.\n'
    '\n'
    'Miguel guarda el dato.',
    {'evidencias': ['identificacion_vargas']}),
   ('Preguntar a Lorenzo',
    'Miguel: ¿Estás seguro de que es la misma torre?\n'
    '\n'
    'Lorenzo: Tiene la misma estructura. Podríamos verla mañana.',
    {'Lorenzo': 4, 'flags': ['torre_identificada']}),
   ('Llamar a Tania',
    'Miguel llama a Tania desde la cocina. Ella observa la imagen unos segundos.\n'
    '\n'
    'Tania: No estoy segura de dónde es. ¿Me ayudan cuando terminen?\n'
    '\n'
    'Tania regresa a la cocina.',
    {'Tania': -2, 'flags': ['tania_vio_fotografia']})]),
 ('La grabación dañada',
  '18:57',
  'Alonso reproduce PRUEBA_04.wav. Dura ocho segundos.\n'
  '\n'
  'Grabación: Registro de prueba número cuatro... diecisiete de octubre... ¿puede escucharme?\n'
  '\n'
  'Una interferencia corta la frase.',
  [('Repetir grabación',
    'Miguel vuelve a reproducir el archivo. Entre el ruido distingue otra voz.\n'
    '\n'
    'Grabación: No responde... está repitiendo...\n'
    '\n'
    'Miguel anota lo escuchado.',
    {'exposicion': 3, 'evidencias': ['voz_secundaria']}),
   ('Pedir recuperación a Alonso',
    'Miguel: ¿Puedes recuperar el audio?\n\nAlonso: Quizá. Voy a anotar la ruta para revisarlo después.',
    {'Alonso': 5, 'flags': ['recuperacion_audio_pendiente']}),
   ('Cerrar grabación',
    'Miguel cierra el reproductor.\n\nMiguel: No creo que podamos sacar más de esto ahora.',
    {})]),
 ('El mensaje inesperado',
  '19:00',
  'La terminal ocupa la pantalla. Alonso aparta las manos del teclado.\n'
  '\n'
  'CABIN_OS: Red inactiva. Origen desconocido. EcH=1.\n'
  '\n'
  'Voz en pantalla: ¿PUEDES ESCUCHARME, MIGUEL?\n'
  '\n'
  'Alonso: ¿Escribiste tu nombre en alguna parte?\n'
  '\n'
  'Miguel: No.',
  [('Responder',
    'Miguel escribe una pregunta.\n'
    '\n'
    'Miguel: ¿Quién eres?\n'
    '\n'
    'CABIN_OS: IDENTIFICACIÓN RECIBIDA. GRACIAS, MIGUEL. EcH=2.\n'
    '\n'
    'La terminal deja de responder.',
    {'exposicion': 10, 'estabilidad': -3, 'flags': ['eco_respondido']}),
   ('Investigar origen con Alonso',
    'Alonso revisa las conexiones.\n'
    '\n'
    'CABIN_OS: Canal activo. Conexión externa inactiva. ERROR DE IDENTIFICACIÓN.\n'
    '\n'
    'Alonso: Esto no tiene sentido. La ventana se cierra sola.',
    {'Alonso': 5, 'exposicion': 2, 'evidencias': ['conexion_imposible']}),
   ('Cerrar terminal',
    'Miguel cierra la terminal. Antes de desaparecer muestra su nombre.\n'
    '\n'
    'Lorenzo: ¿Por qué la cerraste?\n'
    '\n'
    'Miguel: No sé qué es eso.',
    {'Lorenzo': -2, 'flags': ['terminal_cerrada']})]),
 ('Contar lo ocurrido',
  '19:02',
  'Fernanda organiza las provisiones mientras Tania guarda utensilios.\n'
  '\n'
  'Fernanda: Por fin. Pensé que tendría que ir por ustedes.\n'
  '\n'
  'Lorenzo: Encontramos algo interesante en la computadora.\n'
  '\n'
  'Tania: ¿Qué pasó?',
  [('Contar todo',
    'Miguel: Apareció un mensaje que sabía mi nombre.\n'
    '\n'
    'Fernanda: ¿Cómo que sabía tu nombre?\n'
    '\n'
    'Alonso: Todavía no sabemos cómo ocurrió.\n'
    '\n'
    'Tania: ¿La computadora sigue encendida?\n'
    '\n'
    'Miguel: Sí. ¿Por qué?\n'
    '\n'
    'Tania: Por nada.',
    {'Fernanda': 5, 'flags': ['grupo_informado']}),
   ('Mencionar solo archivos',
    'Miguel: Encontramos fotografías y grabaciones antiguas.\n'
    '\n'
    'Lorenzo: También encontramos...\n'
    '\n'
    'Miguel le dirige una mirada. Lorenzo comprende que debe callar.',
    {'Lorenzo': -2, 'flags': ['informacion_parcial']}),
   ('Restar importancia',
    'Miguel: Nada importante. Una computadora vieja.\n'
    '\n'
    'Fernanda: Entonces ayúdennos.\n'
    '\n'
    'Lorenzo mira a Miguel con inconformidad.',
    {'Lorenzo': -4, 'flags': ['incidente_ocultado']})]),
 ('Una explicación razonable',
  '19:06',
  'Alonso: Quizá tenga un programa que se ejecuta automáticamente.\n'
  '\n'
  'Lorenzo: ¿Y eso explica todo?\n'
  '\n'
  'Alonso: No necesariamente.\n'
  '\n'
  'Tania: Quizá deberíamos dejar esa computadora en paz.',
  [('Apoyar a Alonso',
    'Miguel: Seguramente existe una explicación técnica.\n'
    '\n'
    'Alonso: Exactamente.\n'
    '\n'
    'Lorenzo: Cuando la encuentres, me avisas.',
    {'Alonso': 5, 'Lorenzo': -2}),
   ('Apoyar a Lorenzo',
    'Miguel: Hay cosas que no encajan. Deberíamos investigar.\n'
    '\n'
    'Lorenzo: Alguien tenía que decirlo.\n'
    '\n'
    'Alonso: Sin inventar explicaciones antes de tiempo.',
    {'Lorenzo': 5, 'Alonso': -2}),
   ('No sacar conclusiones',
    'Miguel: Todavía no sabemos suficiente.\n'
    '\n'
    'Fernanda: Gracias. Vinimos a descansar.\n'
    '\n'
    'Tania: Estoy de acuerdo.',
    {'Fernanda': 3, 'Tania': 3})]),
 ('¿De quién era la cabaña?',
  '19:10',
  'Miguel: Tania, ¿cómo encontraste esta cabaña?\n'
  '\n'
  'Tania: Una persona de mi familia me habló de ella.\n'
  '\n'
  'Fernanda: Es más antigua de lo que esperaba.',
  [('Preguntar por el propietario',
    'Miguel: ¿Quién vivía aquí antes?\n'
    '\n'
    'Tania: Alguien que trabajaba por esta zona. No conozco todos los detalles.',
    {'evidencias': ['antiguo_propietario']}),
   ('Preguntar por la estación',
    'Miguel: ¿Tiene que ver con la torre del camino?\n'
    '\n'
    'Tania tarda en responder.\n'
    '\n'
    'Tania: Había una estación de comunicaciones. Lleva años abandonada.',
    {'evidencias': ['estacion_abandonada']}),
   ('Ayudar a Tania',
    'Miguel toma una bolsa y ayuda a guardar las provisiones.\n'
    '\n'
    'Tania: Gracias. Pensé que terminaría haciendo todo sola.\n'
    '\n'
    'Miguel: Para eso estamos.',
    {'Tania': 6})]),
 ('La computadora encendida',
  '19:15',
  'Los cinco vuelven a la sala.\n'
  '\n'
  'Alonso: Deberíamos decidir qué hacer con la computadora.\n'
  '\n'
  'Lorenzo: Podemos revisarla después de cenar.\n'
  '\n'
  'Fernanda: Ni siquiera sabemos en qué condiciones está.\n'
  '\n'
  'Tania: Tal vez sea mejor apagarla.',
  [('Apagar correctamente',
    'Miguel selecciona apagar el sistema.\n'
    '\n'
    'CABIN_OS: Guardando configuración. Cerrando procesos.\n'
    '\n'
    'El monitor se oscurece.\n'
    '\n'
    'Alonso: Listo.',
    {'Alonso': 3, 'estado_computadora': 'apagada'}),
   ('Desconectar',
    'Miguel desconecta el cable. La pantalla se apaga.\n'
    '\n'
    'Fernanda: Mucho mejor.\n'
    '\n'
    'Alonso: Espero que no hayas dañado archivos.',
    {'Fernanda': 4, 'Alonso': -3, 'estado_computadora': 'desconectada'}),
   ('Dejar encendida',
    'Miguel: Dejémosla encendida para después.\n'
    '\n'
    'Lorenzo: Perfecto.\n'
    '\n'
    'Fernanda: Si empieza a oler a quemado, ustedes se encargan.',
    {'Lorenzo': 4, 'Fernanda': -2, 'estado_computadora': 'encendida'})]),
 ('Lo que encontramos',
  '19:20',
  'Lorenzo: Deberíamos guardar lo que vimos.\n'
  '\n'
  'Alonso: Lo mejor sería organizar la información.\n'
  '\n'
  'Fernanda: ¿Ya están planeando una investigación?',
  [('Compartir con todos',
    'Miguel: Si encontramos algo más, todos deberíamos saberlo.\n'
    '\n'
    'Fernanda: Eso me parece razonable.\n'
    '\n'
    'Miguel resume lo que recuerda de los archivos y comparte las anotaciones que conserva.',
    {'Fernanda': 4, 'Tania': 2, 'flags': ['evidencias_compartidas']}),
   ('Investigar con ambos',
    'Miguel: Alonso, Lorenzo, revisemos esto juntos más tarde.\n'
    '\n'
    'Lorenzo: Cuenta conmigo.\n'
    '\n'
    'Alonso: Primero quiero comprobar algunas cosas.',
    {'Alonso': 3, 'Lorenzo': 4, 'flags': ['investigacion_conjunta']}),
   ('Guardar para sí mismo',
    'Miguel conserva sus anotaciones en el teléfono.\n'
    '\n'
    'Lorenzo: ¿Seguimos investigando después?\n'
    '\n'
    'Miguel: Ya veremos.',
    {'flags': ['investigacion_individual']})]),
 ('Elegir dónde instalarse',
  '19:25',
  'Fernanda toma su maleta.\n'
  '\n'
  'Fernanda: Voy a revisar las habitaciones de arriba.\n'
  '\n'
  'Alonso: Primero encontremos dónde dormir.\n'
  '\n'
  'Tania: Hay otra habitación al fondo del pasillo.',
  [('Habitación de abajo',
    'Miguel deja su maleta en la habitación inferior. Al revisar la ventana descubre que el seguro está '
    'deteriorado.\n'
    '\n'
    'Miguel: Habrá que tener cuidado.',
    {'habitacion_miguel': 'abajo', 'flags': ['ventana_deteriorada_conocida']}),
   ('Acompañar a Fernanda',
    'Miguel acompaña a Fernanda arriba. Encuentra marcas de arrastre en el piso.\n'
    '\n'
    'Fernanda: Seguramente movieron algún mueble.\n'
    '\n'
    'Miguel deja su maleta en una habitación superior.',
    {'Fernanda': 4, 'habitacion_miguel': 'arriba', 'flags': ['marcas_piso_superior']}),
   ('Compartir con Alonso',
    'Miguel: Alonso, podemos compartir habitación.\n'
    '\n'
    'Alonso: Claro.\n'
    '\n'
    'Alonso deja una linterna en la mesa de noche.',
    {'Alonso': 5, 'habitacion_miguel': 'arriba', 'flags': ['ubicacion_linterna_alonso']})]),
 ('La fotografía de la cabaña',
  '19:31',
  'Lorenzo: Mira esto. Parece la misma cabaña.\n\nDetrás del marco sobresale un papel amarillento.',
  [('Retirar del marco',
    'Miguel retira cuidadosamente la fotografía.\n'
    '\n'
    'Registro: Residencia auxiliar V-13. 17 de octubre de 1998. E. Vargas.\n'
    '\n'
    'Lorenzo: Otra vez esa estación.\n'
    '\n'
    'Miguel fotografía la nota y devuelve el marco.',
    {'evidencias': ['residencia_auxiliar_v13']}),
   ('Preguntar a Tania',
    'Miguel llama a Tania.\n'
    '\n'
    'Tania: Supongo que la dejaron los antiguos propietarios.\n'
    '\n'
    'Miguel: ¿Nunca la habías visto?\n'
    '\n'
    'Tania: No que recuerde.',
    {'flags': ['tania_consultada_fotografia']}),
   ('Examinar sin mover',
    'Miguel examina la imagen sin moverla. Distingue un sendero detrás de la casa.\n'
    '\n'
    'Lorenzo: Podemos buscarlo mañana.',
    {'evidencias': ['sendero_antiguo']})]),
 ('La puerta del sótano',
  '19:36',
  'La puerta del sótano tiene un candado metálico.\n'
  '\n'
  'Lorenzo: Está cerrada.\n'
  '\n'
  'Fernanda: Podemos intentar abrirla.\n'
  '\n'
  'Miguel: Espera. No sabemos qué hay abajo.',
  [('Examinar candado',
    'Miguel examina el candado y una abertura de ventilación.\n'
    '\n'
    'Miguel: Este candado parece mucho más reciente que la puerta.\n'
    '\n'
    'Lorenzo: ¿Por qué lo cambiarían?',
    {'flags': ['candado_reciente', 'ventilacion_sotano_conocida']}),
   ('Preguntar por llave',
    'Miguel llama a Tania.\n'
    '\n'
    'Miguel: ¿Tienes la llave?\n'
    '\n'
    'Tania: No. Me dijeron que guardaban cosas antiguas. Preferiría que no entraran.',
    {'flags': ['tania_restringe_sotano']}),
   ('Dejar que Fernanda empuje',
    'Fernanda empuja la puerta. La madera cruje, pero el candado resiste.\n'
    '\n'
    'Miguel: Ya estuvo. Vas a lastimarte.\n'
    '\n'
    'Fernanda se aparta. Tania llega al escuchar el golpe y observa la madera dañada.',
    {'Fernanda': 3, 'Tania': -3, 'flags': ['puerta_sotano_danada']})]),
 ('El mapa de los alrededores',
  '19:42',
  'Alonso extiende un mapa sobre la mesa.\n'
  '\n'
  'Alonso: Aquí está la carretera por la que llegamos.\n'
  '\n'
  'Lorenzo: Y aquí está marcada la torre.',
  [('Estudiar estación',
    'Miguel sigue el camino hasta V-13 y fotografía esa sección.\n'
    '\n'
    'Lorenzo: No parece estar demasiado lejos.',
    {'Lorenzo': 3, 'evidencias': ['ubicacion_estacion_v13']}),
   ('Buscar salida con Fernanda',
    'Miguel: Fernanda, ¿ves otra salida?\n'
    '\n'
    'Fernanda: Hay una ruta de servicio. No sé si todavía exista.\n'
    '\n'
    'Miguel anota su ubicación.',
    {'Fernanda': 5, 'flags': ['ruta_alternativa_conocida']}),
   ('Guardar mapa',
    'Miguel dobla el mapa y lo guarda.\n\nAlonso: Buena idea. No podemos depender del GPS.',
    {'inventario': {'mapa_sector_v13': 1}})]),
 ('La radio de onda corta',
  '19:49',
  'Alonso gira el control de la radio, pero no responde.\n'
  '\n'
  'Fernanda: ¿Crees que funcione?\n'
  '\n'
  'Alonso: Probablemente necesita baterías.',
  [('Pedir diagnóstico',
    'Alonso abre la cubierta.\n'
    '\n'
    'Alonso: Los contactos están oxidados, pero con limpieza y baterías nuevas debería funcionar.\n'
    '\n'
    'Deja la radio en la mesa.',
    {'Alonso': 4, 'flags': ['diagnostico_radio']}),
   ('Examinar etiqueta',
    'Miguel examina la etiqueta posterior.\n'
    '\n'
    'Registro: V-13 / EQUIPO 04 / CANAL DE PRUEBA 13.\n'
    '\n'
    'Miguel fotografía la etiqueta.',
    {'evidencias': ['canal_prueba_13']}),
   ('Guardar radio',
    'Miguel guarda la radio.\n'
    '\n'
    'Alonso: Es un receptor. No sirve para pedir ayuda, pero puede captar transmisiones.',
    {'inventario': {'radio_onda_corta': 1}})]),
 ('Los suministros',
  '19:55',
  'Sobre la mesa hay un botiquín, una linterna, baterías y herramientas.\n'
  '\n'
  'Fernanda: Encontré todo esto en un armario.\n'
  '\n'
  'Alonso: Llevemos lo que pueda servir.',
  [('Botiquín',
    'Miguel guarda vendas y gasas aprovechables.\n\nFernanda: Esperemos no necesitarlas.',
    {'Fernanda': 2, 'inventario': {'botiquin': 2}}),
   ('Linterna y baterías',
    'Miguel prueba la linterna y guarda cuatro baterías de repuesto.\n'
    '\n'
    'Alonso: También podrían servir para la radio.',
    {'inventario': {'linterna': 1, 'baterias': 4}}),
   ('Herramientas',
    'Miguel guarda las herramientas.\n\nAlonso: Podrían servir si falla el generador.',
    {'Alonso': 2, 'inventario': {'kit_herramientas': 1}})]),
 ('Entre amigos',
  '20:00',
  'Durante la cena, los cinco recuerdan viajes anteriores.\n'
  '\n'
  'Fernanda: Deberíamos reunirnos más seguido.\n'
  '\n'
  'Lorenzo: ¿En lugares abandonados?\n'
  '\n'
  'Fernanda: Pasar tiempo juntos, idiota.\n'
  '\n'
  'Alonso se ríe. Al terminar, cada uno se ocupa de algo distinto.',
  [('Alonso',
    'Miguel: ¿Sigues pensando en la computadora?\n'
    '\n'
    'Alonso: Me molesta no entender cómo funciona algo.\n'
    '\n'
    'Miguel: Por eso siempre terminamos pidiéndote ayuda.',
    {'Alonso': 7}),
   ('Lorenzo',
    'Miguel se acerca a Lorenzo junto a la ventana.\n'
    '\n'
    'Lorenzo: ¿Nunca has querido descubrir algo que nadie conoce?\n'
    '\n'
    'Miguel: Siempre que podamos regresar para contarlo.\n'
    '\n'
    'Lorenzo: Por eso necesito que vengas conmigo.',
    {'Lorenzo': 7}),
   ('Fernanda',
    'Miguel ayuda a Fernanda a recoger los platos.\n'
    '\n'
    'Fernanda: Prefiero hacer las cosas antes de esperar a otros.\n'
    '\n'
    'Miguel: No tienes que encargarte siempre de todo.\n'
    '\n'
    'Fernanda sonríe.',
    {'Fernanda': 7}),
   ('Tania',
    'Miguel se sienta junto a Tania.\n'
    '\n'
    'Miguel: Gracias por organizar el viaje.\n'
    '\n'
    'Tania: Tenía ganas de que volviéramos a reunirnos.\n'
    '\n'
    'Miguel: Pues aquí estamos.',
    {'Tania': 7})]),
 ('La estación de comunicaciones',
  '20:10',
  'Lorenzo: Mañana podríamos visitar la estación.\n'
  '\n'
  'Alonso: Puede ser peligroso entrar.\n'
  '\n'
  'Fernanda: Mientras no caminemos durante horas.\n'
  '\n'
  'Lorenzo: ¿Qué dices, Miguel?',
  [('Aceptar acompañarlo',
    'Miguel: Está bien. Mañana vamos.\n\nLorenzo: Sabía que podía contar contigo.',
    {'Lorenzo': 5, 'flags': ['promesa_visitar_estacion']}),
   ('Investigar primero',
    'Miguel: Primero averigüemos qué clase de instalación era.\n'
    '\n'
    'Alonso: Estoy de acuerdo.\n'
    '\n'
    'Lorenzo: Tenemos una investigación pendiente.',
    {'Alonso': 4, 'Lorenzo': 2, 'flags': ['investigar_antes_visita']}),
   ('Desaconsejar visita',
    'Miguel: No conocemos el lugar ni tenemos cobertura.\n'
    '\n'
    'Fernanda: No necesitamos meternos en problemas.\n'
    '\n'
    'Lorenzo: Solo era una sugerencia.',
    {'Lorenzo': -4, 'Fernanda': 3, 'Tania': 2, 'flags': ['visita_desaconsejada']})]),
 ('Las fotografías del viaje',
  '20:18',
  'Fernanda: Miren esta. Lorenzo salió dormido.\n'
  '\n'
  'Lorenzo: Borra eso.\n'
  '\n'
  'Fernanda pasa a IMG_0042.jpg, donde se ve un camino entre los árboles.\n'
  '\n'
  'Miguel: Espera. Regresa a esa foto.',
  [('Ampliar imagen',
    'Miguel amplía la zona de los árboles. Parece haber una silueta humana.\n'
    '\n'
    'Fernanda: No recuerdo haber visto a nadie.\n'
    '\n'
    'Alonso: Podría ser un tronco.\n'
    '\n'
    'Fernanda comparte la imagen con Miguel mediante una conexión local.',
    {'estabilidad': -2, 'evidencias': ['figura_en_bosque']}),
   ('Pedir copia',
    'Miguel: ¿Me pasas esa foto?\n'
    '\n'
    'Fernanda comparte el archivo mediante conexión local.\n'
    '\n'
    'Miguel guarda la copia.',
    {'Fernanda': 2, 'evidencias': ['fotografia_viaje_original']}),
   ('Continuar', 'Miguel: Nada, pensé que había visto algo.\n\nFernanda sigue mostrando fotografías.', {})]),
 ('Lo que Tania no dice',
  '20:27',
  'Tania mira la lluvia desde la ventana.\n'
  '\n'
  'Miguel: ¿Estás bien?\n'
  '\n'
  'Tania: Solo estoy pensando.\n'
  '\n'
  'Tania: ¿Alguna vez has necesitado una respuesta aunque no quieras conocerla?',
  [('Ofrecer apoyo',
    'Miguel: No tienes que hacerlo sola.\n'
    '\n'
    'Tania: No siempre es fácil explicar algunas cosas.\n'
    '\n'
    'Miguel: No tienes que hacerlo ahora.\n'
    '\n'
    'Tania: Gracias.',
    {'Tania': 8, 'flags': ['apoyo_emocional_tania']}),
   ('Preguntar directamente',
    'Miguel: ¿Tiene que ver con esta cabaña?\n\nTania: No quiero hablar de eso ahora. Necesito tiempo.',
    {'Tania': -4, 'flags': ['tania_presionada']}),
   ('Respetar silencio',
    'Miguel: Supongo que todos hemos sentido algo parecido.\n\nTania: Sí.\n\nMiguel decide darle espacio.',
    {'Tania': 3, 'flags': ['espacio_personal_respetado']})]),
 ('La tormenta se aproxima',
  '20:35',
  'Las luces parpadean.\n'
  '\n'
  'Fernanda: Eso no me gusta.\n'
  '\n'
  'Alonso: Seguramente es la tormenta.\n'
  '\n'
  'Tania: Creo que hay un generador atrás.\n'
  '\n'
  'Miguel: Deberíamos prepararnos.',
  [('Asegurar accesos con Fernanda',
    'Miguel y Fernanda revisan los seguros.\n'
    '\n'
    'Fernanda: Algunas ventanas no cierran bien.\n'
    '\n'
    'Aseguran las que pueden.',
    {'Fernanda': 4, 'flags': ['accesos_asegurados']}),
   ('Revisar tablero con Alonso',
    'Alonso localiza el tablero en el pasillo.\n'
    '\n'
    'Alonso: El generador tiene un circuito independiente.\n'
    '\n'
    'Miguel memoriza su ubicación.',
    {'Alonso': 4, 'flags': ['tablero_electrico_conocido']}),
   ('Preparar sala',
    'Miguel, Lorenzo y Tania despejan la mesa y reúnen suministros.\n'
    '\n'
    'Miguel: Si pasa algo, permanezcamos juntos.',
    {'Lorenzo': 2, 'Tania': 2, 'flags': ['zona_segura_preparada']})]),
 ('En completa oscuridad',
  '20:40',
  'Las luces se apagan de golpe. En la oscuridad, Miguel oye un susurro junto a su oído.\n'
  '\n'
  'Voz desconocida: Miguel...\n'
  '\n'
  'Fernanda: ¿Todos están bien?\n'
  '\n'
  'Alonso: No se muevan. Buscaré mi teléfono.',
  [('Buscar iluminación',
    'Miguel busca una fuente de luz. Los muebles vuelven a distinguirse.\n'
    '\n'
    'Fernanda: Bien. Ahora podemos vernos.',
    {'flags': ['iluminacion_disponible']}),
   ('Mantener grupo unido',
    'Miguel: Nadie se mueva. ¿Están todos aquí?\n'
    '\n'
    'Alonso: Aquí.\n'
    '\n'
    'Lorenzo: Estoy bien.\n'
    '\n'
    'Tania: También estoy aquí.\n'
    '\n'
    'Fernanda confirma su presencia.',
    {'Fernanda': 3, 'Tania': 3, 'flags': ['grupo_reunido']}),
   ('Investigar susurro',
    'Miguel avanza hacia el pasillo.\n'
    '\n'
    'Miguel: ¿Quién me llamó?\n'
    '\n'
    'Alonso: ¿De qué hablas?\n'
    '\n'
    'Fernanda: Regresa con nosotros.\n'
    '\n'
    'Una respiración parece llegar desde el pasillo.',
    {'exposicion': 5, 'estabilidad': -4, 'flags': ['susurro_investigado']})]),
 ('El generador',
  '20:45',
  'Alonso comprueba el tablero.\n'
  '\n'
  'Alonso: Falló el suministro principal.\n'
  '\n'
  'Tania: El generador está en una construcción detrás de la cabaña.\n'
  '\n'
  'Fernanda: Podemos ir a encenderlo.\n'
  '\n'
  'Lorenzo: ¿Con esta lluvia?',
  [('Acompañar a Alonso',
    'Miguel y Alonso salen bajo la lluvia. Alonso pone en marcha el generador mientras Miguel distingue una '
    'luz roja entre los árboles.\n'
    '\n'
    'Miguel: ¿Viste eso?\n'
    '\n'
    'Alonso: ¿Qué cosa?\n'
    '\n'
    'Regresan a la cabaña.',
    {'Alonso': 5, 'evidencias': ['luz_roja_bosque'], 'generador_encendido': True}),
   ('Enviar a Fernanda y Alonso',
    'Fernanda acompaña a Alonso. Minutos después vuelve la electricidad y ambos regresan empapados.\n'
    '\n'
    'Fernanda: Algo se movía entre los árboles.\n'
    '\n'
    'Alonso: Seguramente un animal.\n'
    '\n'
    'Fernanda: No parecía un animal.',
    {'Fernanda': 4, 'flags': ['fernanda_observo_figura'], 'generador_encendido': True}),
   ('Permanecer dentro',
    'Miguel: Esperemos a que disminuya la tormenta.\n'
    '\n'
    'Tania: Es mejor que arriesgarnos afuera.\n'
    '\n'
    'El grupo permanece dentro, usando los teléfonos para iluminarse.',
    {'Tania': 4, 'Fernanda': -2, 'generador_encendido': False})]),
 ('Una voz en el pasillo',
  '20:55',
  'Miguel escucha una voz desde el pasillo.\n'
  '\n'
  'Voz de Tania: Miguel, ven. Necesito ayuda.\n'
  '\n'
  'Tania aparece detrás de él con unas mantas.\n'
  '\n'
  'Miguel: ¿Acabas de llamarme?\n'
  '\n'
  'Tania: No.\n'
  '\n'
  'Voz de Tania: Miguel...',
  [('Mantener a Tania cerca',
    'Miguel: Quédate aquí. Escuché tu voz en el pasillo.\n'
    '\n'
    'Tania: Pero estaba detrás de ti.\n'
    '\n'
    'La voz no vuelve a escucharse.',
    {'Tania': 5, 'flags': ['tania_protegida']}),
   ('Investigar con Fernanda',
    'Miguel pide a Fernanda que lo acompañe. Revisan el pasillo y no encuentran a nadie.\n'
    '\n'
    'Fernanda: Aquí no hay nada.\n'
    '\n'
    'Miguel observa una puerta que se mueve ligeramente.',
    {'Fernanda': 4, 'estabilidad': -3, 'flags': ['pasillo_investigado']}),
   ('Responder',
    'Miguel: ¿Quién está ahí?\n'
    '\n'
    'Voz de Miguel: ¿Quién está ahí?\n'
    '\n'
    'Tania deja caer una manta.\n'
    '\n'
    'Tania: Miguel, no vuelvas a responder.',
    {'exposicion': 10, 'estabilidad': -7, 'flags': ['imitacion_voz_miguel']})]),
 ('La frecuencia desconocida',
  '21:02',
  'Alonso ajusta la radio de onda corta. El receptor funciona con baterías, independientemente del '
  'suministro de la cabaña.\n'
  '\n'
  'Alonso: Solo recibo interferencia.\n'
  '\n'
  'Lorenzo: Espera. Creo que escuché algo.',
  [('Sintonizar señal',
    'Miguel ajusta el dial. El ruido disminuye.\n'
    '\n'
    'Radio: Estación V-13... protocolo de emergencia... no respondan...\n'
    '\n'
    'La señal se corta.',
    {'exposicion': 6, 'evidencias': ['advertencia_radio']}),
   ('Registrar transmisión',
    'Miguel: Alonso, graba esto.\n'
    '\n'
    'Alonso utiliza su teléfono.\n'
    '\n'
    'Radio: Protocolo... frecuencia... diecisiete...\n'
    '\n'
    'Alonso: Listo. Podemos revisarlo después.',
    {'Alonso': 4, 'exposicion': 2, 'evidencias': ['grabacion_radio']}),
   ('Apagar radio',
    'Miguel apaga la radio.\n\nLorenzo: ¿Por qué?\n\nMiguel: Prefiero no escuchar más voces.',
    {'Lorenzo': -3, 'flags': ['radio_apagada']})]),
 ('Los pasos del piso superior',
  '21:08',
  'Se escuchan pasos sobre el techo. Miguel cuenta a sus amigos: los cinco están en la sala.\n'
  '\n'
  'Fernanda: Voy a subir.\n'
  '\n'
  'Alonso: Espera. No sabemos qué hay arriba.',
  [('Subir con Fernanda',
    'Miguel y Fernanda revisan las habitaciones superiores. Están vacías. En el pasillo hay huellas húmedas '
    'que terminan frente a una pared.\n'
    '\n'
    'Fernanda: Tenemos que bajar.',
    {'Fernanda': 5, 'exposicion': 4, 'estabilidad': -5, 'evidencias': ['huellas_imposibles']}),
   ('Revisar con Lorenzo',
    'Miguel y Lorenzo iluminan el extremo de las escaleras. Una sombra cruza el pasillo.\n'
    '\n'
    'Lorenzo: ¿Viste eso?\n'
    '\n'
    'Miguel: Sí.\n'
    '\n'
    'Ambos retroceden.',
    {'Lorenzo': 5, 'exposicion': 3, 'estabilidad': -3, 'evidencias': ['sombra_piso_superior']}),
   ('Permanecer juntos',
    'Miguel: Nadie sube. No debemos separarnos.\n'
    '\n'
    'Fernanda: ¿Y si baja?\n'
    '\n'
    'Miguel: Lo enfrentaremos juntos.\n'
    '\n'
    'Los pasos cesan. Nadie se atreve a romper el silencio.',
    {'Tania': 4, 'Alonso': 2, 'Fernanda': -2, 'flags': ['grupo_no_separado']})]),
 ('Una transmisión imposible',
  '21:10',
  'La interferencia del televisor se estabiliza. Aparece la sala de la cabaña con la hora 21:17:04. El '
  'teléfono de Miguel marca 21:10.\n'
  '\n'
  'Lorenzo: Somos nosotros.\n'
  '\n'
  'Fernanda: ¿Hay cámaras aquí?\n'
  '\n'
  'En la imagen, Alonso deja caer un vaso. El Alonso real permanece inmóvil, con el vaso en la mano. La '
  'grabación parece tener sonido.',
  [('Grabar transmisión',
    'Miguel graba la pantalla con su teléfono.\n\nLorenzo: Guarda eso. Necesitamos una prueba.',
    {'exposicion': 4, 'estabilidad': -3, 'evidencias': ['transmision_futura']}),
   ('Buscar cámara',
    'Miguel revisa las esquinas de la sala.\n'
    '\n'
    'Fernanda: ¿Encontraste algo?\n'
    '\n'
    'Miguel: No. El ángulo corresponde a una pared vacía.',
    {'Fernanda': 3, 'estabilidad': -4, 'evidencias': ['angulo_imposible']}),
   ('Advertir a Alonso',
    'Miguel: Alonso, deja el vaso sobre la mesa.\n'
    '\n'
    'Alonso obedece. La imagen se distorsiona y el vaso roto desaparece.\n'
    '\n'
    'Alonso: ¿Cómo hizo eso?',
    {'Alonso': 5, 'exposicion': 2, 'flags': ['prediccion_alterada']})]),
 ('El sexto integrante',
  '21:17',
  'Lorenzo: Esperen. Cuenten cuántos somos.\n'
  '\n'
  'En la pantalla aparecen seis figuras. Fernanda se gira, pero no hay nadie detrás.\n'
  '\n'
  'Tania: No se acerquen al televisor.',
  [('Examinar figura',
    'Miguel intenta distinguir el rostro de la sexta figura. La silueta carece de rasgos claros, pero su '
    'postura le resulta familiar.\n'
    '\n'
    'Miguel: Parece que está imitando mi postura.',
    {'exposicion': 10, 'estabilidad': -8, 'evidencias': ['sexto_integrante']}),
   ('Alejar al grupo',
    'Miguel: Todos atrás.\n'
    '\n'
    'Fernanda aparta a Lorenzo.\n'
    '\n'
    'Lorenzo: Tenemos que saber qué es.\n'
    '\n'
    'Miguel: No necesitamos acercarnos.',
    {'Fernanda': 4, 'Tania': 3, 'flags': ['grupo_alejado_tv']}),
   ('Cubrir pantalla',
    'Miguel cubre la pantalla con una manta. La interferencia continúa por los altavoces.\n'
    '\n'
    'Tania: Al menos ya no podemos verlo.',
    {'exposicion': -3, 'flags': ['pantalla_cubierta']})]),
 ('El mensaje de emergencia',
  '21:25',
  'El televisor emite una alerta de la estación V-13, fechada el 17/10/1998 a las 23:47:12.\n'
  '\n'
  'Televisor: PRESENCIA NO IDENTIFICADA. NO CONFÍE EN LAS VOCES. NO RESPONDA A SU PROPIA VOZ. LA TRANSMISIÓN '
  'YA HA COMENZADO.\n'
  '\n'
  'Alonso: Es la fecha de la computadora.\n'
  '\n'
  'Tania: Tenemos que salir de aquí.\n'
  '\n'
  'Fernanda: ¿Ahora?',
  [('Evacuar inmediatamente',
    'Miguel: Recojan lo indispensable. Nos vamos.\n'
    '\n'
    'Fernanda toma las llaves.\n'
    '\n'
    'Fernanda: Yo conduzco.\n'
    '\n'
    'Alonso reúne suministros.',
    {'Fernanda': 5, 'Tania': 3, 'flags': ['evacuacion_inmediata']}),
   ('Esperar tormenta',
    'Miguel: No podemos salir sin saber cómo está la carretera.\n'
    '\n'
    'Fernanda: Podríamos accidentarnos.\n'
    '\n'
    'Tania acepta esperar a regañadientes.',
    {'Alonso': 4, 'Tania': -3, 'flags': ['esperar_tormenta']}),
   ('Exigir explicación a Tania',
    'Miguel: Tania, ¿qué está pasando?\n'
    '\n'
    'Tania: No lo sé.\n'
    '\n'
    'Miguel: Has estado evitando nuestras preguntas.\n'
    '\n'
    'Tania: Hay algo que necesito contarles, pero no aquí.',
    {'Tania': -3, 'flags': ['revelacion_pendiente']})])]

TRANSICIONES = ['Alonso señala el reloj en la esquina de la pantalla. Algo no encaja.',
 'Lorenzo señala el explorador, donde aparece una carpeta con un candado.',
 'Alonso sugiere revisar los archivos accesibles. Lorenzo abre una fotografía antigua.',
 'Lorenzo abre la carpeta de grabaciones. Solo contiene un archivo de audio.',
 'Sin que nadie toque el teclado, aparece una ventana de terminal.',
 'Fernanda llama desde la cocina. Los tres dejan la computadora encendida y van a ayudar.',
 'Mientras colocan las últimas provisiones, Alonso intenta explicar el comportamiento del sistema.',
 'Miguel observa los muebles antiguos de la cocina y se pregunta quién vivió allí.',
 'Alonso mira hacia la sala. El monitor sigue iluminado.',
 'Miguel vuelve con los demás a la sala. Lorenzo propone conservar lo que descubrieron.',
 'Fernanda señala las maletas junto a la entrada. Es hora de instalarse.',
 'Miguel regresa al pasillo inferior. Lorenzo está mirando una fotografía enmarcada.',
 'Lorenzo continúa hasta una puerta cerrada al final del pasillo.',
 'Alonso los llama desde la sala. Ha encontrado un mapa.',
 'Alonso saca otro objeto del cajón: una radio portátil cubierta de polvo.',
 'Fernanda llama al grupo desde la cocina para revisar los suministros.',
 'Los demás objetos quedan en la cocina. La lluvia empieza a golpear las ventanas y el grupo se sienta a '
 'cenar.',
 'Cuando terminan de recoger, los cinco se reúnen en la sala. Lorenzo propone visitar la torre.',
 'Fernanda saca su teléfono y muestra fotografías del viaje.',
 'Miguel nota que Tania se ha apartado del grupo y se acerca a ella.',
 'La lluvia golpea con más fuerza los cristales. Un relámpago ilumina el bosque.',
 'Los cinco regresan a la sala. Las luces parpadean dos veces.',
 'Alonso ilumina la sala con su teléfono y propone revisar el generador.',
 'Tania va a buscar mantas mientras los demás esperan en la sala.',
 'Alonso enciende la radio con las baterías que encontró entre los suministros.',
 'La atención del grupo se desplaza hacia el piso superior.',
 'Los cinco se reúnen en la sala. El televisor se enciende sin que nadie lo toque.',
 'Miguel mira la hora en su teléfono. Los minutos transcurren lentamente.',
 'La interferencia cambia de tono. Algo nuevo aparece en la transmisión.',
 'Antes de que puedan actuar, Miguel siente una vibración bajo sus pies.']

FINAL = '21:30 — La cabaña\n\nUn estruendo llega desde las montañas. Los cristales vibran. Los cinco amigos guardan silencio.\n\nFernanda: ¿Qué fue eso?\n\nAlonso se acerca a la ventana, pero la lluvia impide ver el camino. La imagen del televisor desaparece, pero sus altavoces emiten una última voz.\n\nVoz de Miguel: No debimos venir.\n\nLa pantalla queda negra.\n\nFIN DEL CAPÍTULO I — LA LLEGADA\n\nLos cinco siguen vivos.\nPróximo capítulo: La primera transmisión.'
