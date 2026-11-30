from dataclasses import replace

from story import chapter_01 as uno, chapter_02 as dos
from story import chapter_03 as tres
from story import chapter_04 as cuatro, chapter_05 as cinco, chapter_06 as seis
from story import chapter_07 as siete, chapter_08 as ocho, chapter_09 as nueve, chapter_10 as diez
from story.estado_bosque import estado_para_narrativa
from story.narrativa_revisada import TRANSICIONES as PUENTES_REVISADOS
from story.profundidad import escena_extra

CAPITULOS = (uno, dos, tres, cuatro, cinco, seis, siete, ocho, nueve, diez)
NUMEROS_ROMANOS = ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X')
TITULOS = ('La llegada', 'La primera transmisión', 'Señales en el bosque',
           'La cinta perdida', 'No confíes en nadie', 'El centro de comunicaciones',
           'La señal está dentro', 'La noche se repite', 'La última advertencia', 'Frecuencia muerta')
DECISIONES_POR_CAPITULO = 30
INICIO_III = 60
INICIO_IV = 90
DECISIONES = [decision for capitulo in CAPITULOS for decision in capitulo.DECISIONES]
TRANSICIONES = [
    PUENTES_REVISADOS.get(numero, transicion)
    for numero, transicion in enumerate(
        (texto for capitulo in CAPITULOS for texto in capitulo.TRANSICIONES), start=1
    )
]
FINAL = diez.FINAL
PUENTE='Los cristales vibran. La imagen desaparece, pero el televisor todavía emite una última voz.\n\nVoz de Miguel: No debimos venir.\n\nLa pantalla queda negra. La lluvia continúa golpeando las ventanas.\n\nFernanda: Eso no fue un trueno.\nAlonso: Parecía venir de la carretera.\nLorenzo: Tenemos que comprobarlo.\nTania: Esperen. No sabemos qué hay afuera.'


def _decision_actual(estado):
    if estado.indice < INICIO_III:
        return DECISIONES[estado.indice]
    if estado.indice < INICIO_IV:
        return tres.decision_para(estado_para_narrativa(estado))
    return CAPITULOS[estado.indice // DECISIONES_POR_CAPITULO].decision_para(estado)


def decision_actual(estado):
    titulo, hora, texto, opciones = _decision_actual(estado)
    numero = estado.indice + 1
    estado_dialogo = estado
    if numero in (66, 111) and estado.pendiente:
        # La conversación abre la escena y refleja la confianza anterior a la elección.
        efectos = opciones[estado.historial[-1]['opcion']][2]
        confianza = {persona: valor - efectos.get(persona, 0)
                     for persona, valor in estado.confianza.items()}
        estado_dialogo = replace(estado, confianza=confianza)
    extra = escena_extra(estado_dialogo, numero)
    if extra and "Presentes:" in texto:
        texto = texto.replace("Presentes:", extra + "\n\nPresentes:", 1)
    elif extra:
        texto += "\n\n" + extra
    return titulo, hora, texto, opciones

def cierre_capitulo(numero, estado):
    if numero == len(CAPITULOS):
        return diez.final_para(estado)
    return CAPITULOS[numero - 1].FINAL


def transicion_actual(estado):
    transicion = TRANSICIONES[estado.indice]
    if estado.indice >= INICIO_IV and sum(estado.vivos.values()) == 1:
        return transicion.replace('El grupo considera', 'Miguel considera')
    return transicion
