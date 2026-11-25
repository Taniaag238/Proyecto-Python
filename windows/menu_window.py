
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout
)
from PySide6.QtCore import Qt

class MenuWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Frecuencia Muerta")
        self.setFixedSize(1280, 720)

        self.setStyleSheet("""
            QWidget {
                background-color: #080b09;
                color: #a6ff9c;
                font-family: Consolas;
            }

            QLabel#titulo {
                font-size: 48px;
                font-weight: bold;
                color: #b6ffad;
            }

            QPushButton {
                background-color: #101b13;
                color: #a6ff9c;
                border: 1px solid #67a66b;
                padding: 14px;
                font-size: 18px;
            }

            QPushButton:hover {
                background-color: #24432a;
                color: white;
            }
        """)

        self.crear_interfaz()

    def crear_interfaz(self):

        layout = QVBoxLayout()

        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(25)

        titulo = QLabel("FRECUENCIA MUERTA")
        titulo.setObjectName("titulo")
        titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitulo = QLabel("UNA SEÑAL NO DEBERÍA RESPONDER")
        subtitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        boton_iniciar = QPushButton("INICIAR JUEGO")
        boton_salir = QPushButton("SALIR")

        boton_iniciar.clicked.connect(self.iniciar_juego)
        boton_salir.clicked.connect(self.close)

        layout.addWidget(titulo)
        layout.addWidget(subtitulo)
        layout.addWidget(boton_iniciar)
        layout.addWidget(boton_salir)

        self.setLayout(layout)

    
    def iniciar_juego(self):

        from windows.intro_window import IntroWindow

        self.ventana_intro = IntroWindow()
        self.ventana_intro.show()

        self.hide()
