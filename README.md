# Frecuencia Muerta

> Una señal no debería responder.

Videojuego narrativo de terror analógico, psicológico y sobrenatural desarrollado en Python con PySide6 como proyecto académico de programación. El jugador controla a Miguel y toma decisiones que afectan la investigación, las relaciones del grupo y su supervivencia.

## Historia

Cinco amigos viajan a una cabaña en la montaña. Una tormenta bloquea el camino de regreso y una transmisión inexplicable los conduce hacia la antigua estación de comunicaciones V-13. Para encontrar una salida deberán investigar el origen de la señal, interpretar las evidencias y decidir en quién confiar.

## Características

- 300 puntos de decisión distribuidos en 10 capítulos.
- Cinco desenlaces determinados por las decisiones acumuladas.
- Cinco personajes con relaciones y supervivencia variables.
- Muertes permanentes dentro de cada partida.
- Inventario, lesiones, cansancio, confianza, exposición y estabilidad mental.
- Documentos, fotografías, grabaciones y terminales interactivas.
- Interfaz gráfica con escenarios, ambientación sonora y efectos de audio.
- Guardado automático y manual del progreso.

## Requisitos

- Windows (plataforma de desarrollo y pruebas).
- Python 3 compatible con PySide6, disponible desde [python.org](https://www.python.org/downloads/).
- PySide6 (incluido en `requirements.txt`).
- Copia completa del proyecto, incluida la carpeta `assets/`.

## Instalación y ejecución

Descarga o clona este repositorio y abre PowerShell en la carpeta raíz del proyecto. Ejecuta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Si PowerShell impide activar el entorno virtual, puedes ejecutar directamente su intérprete sin cambiar la política de ejecución:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## Cómo jugar

1. Selecciona **Iniciar juego** en el menú principal.
2. Lee la narración y selecciona una de las opciones disponibles mediante los botones de decisión.
3. Lee las consecuencias y pulsa **Continuar** para avanzar.
4. Consulta el menú lateral para revisar la información obtenida durante la investigación.

| Menú | Función |
| --- | --- |
| Documentos | Consultar documentos descubiertos. |
| Grabaciones | Reproducir archivos sonoros recuperados. |
| Evidencias | Revisar pistas visuales recopiladas. |
| Terminal | Interactuar con el dispositivo disponible en la escena. |
| Inventario | Consultar objetos y recursos. |
| Personajes | Consultar el estado de los integrantes. |
| Configuración | Ajustar volumen, guardar y alternar pantalla completa. |

Las decisiones pueden tener efectos inmediatos o posteriores. No es posible deshacer una elección dentro de la misma partida. El juego ofrece continuar una partida guardada o comenzar una nueva al llegar al inicio de la campaña.

El progreso se almacena localmente en `~/.frecuencia_muerta/capitulo1.json`, fuera del repositorio.

## Estructura del proyecto

```text
Proyecto-Python/
├── assets/          # Escenarios, personajes, evidencias y audio
├── core/            # Motor, guardado, presentación y recursos
├── docs/            # Documentación de entrega
├── story/           # Capítulos, catálogo y reglas narrativas
├── tests/           # Pruebas automatizadas
├── windows/         # Ventanas e interfaz gráfica
├── main.py          # Punto de entrada
├── requirements.txt
└── README.md
```

La campaña emplea una estructura convergente: cada elección modifica el estado de la partida y las escenas posteriores consultan ese estado para adaptar sus consecuencias. Las reglas de supervivencia y desenlace se separan de la interfaz gráfica.

## Pruebas automatizadas

Desde la raíz del proyecto, con el entorno virtual activo y los recursos completos:

```powershell
python -m unittest discover -s tests -v
```

En la versión corregida se reportaron 40 pruebas superadas. La suite incluye comprobaciones de continuidad, opciones jugables, entradas inválidas, inventario, guardado, supervivencia, desenlaces y recursos multimedia. La ejecución de estas pruebas no sustituye una prueba manual de la interfaz y el audio.

## Documentación

- [Esquema de historia, rutas y desenlaces](docs/RUTAS_NARRATIVAS.pdf).
- [Explicación técnica](docs/EXPLICACION_TECNICA.pdf).
- [Verificación final](VERIFICACION_FINAL.md).
- [Catálogo de evidencias](EVIDENCIAS.md).
- [Contexto del proyecto](CONTEXTO.md).

**Aviso:** la documentación de rutas y evidencias contiene revelaciones de la historia.

## Proyecto académico

El objetivo es aplicar estructuras de control, variables de estado, funciones, ciclos, validación de entradas y programación modular en un videojuego interactivo con consecuencias persistentes.

**Frecuencia Muerta** — Una historia de decisiones, investigación y supervivencia.


## Descarga del videojuego

**Versión 1.0.0 — Windows**

[Descargar Frecuencia Muerta v1.0.0](https://github.com/Taniaag238/Proyecto-Python/releases/tag/v1.0.0)

### Instrucciones de ejecución

1. Descargar el archivo ZIP.
2. Extraer completamente su contenido.
3. Abrir la carpeta `Frecuencia_Muerta`.
4. Ejecutar `Frecuencia_Muerta.exe`.

No es necesario instalar Python ni dependencias adicionales.

**Importante:** no eliminar la carpeta `_internal` ni separar el ejecutable de ella.

[Consultar versiones publicadas](https://github.com/Taniaag238/Proyecto-Python)