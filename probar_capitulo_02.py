import sys

from PySide6.QtWidgets import QApplication
from core.game_engine import GameState
from windows.story_window import StoryWindow


class VentanaPrueba(StoryWindow):

    def guardar(self):
        # Evita sobrescribir la partida real.
        return True


app = QApplication(sys.argv)

estado = GameState()

# Simular las 30 decisiones del capítulo I.
for _ in range(30):
    estado.elegir(0)
    estado.avanzar()

# Iniciar directamente en la decisión 031.
ventana = VentanaPrueba(estado)
ventana.showMaximized()

sys.exit(app.exec())
