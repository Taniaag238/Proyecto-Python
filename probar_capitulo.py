"""Abre un capítulo en la interfaz v18 sin escribir la partida de campaña."""
import argparse

from core.game_engine import GameState
from story.campaign import CAPITULOS, DECISIONES_POR_CAPITULO


def preparar_estado(capitulo, elecciones=None):
    inicio = (capitulo - 1) * DECISIONES_POR_CAPITULO
    elecciones = {} if elecciones is None else elecciones
    if not 1 <= capitulo <= len(CAPITULOS) or any(not 1 <= n <= inicio for n in elecciones):
        raise ValueError('Las elecciones de preparación deben pertenecer a capítulos anteriores.')
    estado = GameState()
    for numero in range(1, inicio + 1):
        estado.elegir(elecciones.get(numero, 0))
        estado.avanzar()
    return estado


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('capitulo', type=int, choices=range(1, len(CAPITULOS) + 1))
    parser.add_argument('--previa', action='append', default=[], metavar='DEC:A',
                        help='Reproduce una decisión anterior con su número y letra, por ejemplo 135:C.')
    args = parser.parse_args()
    try:
        elecciones = {}
        for previa in args.previa:
            numero, letra = previa.split(':')
            if len(letra) != 1 or letra.upper() not in 'ABCD':
                raise ValueError('Usa una letra de opción entre A y D.')
            elecciones[int(numero)] = ord(letra.upper()) - ord('A')
        estado = preparar_estado(args.capitulo, elecciones)
    except ValueError as error:
        parser.error(str(error))

    from PySide6.QtWidgets import QApplication
    from windows.story_window import StoryWindow

    app = QApplication([])
    ventana = StoryWindow(estado, capitulo_aislado=args.capitulo)
    ventana.showMaximized()
    return app.exec()


if __name__ == '__main__':
    raise SystemExit(main())
