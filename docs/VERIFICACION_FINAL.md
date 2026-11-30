# Frecuencia Muerta — Verificación final

**Estado general.** La versión actual completó la campaña en Qt y pasó las 35 pruebas automatizadas. Se mantienen 300 decisiones, diez capítulos, 202 evidencias posibles, cinco desenlaces, la interfaz v18 y la compatibilidad con guardados v1. Los recursos prioritarios y los cuatro fondos adicionales están presentes y son utilizables. La etapa de desarrollo técnico está concluida y los recursos multimedia son definitivos. El usuario realizará las pruebas manuales de aceptación antes de preparar la entrega definitiva.

## Recursos multimedia

| Recurso | Cantidad | Resultado |
| --- | ---: | --- |
| Fondos PNG | 40 | Carga correcta en Qt y verificación de CRC |
| Imágenes de evidencias PNG | 45 | Carga correcta en Qt, incluidas las 21 prioritarias |
| Retratos PNG | 5 | Carga correcta en Qt |
| Ambientes WAV | 10 | PCM mono de 16 bits a 22 050 Hz. Qt decodificó las muestras |
| Efectos WAV | 17 | Mismo formato y decodificación |
| Grabaciones WAV | 34 | Mismo formato y decodificación. Las 14 prioritarias se reprodujeron por escena y menú |
| **Total** | **151** | **90 PNG y 61 WAV** |

Los 43 recursos del inventario definitivo y los cuatro fondos adicionales existen en sus rutas. No se detectaron archivos idénticos por SHA-256, CRC erróneos ni referencias rotas en las rutas recorridas. Los 128 registros secundarios de III–X pueden existir solo como texto o estado interno según su tipo. Sus rutas reservadas no son archivos requeridos. El muestreo del selector cubrió 34 fondos, 10 ambientes, 17 efectos y 34 grabaciones. La introducción utiliza además `cabin.png`, `car.png`, `computer.png` y `road.png`. Dos variantes oscuras de fondo no se activaron en la muestra. Se comprobó su decodificación.

| Fondo adicional | Asignación confirmada |
| --- | --- |
| `forest_slope.png` | DEC-080–085. La ladera permanece visible durante el accidente y sus consecuencias. |
| `maintenance_shelter.png` | DEC-086 y DEC-090. DEC-087–089 usan interior auxiliar. |
| `station_exterior_day.png` | DEC-126, DEC-130–135 y DEC-137–150. DEC-127–129 mantienen el interior de la caseta. |
| `station_tower_off.png` | DEC-291–294 con corte principal efectivo. Con fuente activa, orden fallida o reactivación se selecciona el exterior anterior. Desde DEC-295 con corte, el bosque se oscurece para la salida antes del alba. |

## Ocho evidencias sustituidas

Cada PNG se decodificó, se desbloqueó con la opción prescrita y quedó disponible desde Evidencias. La inspección humana del contenido visual se realizó sobre copias de revisión fuera del juego. Se conservaron los ocho archivos entregados.

| Evidencia | Decisión | Observación visual |
| --- | --- | --- |
| EV-083 | DEC-123 A | Historial sin servicio y llamada perdida de «Miguel (Tú)». Las llamadas salientes de fondo son detalles añadidos. |
| EV-090 | DEC-131 B | Silueta exterior detrás de la malla. La sobreimpresión `CAM 01` da aspecto de vigilancia a la captura que toma el grupo. |
| EV-113 | DEC-160 B | Señal de CRT con figuras alrededor de una mesa y un sello 21:47. La escena sucede a las 15:45 y describe un pasillo que pasa de vacío a mostrar al grupo. Las siluetas son contables aunque Lorenzo pueda haber muerto. El registro puede representar una señal anómala, pero no sirve como recuento físico. |
| EV-117 | DEC-165 A | Nota de contención atribuida a E. Vargas. Describe el riesgo por observación sostenida cerca del transmisor activo y pide verificar la identidad mediante hechos independientes. |
| EV-142 | DEC-200 A | Dos entradas idénticas con «Miguel», sin diagnóstico ni prioridad visual. |
| EV-158 | DEC-219 B | Dos vasos físicos sobre una mesa, sin marco de CRT visible. La escena describe el vaso de Alonso antes de caer dentro de una transmisión. La discrepancia permanece tanto si Miguel impidió la caída como si ocurrió. |
| EV-174 | DEC-242 A | Carta firmada por E. Vargas. Se leen la negativa de Samuel, la advertencia sobre el circuito cerrado, el orden de aislamiento y la cautela con las voces. |
| EV-196 | DEC-281 C | Nota de comprobación contemporánea. Conserva la incertidumbre y evita un diagnóstico anticipado o un expediente de 1998. |

**Aceptación visual.** El usuario acepta las discrepancias documentadas de EV-113 y EV-158. Ambas imágenes y el resto de las evidencias actuales quedan aprobadas como recursos definitivos.

## Historia, continuidad y sistema de evidencias

- Se recorrieron DEC-001 a DEC-300 en Qt con Miguel como único superviviente. Cada escena presentó fondo, texto y opciones. Se contrastaron 41 recorridos de estado y los puentes de capítulo. En el capítulo III se comprobó el reconocimiento inicial, la salida efectiva tras DEC-069, la convergencia tras elegir ramal, el tendido, el segundo cedimiento, el tramo firme y la llegada al resguardo antes del relevo.
- El puente fijo de DEC-067 todavía dice «Alonso comprueba la recepción» al llegar sin radio a DEC-068. La variante siguiente aclara que no disponen de receptor. Es una discontinuidad menor de texto que queda documentada para aceptación editorial. No cambia la obtención de EV-042.
- La suite comprobó las 32 combinaciones de supervivencia bajo cinco configuraciones de desenlace, los puntos de muerte en DEC-135, 194, 230, 256 y 300 y las consecuencias persistentes. Qt mostró los cinco epílogos en rutas representativas. En el muestreo de diálogo posterior a la muerte no se detectaron intervenciones directas atribuidas a fallecidos. Las voces, recuerdos y pantallas intencionales pueden seguir mostrándolos, como en EV-113. La inspección de todas las variantes narrativas combinatorias excede este muestreo.
- Qt comprobó las 21 fichas visuales prioritarias y la ausencia de tarjeta vacía o aviso modal al obtener una pista textual en DEC-070 y EV-051 en DEC-084. Se revisó el documento de mantenimiento en Documentos, la transcripción en Grabaciones y la conservación de claves de evidencia y efectos en el estado.
- Se corrigió un defecto de presentación en `core/presentacion.py`. Los resultados de varias secciones se separaban una sola vez, por lo que frases de archivo al final quedaban visibles cuando había diálogo o documentos entre ellas. Ahora se filtran los párrafos de almacenamiento previstos sin quitar el contenido de la pista ni alterar el resultado que usa el guardado. La comprobación de regresión cubre DEC-003 en `tests/test_presentacion_final.py`. Las acciones y diálogos que forman parte de la escena siguen disponibles.

## Interfaz, guardado y audio

- Qt mostró el menú principal y las 15 escenas de la introducción. Se abrieron CABIN_OS, Documentos, Grabaciones, Evidencias, Terminal, Inventario, Personajes y Configuración. El recorrido validó la existencia del fondo en cada escena y el recorte proporcional de v18 se conserva en el pintado.
- Se midieron 29 monitores principales a 1000 × 650, 1440 × 850 y 1920 × 1080. Su geometría quedó dentro del panel central y dentro del intervalo de 85–95 % de cada eje. El contenido se ajustó o tuvo barra de desplazamiento cuando hizo falta. También se probó pantalla completa en CABIN_OS, la terminal auxiliar y dos consolas de V-13 mediante la pantalla virtual de Qt. El panel narrativo y los botones mantuvieron sus zonas.
- Se guardaron y recuperaron estados v1 temporales al inicio de cada capítulo. Se abrió DesktopWindow desde la introducción con el guardado de DEC-084 pendiente. EV-051 retuvo sus notas y la respuesta variable de Miguel. La reanudación conservó el estado sin disparar de nuevo el audio de obtención. La consulta desde Grabaciones permite reproducir el fragmento fijo.
- QAudioDecoder decodificó los 61 WAV. Las 14 grabaciones prioritarias alcanzaron el final en su fase de escena u obtención y al abrirlas desde Grabaciones. Se observaron los eventos esperados en secuencia, sin duplicaciones en las colas comprobadas. El cambio de escena actualizó los bucles. El bucle de bosque llegó al estado listo en Qt. Se verificó el control de volumen y silencio. El recorrido no incluyó escucha física de la mezcla.
- EV-042 se comprobó con y sin radio portátil. Sin ella, DEC-068 no reproduce ni concede la grabación. Con ella, se reprodujo la voz al entrar y la interferencia en la fase correspondiente. La respuesta de Miguel en EV-051 se conserva de forma dinámica en texto.

## Pruebas y decisión de entrega

| Verificación | Resultado |
| --- | --- |
| `python -m unittest discover -s tests -q` | **35/35** después de la corrección técnica |
| Campaña Qt fuera de pantalla | **300/300**, 10 capítulos, cierre con Miguel solo |
| Supervivencia y desenlaces | 32 combinaciones por configuración y cinco desenlaces representados en Qt |
| Carga multimedia | **151/151** archivos decodificados y 47 recursos de integración en sus rutas |
| Inspección visual de sustituciones | Ocho imágenes vistas. El usuario aceptó las discrepancias de EV-113 y EV-158 |
| Prueba manual de experiencia | Pendiente en pantalla física y con escucha real |

Para cerrar la entrega, queda validar en el equipo de destino el capítulo III y el paso al relevo, la legibilidad de CABIN_OS y las fichas a pantalla completa, la mezcla de voz con ambientes y efectos, y la reanudación real de una partida con audio. EV-113 y EV-158 cuentan con aceptación visual y se conservan tal como están. Los recursos visuales, audios y la narrativa de campaña se conservaron. No se hicieron commits, push ni merge.