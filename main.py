import sys

from PySide6.QtWidgets import QApplication
from windows.menu_window import MenuWindow

def main():

    app = QApplication(sys.argv)

    ventana = MenuWindow()
    ventana.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()