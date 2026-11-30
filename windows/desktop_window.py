from PySide6.QtWidgets import QMessageBox
from windows.story_window import StoryWindow
from core.save_manager import cargar, RUTA

class DesktopWindow(StoryWindow):
    """Compatibility entry point used by the existing introduction."""
    def __init__(self):
        estado=None
        if RUTA.exists():
            respuesta=QMessageBox.question(None,'Frecuencia Muerta','¿Continuar la partida guardada?\nNo: comenzar una nueva partida.',QMessageBox.StandardButton.Yes|QMessageBox.StandardButton.No)
            if respuesta==QMessageBox.StandardButton.Yes:
                try: estado=cargar()
                except (OSError,ValueError,KeyError,TypeError) as ex: QMessageBox.warning(None,'Partida',f'No se pudo cargar: {ex}. Se abrirá una partida nueva.')
        super().__init__(estado)
