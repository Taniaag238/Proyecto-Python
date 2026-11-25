
import os

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QGraphicsOpacityEffect
)

from PySide6.QtCore import (
    Qt,
    QTimer,
    QPropertyAnimation
)

from PySide6.QtGui import (
    QPixmap,
    QPainter,
    QPen,
    QColor
)

import random

class VHSOverlay(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setStyleSheet("background-color: transparent;")

        self.setGeometry(0, 0, 1280, 720)

        # Interferencias activas
        self.interferencias = []

        # Actualizar el efecto periodicamente
        self.timer_vhs = QTimer(self)
        self.timer_vhs.timeout.connect(self.actualizar_interferencia)
        self.timer_vhs.start(100)

    def actualizar_interferencia(self):

        self.interferencias = []

        # Probabilidad de que aparezca una interferencia
        if random.random() < 0.10:

            cantidad = random.randint(1, 3)

            for _ in range(cantidad):

                y = random.randint(0, self.height() - 10)
                altura = random.randint(2, 8)
                brillo = random.randint(20, 65)

                self.interferencias.append(
                    (y, altura, brillo)
                )

        self.update()

    def paintEvent(self, event):

        painter = QPainter(self)

        # Lineas horizontales VHS
        pen = QPen(QColor(0, 0, 0, 35), 1)
        painter.setPen(pen)

        for y in range(0, self.height(), 4):
            painter.drawLine(0, y, self.width(), y)

        # Ruido visual
        for _ in range(1800):

            x = random.randint(0, self.width())
            y = random.randint(0, self.height())

            brillo = random.choice([30, 45, 60, 75])

            color = random.choice([
                QColor(255, 255, 255, brillo),
                QColor(0, 0, 0, brillo)
            ])

            painter.setPen(QPen(color, 1))
            painter.drawPoint(x, y)

        # Interferencias horizontales
        for y, altura, brillo in self.interferencias:

            painter.fillRect(
                0,
                y,
                self.width(),
                altura,
                QColor(220, 255, 255, brillo)
            )

            # Pequena franja oscura
            painter.fillRect(
                0,
                y + altura,
                self.width(),
                2,
                QColor(0, 0, 0, 45)
            )

        painter.end()


class IntroWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Frecuencia Muerta")
        self.setFixedSize(1280, 720)

        self.indice_escena = 0
        self.indice_caracter = 0

        self.escribiendo = False
        self.intro_finalizada = False
        self.transicionando = False

        # ==================================
        # ESCENAS
        # ==================================

        self.escenas = [

            {
                "titulo": "FRECUENCIA MUERTA",
                "texto": "Una senal no deberia responder.",
                "imagen": None,
                "duracion": 4000
            },

            {
                "titulo": "EL VIAJE",
                "texto": (
                    "La idea del viaje fue de Tania.\n\n"
                    "Propuso pasar unos dias fuera de la "
                    "ciudad, alejados de las preocupaciones "
                    "y de la rutina.\n\n"
                    "Una oportunidad para reunirse y "
                    "disfrutar de unos dias entre amigos."
                ),
                "imagen": "assets/backgrounds/road.png",
                "duracion": 6500
            },

            {
                "titulo": "LOS CINCO",
                "texto": (
                    "Miguel, Alonso, Lorenzo, Fernanda "
                    "y Tania emprendieron el viaje.\n\n"
                    "Entre conversaciones y planes para "
                    "los proximos dias, el grupo se "
                    "acercaba a su destino.\n\n"
                    "Para la mayoria, solamente era "
                    "una escapada."
                ),
                "imagen": "assets/backgrounds/car.png",
                "duracion": 6500
            },

            {
                "titulo": "LA CABANA",
                "texto": (
                    "Despues de varias horas de camino, "
                    "llegaron a una cabana rodeada de bosque.\n\n"
                    "El lugar parecia apartado de todo.\n\n"
                    "No habia mucho alrededor, solamente "
                    "arboles, silencio y una vieja "
                    "construccion que seria su hogar "
                    "durante los siguientes dias."
                ),
                "imagen": "assets/backgrounds/cabin.png",
                "duracion": 6500
            },

            {
                "titulo": "EL PRIMER INDICIO",
                "texto": (
                    "Dentro de la cabana habia "
                    "una computadora antigua.\n\n"
                    "Parecia llevar mucho tiempo alli.\n\n"
                    "Nadie le presto demasiada atencion "
                    "al principio.\n\n"
                    "Pero Miguel terminaria descubriendo "
                    "que aquella computadora conservaba "
                    "mucho mas que simples archivos."
                ),
                "imagen": "assets/backgrounds/computer.png",
                "duracion": 7000
            }

        ]

        self.crear_interfaz()

        # ==================================
        # TEMPORIZADOR DE ESCRITURA
        # ==================================

        self.timer_escritura = QTimer(self)

        self.timer_escritura.timeout.connect(
            self.escribir_texto
        )

        # ==================================
        # TEMPORIZADOR DE ESCENAS
        # ==================================

        self.timer_escena = QTimer(self)

        self.timer_escena.setSingleShot(True)

        self.timer_escena.timeout.connect(
            self.siguiente_escena
        )

        self.mostrar_escena()

    # ======================================
    # CREAR INTERFAZ
    # ======================================

    def crear_interfaz(self):

        self.setStyleSheet("""
            QWidget {
                background-color: black;
                color: white;
            }
        """)

        # ==================================
        # FONDO
        # ==================================

        self.fondo = QLabel(self)

        self.fondo.setGeometry(
            0, 0, 1280, 720
        )

        self.fondo.lower()

        # Efecto de opacidad del fondo
        self.efecto_fondo = QGraphicsOpacityEffect(
            self.fondo
        )

        self.efecto_fondo.setOpacity(1.0)

        self.fondo.setGraphicsEffect(
            self.efecto_fondo
        )

        # ==================================
        # CAPA VHS
        # ==================================

        # La capa VHS ahora es hija del fondo.
        # Asi permanece encima de la imagen y
        # participa en su transicion de opacidad.

        self.vhs = VHSOverlay(self.fondo)

        self.vhs.raise_()

        # ==================================
        # ANIMACION DE SALIDA
        # ==================================

        self.animacion_salida = QPropertyAnimation(
            self.efecto_fondo,
            b"opacity",
            self
        )

        self.animacion_salida.setDuration(500)

        self.animacion_salida.setStartValue(1.0)
        self.animacion_salida.setEndValue(0.0)

        self.animacion_salida.finished.connect(
            self.cambiar_escena
        )

        # ==================================
        # ANIMACION DE ENTRADA
        # ==================================

        self.animacion_entrada = QPropertyAnimation(
            self.efecto_fondo,
            b"opacity",
            self
        )

        self.animacion_entrada.setDuration(700)

        self.animacion_entrada.setStartValue(0.0)
        self.animacion_entrada.setEndValue(1.0)

        self.animacion_entrada.finished.connect(
            self.terminar_transicion
        )

        # ==================================
        # CONTENEDOR PRINCIPAL
        # ==================================

        self.contenido = QWidget(self)

        self.contenido.setGeometry(
            0, 0, 1280, 720
        )

        self.contenido.setStyleSheet(
            "background-color: transparent;"
        )

        layout = QVBoxLayout(self.contenido)

        layout.setContentsMargins(
            90, 90, 90, 45
        )

        # ==================================
        # PANEL DE NARRACION
        # ==================================

        self.panel = QWidget()

        self.panel.setStyleSheet("""
            QWidget {
                background-color: rgba(0, 0, 0, 190);
                border: 1px solid rgba(180, 180, 180, 55);
                border-radius: 8px;
            }
        """)

        panel_layout = QVBoxLayout(self.panel)

        panel_layout.setContentsMargins(
            35, 25, 35, 22
        )

        panel_layout.setSpacing(18)

        # ==================================
        # TITULO
        # ==================================

        self.titulo = QLabel()

        self.titulo.setAlignment(
            Qt.AlignmentFlag.AlignLeft
        )

        self.titulo.setStyleSheet("""
            color: #eeeeee;
            font-family: Consolas;
            font-size: 27px;
            font-weight: bold;
            background-color: transparent;
            border: none;
        """)

        # ==================================
        # NARRACION
        # ==================================

        self.narracion = QLabel()

        self.narracion.setAlignment(
            Qt.AlignmentFlag.AlignLeft |
            Qt.AlignmentFlag.AlignVCenter
        )

        self.narracion.setWordWrap(True)

        self.narracion.setStyleSheet("""
            color: #d0d0d0;
            font-family: Consolas;
            font-size: 17px;
            background-color: transparent;
            border: none;
        """)

        # ==================================
        # INDICACIONES
        # ==================================

        self.indicacion = QLabel(
            "ENTER - CONTINUAR          ESC - OMITIR INTRODUCCION"
        )

        self.indicacion.setAlignment(
            Qt.AlignmentFlag.AlignRight
        )

        self.indicacion.setStyleSheet("""
            color: #888888;
            font-family: Consolas;
            font-size: 10px;
            background-color: transparent;
            border: none;
        """)

        panel_layout.addWidget(self.titulo)
        panel_layout.addWidget(self.narracion)
        panel_layout.addWidget(self.indicacion)

        # Panel en la parte inferior
        layout.addStretch()
        layout.addWidget(self.panel)

        # Asegurar que el contenido quede
        # por encima del fondo y de la capa VHS.
        self.contenido.raise_()

    # ======================================
    # MOSTRAR ESCENA
    # ======================================

    def mostrar_escena(self):

        if self.indice_escena >= len(self.escenas):

            self.finalizar_intro()
            return

        escena = self.escenas[self.indice_escena]

        self.indice_caracter = 0

        self.texto_actual = escena["texto"]

        self.titulo.setText(
            escena["titulo"]
        )

        self.narracion.setText("")

        # Cargar imagen de fondo
        ruta = escena["imagen"]

        if ruta and os.path.exists(ruta):

            imagen = QPixmap(ruta)

            imagen = imagen.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                Qt.TransformationMode.SmoothTransformation
            )

            self.fondo.setPixmap(imagen)

            self.fondo.setStyleSheet("")

        else:

            self.fondo.setPixmap(QPixmap())

            if self.indice_escena == 0:

                self.fondo.setStyleSheet(
                    "background-color: black;"
                )

            else:

                self.fondo.setStyleSheet(
                    "background-color: #101510;"
                )

        # Mantener la capa VHS sobre la imagen
        self.vhs.raise_()

        self.escribiendo = True

        self.timer_escena.stop()

        self.timer_escritura.start(30)

    # ======================================
    # ESCRITURA PROGRESIVA
    # ======================================

    def escribir_texto(self):

        if self.indice_caracter < len(self.texto_actual):

            texto = self.texto_actual[
                :self.indice_caracter + 1
            ]

            self.narracion.setText(texto)

            self.indice_caracter += 1

        else:

            self.timer_escritura.stop()

            self.escribiendo = False

            duracion = self.escenas[
                self.indice_escena
            ]["duracion"]

            self.timer_escena.start(duracion)

    # ======================================
    # CAMBIAR ESCENA
    # ======================================

    def siguiente_escena(self):

        if self.transicionando or self.intro_finalizada:
            return

        self.timer_escritura.stop()
        self.timer_escena.stop()

        self.transicionando = True

        # Desaparecer solamente el fondo
        self.animacion_salida.start()

    def cambiar_escena(self):

        self.indice_escena += 1

        if self.indice_escena >= len(self.escenas):

            self.finalizar_intro()
            return

        # Cargar la siguiente escena
        self.mostrar_escena()

        # Mostrar el nuevo fondo
        self.animacion_entrada.start()

    def terminar_transicion(self):

        self.transicionando = False

    # ======================================
    # CONTROLES DEL TECLADO
    # ======================================

    def keyPressEvent(self, event):

        if event.key() == Qt.Key.Key_Escape:

            self.finalizar_intro()

        elif self.transicionando:

            return

        elif event.key() in (
            Qt.Key.Key_Return,
            Qt.Key.Key_Enter
        ):

            if self.escribiendo:

                self.timer_escritura.stop()

                self.narracion.setText(
                    self.texto_actual
                )

                self.escribiendo = False

                duracion = self.escenas[
                    self.indice_escena
                ]["duracion"]

                self.timer_escena.start(duracion)

            else:

                self.siguiente_escena()

        else:

            super().keyPressEvent(event)

    # ======================================
    # FINALIZAR INTRODUCCION
    # ======================================

    def finalizar_intro(self):

        if self.intro_finalizada:
            return

        self.intro_finalizada = True

        self.timer_escritura.stop()
        self.timer_escena.stop()

        self.animacion_salida.stop()
        self.animacion_entrada.stop()

        from windows.desktop_window import DesktopWindow

        self.ventana_escritorio = DesktopWindow()

        self.ventana_escritorio.show()

        self.close()
