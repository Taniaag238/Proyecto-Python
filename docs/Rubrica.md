# Frecuencia Muerta — Guía de cumplimiento de la rúbrica

Proyecto de videojuego interactivo en Python y PySide6. Modalidad en equipo. Esta guía facilita la coevaluación; no sustituye la lista de cotejo oficial ni asigna puntos automáticamente.

## 1. Entrega, repositorio y documentación (15 puntos)

| Criterio | Valor | Evidencia y procedimiento de comprobación |
|---|---:|---|
| 1.1 Acceso | 5 | Abrir el repositorio y descargar el paquete Windows desde la publicación definitiva. Verificar permisos, extracción y apertura. Pendiente de publicación y comprobación externa. |
| 1.2 Ejecutable y código fuente | 5 | Ejecutar `Frecuencia_Muerta.exe` dentro de su carpeta de distribución, conservando `_internal/`. Revisar `main.py`, `core/`, `story/`, `windows/`, `assets/` y `requirements.txt`. El equipo confirmó la ejecución local; comprobar el paquete publicado. |
| 1.3 Rutas | 5 | [RUTAS_NARRATIVAS.pdf](RUTAS_NARRATIVAS.pdf): esquema, capítulos, decisiones determinantes, supervivencia y rutas reproducibles. |

## 2. Historia, coherencia y presentación (20 puntos)

| Criterio | Valor | Evidencia y procedimiento de comprobación |
|---|---:|---|
| 2.1 Introducción y contexto | 5 | Iniciar partida nueva; revisar `windows/intro_window.py`. Identificar a Miguel, sus amigos y el viaje a la cabaña. |
| 2.2 Coherencia narrativa | 5 | Completar la ruta A descrita en RUTAS_NARRATIVAS.pdf hasta DEC-300 y revisar el cierre. Las pruebas del motor respaldan la continuidad, pero la valoración narrativa requiere revisar el recorrido. |
| 2.3 Claridad de opciones y mensajes | 5 | Observar una escena de CABIN_OS y otra de la ventana narrativa; elegir mediante botones o enlaces disponibles. Revisar `windows/story_window.py`, generación de opciones alrededor de la línea 571. La interfaz gráfica no exige escribir números en consola. |
| 2.4 Demostración y explicación técnica | 5 | [EXPLICACION_TECNICA.pdf](EXPLICACION_TECNICA.pdf) y RUTAS_NARRATIVAS.pdf. Ejecutar dos rutas distintas según la sección de demostración de esta guía y explicar las estructuras empleadas. |

## 3. Decisiones y ramificación real (30 puntos)

| Criterio | Valor | Evidencia y procedimiento de comprobación |
|---|---:|---|
| 3.1 Volumen mínimo | 12 | `story/campaign.py`, líneas 19–25; diez capítulos de 30 decisiones. Ejecutar el comando de conteo incluido abajo. |
| 3.2 Múltiples opciones | 6 | `tests/test_campana_completa.py`, `test_todas_las_opciones_principales_son_jugables` (líneas 126–143); comprobar opciones y recorridos. |
| 3.3 Consecuencias reales | 6 | Comparar DEC-135 A y C manteniendo A en las demás decisiones: Lorenzo sobrevive en la primera ruta y fallece en la segunda. Revisar `story/future_rules.py` y `test_supervivencia_y_cinco_desenlaces`. |
| 3.4 Múltiples finales | 6 | Probar Frecuencia muerta y V-13 sigue activa según las rutas inferiores. `story/future_rules.py`, función `desenlace`; `tests/test_campana_completa.py`, `test_supervivencia_y_cinco_desenlaces`. |

## 4. Requisitos de programación (35 puntos)

| Criterio | Valor | Evidencia y procedimiento de comprobación |
|---|---:|---|
| 4.1 Variables de estado | 6 | `core/game_engine.py`, líneas 6–26, `GameState`: confianza, vivos, exposición, estabilidad, inventario e historial. Comprobar su uso posterior en `story/future_rules.py`. |
| 4.2 Condicionales | 6 | `core/game_engine.py`, líneas 69–73: reacción de Tania según confianza; líneas 41–57: aplicación de efectos. |
| 4.3 Selección múltiple | 6 | `story/future_rules.py`, líneas 341–356: cadena if/elif/else de `desenlace`, que selecciona uno de cinco finales. |
| 4.4 Modularidad | 6 | `GameState.elegir`, `GameState.avanzar`, `decision_actual`, `desenlace` y funciones de guardado. Consultar EXPLICACION_TECNICA.pdf, página 4. |
| 4.5 Ciclos | 5 | `core/game_engine.py`, líneas 41–51 (for sobre efectos); `core/audio_manager.py`, líneas 31–38 (while sobre cola de audio). |
| 4.6 Validación | 6 | `core/game_engine.py`, líneas 32–36; `windows/story_window.py`, líneas 630–639. Ejecutar `test_entrada_invalida_no_modifica_estado` de `tests/test_ajustes_logica.py`: índices negativos, fuera de rango, texto, None, booleano y decimal. La interfaz conserva la escena ante una opción inválida; comprobar su comportamiento. La entrada se realiza mediante controles gráficos, no mediante consola. |

## Extra multimedia (+5 puntos)

Comprobar fondos, retratos, evidencias visuales, grabaciones, efectos, ambientes e interfaz gráfica durante una partida. Revisar `core/resources.py`, `core/audio_manager.py` y `assets/`. El equipo informó que el ejecutable funciona y completó la lista de aceptación local. Verificar estabilidad y reproducción en el equipo de evaluación.

## Demostración reproducible

Desde la raíz del código fuente, con las dependencias instaladas:

```powershell
python -c "from story.campaign import DECISIONES; print(len(DECISIONES))"
python -m unittest discover -s tests -v
```

Resultados esperados: 300 decisiones y 40 pruebas exitosas. El equipo confirmó previamente las 40 pruebas tras restaurar los archivos auxiliares requeridos.

Las letras siguientes representan la posición de las opciones, no teclas obligatorias:

- Ruta 1: A en todas las decisiones → FRECUENCIA MUERTA.
- Ruta 2: A en todas excepto DEC-284 C → V-13 SIGUE ACTIVA.
- Consecuencia de supervivencia: comparar la ruta 1 con la misma ruta seleccionando C en DEC-135.

Las rutas completas y las otras tres variantes de final se documentan en RUTAS_NARRATIVAS.pdf. Los resultados del motor no sustituyen una demostración audiovisual cuando el evaluador la requiera.

## Alcance y pendientes

- Las referencias de líneas corresponden a la versión corregida utilizada en EXPLICACION_TECNICA.pdf; pueden desplazarse si se edita el código.
- No se realizó una nueva ejecución del juego para redactar esta guía. Los resultados locales se basan en lo comunicado por el equipo.
- Pendiente: publicar código y paquete Windows, verificar acceso y comprobar la distribución fuera del entorno de desarrollo si aún no se ha realizado.
- La rúbrica exige evidencia verificable, no una colección obligatoria de capturas. El evaluador debe registrar sus propias comprobaciones.
- Puntaje base máximo: 100; extra multimedia máximo: 5; calificación final limitada a 10.
