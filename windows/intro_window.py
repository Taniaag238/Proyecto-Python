
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QGraphicsOpacityEffect
)

from PySide6.QtCore import (
    Qt,
    QTimer,
    QPropertyAnimation,
    QParallelAnimationGroup,
    QEasingCurve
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

        self.escenas = [{'duracion': 4500,
          'imagen': None,
          'texto': 'Hay señales que nunca debieron encontrar respuesta.',
          'titulo': 'FRECUENCIA MUERTA'},
         {'duracion': 8000,
          'imagen': 'assets/backgrounds/road.png',
          'texto': 'Hacía tiempo que los cinco amigos no pasaban un fin de semana juntos. Tania propuso '
                   'una escapada a una cabaña en las montañas.\n'
                   '\n'
                   'Por una vez, podrían olvidarse de la rutina.',
          'titulo': 'EL VIAJE'},
         {'duracion': 7500,
          'imagen': 'assets/backgrounds/car.png',
          'texto': 'Se conocían desde hacía años. Aunque tenían formas muy distintas de ver las cosas, '
                   'siempre encontraban la manera de seguir juntos.',
          'titulo': 'LOS CINCO'},
         {'duracion': 8500,
          'imagen': None,
          'retrato': 'assets/characters/Miguel.png',
          'texto': '22 años — El observador\n'
                   '\n'
                   'Empático y prudente, suele escuchar antes de juzgar. Intenta mantener unido al grupo, '
                   'aunque bajo presión puede actuar impulsivamente.',
          'titulo': 'MIGUEL'},
         {'duracion': 8500,
          'imagen': None,
          'retrato': 'assets/characters/Alonso.png',
          'texto': '23 años — El racional\n'
                   '\n'
                   'Analítico y escéptico, siente fascinación por la tecnología. Confía en la lógica y le '
                   'cuesta admitir que algo escapa a su comprensión.',
          'titulo': 'ALONSO'},
         {'duracion': 8500,
          'imagen': None,
          'retrato': 'assets/characters/Lorenzo.png',
          'texto': '22 años — El investigador\n'
                   '\n'
                   'Curioso, valiente y persistente. Le atraen los misterios y rara vez abandona una '
                   'pregunta sin respuesta, incluso cuando investigar supone un riesgo.',
          'titulo': 'LORENZO'},
         {'duracion': 9000,
          'imagen': None,
          'retrato': 'assets/characters/Fernanda.png',
          'texto': '23 años — La protectora\n'
                   '\n'
                   'Leal, decidida e impulsiva. Cuando alguien necesita ayuda, actúa sin detenerse a '
                   'pensar en las consecuencias. Su valentía puede convertirse en imprudencia.',
          'titulo': 'FERNANDA'},
         {'duracion': 9500,
          'imagen': None,
          'retrato': 'assets/characters/Tania.png',
          'texto': '22 años — La reservada\n'
                   '\n'
                   'Inteligente y observadora, prefiere escuchar antes que hablar. Aunque aprecia a sus '
                   'amigos, le cuesta expresar lo que siente y suele resolver sus problemas por su cuenta. '
                   'Fue quien organizó el viaje.',
          'titulo': 'TANIA'},
         {'duracion': 10000,
          'imagen': 'assets/backgrounds/car.png',
          'texto': 'Después de varias horas de viaje, las conversaciones comenzaron a apagarse. La '
                   'carretera estaba cada vez más vacía y la señal de los teléfonos había desaparecido.\n'
                   '\n'
                   '—Espero que al menos haya electricidad —comentó Alonso.\n'
                   '—Vinimos a desconectarnos, ¿recuerdas? —respondió Lorenzo.\n'
                   '\n'
                   'Fernanda sonrió y continuó conduciendo, mientras Tania consultaba las indicaciones.',
          'titulo': 'EN EL CAMINO'},
         {'duracion': 10000,
          'imagen': 'assets/backgrounds/road.png',
          'texto': 'A medida que avanzaban, los árboles se hacían más densos. Miguel alcanzó a distinguir '
                   'una antigua torre de comunicaciones entre las montañas.\n'
                   '\n'
                   'La radio comenzó a emitir interferencias.\n'
                   '—Con razón no tenemos señal —murmuró Alonso.\n'
                   '\n'
                   'Fernanda apagó la radio y continuaron su camino.',
          'titulo': 'ENTRE LAS MONTAÑAS'},
         {'duracion': 10000,
          'imagen': 'assets/backgrounds/cabin.png',
          'texto': 'Llegaron a la cabaña cuando comenzaba a oscurecer. Tania sacó las llaves y abrió la '
                   'puerta.\n'
                   '\n'
                   'El interior era más antiguo de lo que esperaban, pero tenía todo lo necesario para '
                   'pasar el fin de semana.\n'
                   '\n'
                   'Mientras algunos descargaban las maletas, los demás comenzaron a explorar las '
                   'habitaciones.',
          'titulo': 'LA LLEGADA'},
         {'duracion': 10000,
          'imagen': 'assets/backgrounds/computer.png',
          'texto': '—Miguel, ven a ver esto —llamó Lorenzo desde la sala.\n'
                   '\n'
                   'En una esquina, sobre un escritorio cubierto de polvo, había una computadora antigua. '
                   'Alonso se acercó al escuchar la conversación.\n'
                   '\n'
                   '—No creo que eso siga funcionando.\n'
                   '—Pues vamos a averiguarlo —respondió Lorenzo.',
          'titulo': 'UN HALLAZGO INESPERADO'},
         {'duracion': 10000,
          'imagen': 'assets/backgrounds/computer.png',
          'texto': 'Miguel apartó la silla y presionó el botón de encendido. Para sorpresa de los tres, la '
                   'computadora respondió.\n'
                   '\n'
                   'El sonido del ventilador llenó el silencio de la habitación mientras el monitor '
                   'comenzaba a iluminarse.\n'
                   '\n'
                   '—Vaya, todavía funciona —dijo Alonso.',
          'titulo': 'EL ENCENDIDO'},
         {'duracion': 10000,
          'imagen': 'assets/backgrounds/computer.png',
          'texto': 'Tras unos segundos, apareció un escritorio con una interfaz anticuada.\n'
                   '\n'
                   '—A ver qué tiene guardado —sugirió Lorenzo.\n'
                   '\n'
                   'Miguel tomó el ratón. Alonso y Lorenzo se quedaron a su lado, mirando la pantalla.',
          'titulo': 'CABIN_OS'},
         {'duracion': 3000, 'imagen': None, 'texto': 'Vista de Miguel',
          'titulo': 'COMPUTADORA DE LA CABAÑA', 'transicion_pc': True}]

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
        self.transicionando = True
        self.grupo_entrada.start()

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

        self.animacion_salida.setDuration(900)

        self.animacion_salida.setStartValue(1.0)
        self.animacion_salida.setEndValue(0.0)

        

        # ==================================
        # ANIMACION DE ENTRADA
        # ==================================

        self.animacion_entrada = QPropertyAnimation(
            self.efecto_fondo,
            b"opacity",
            self
        )

        self.animacion_entrada.setDuration(1200)

        self.animacion_entrada.setStartValue(0.0)
        self.animacion_entrada.setEndValue(1.0)

        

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
            "ENTER - CONTINUAR          ESC - OMITIR INTRODUCCIÓN"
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

        self.retrato = QLabel(self.contenido)
        self.retrato.setGeometry(460, 25, 360, 390)
        self.retrato.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.retrato.setStyleSheet("background-color: #101510; color: #a6b5a6; border: 1px solid #405040; font-family: Consolas; font-size: 18px;")
        self.retrato.hide()

        self.tarjeta_pc = QLabel(self.contenido)
        self.tarjeta_pc.setGeometry(0, 0, 1280, 720)
        self.tarjeta_pc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.tarjeta_pc.setTextFormat(Qt.TextFormat.RichText)
        self.tarjeta_pc.setText('<div style="color:#c6d4c6; font-size:30px;">COMPUTADORA DE LA CABAÑA</div><div style="color:#819481; font-size:18px;">Vista de Miguel</div>')
        self.tarjeta_pc.setStyleSheet("background: transparent; font-family: Consolas;")
        self.tarjeta_pc.hide()

        # Panel en la parte inferior
        layout.addStretch()
        layout.addWidget(self.panel)

        # Asegurar que el contenido quede
        # por encima del fondo y de la capa VHS.
        self.contenido.raise_()
        self.efecto_contenido = QGraphicsOpacityEffect(self.contenido)
        self.efecto_contenido.setOpacity(0.0)
        self.contenido.setGraphicsEffect(self.efecto_contenido)
        self.grupo_salida = QParallelAnimationGroup(self)
        self.grupo_entrada = QParallelAnimationGroup(self)
        for grupo, animacion, inicio, fin, duracion in (
            (self.grupo_salida, self.animacion_salida, 1.0, 0.0, 900),
            (self.grupo_entrada, self.animacion_entrada, 0.0, 1.0, 1200),
        ):
            animacion.setEasingCurve(QEasingCurve.Type.InOutSine)
            grupo.addAnimation(animacion)
            anim = QPropertyAnimation(self.efecto_contenido, b"opacity")
            anim.setDuration(duracion)
            anim.setStartValue(inicio)
            anim.setEndValue(fin)
            anim.setEasingCurve(QEasingCurve.Type.InOutSine)
            grupo.addAnimation(anim)
        self.grupo_salida.finished.connect(self.pausa_transicion)
        self.grupo_entrada.finished.connect(self.terminar_transicion)
        self.timer_pausa = QTimer(self)
        self.timer_pausa.setSingleShot(True)
        self.timer_pausa.timeout.connect(self.cambiar_escena)

    # ======================================
    # MOSTRAR ESCENA
    # ======================================

    def mostrar_escena(self):

        if self.indice_escena >= len(self.escenas):

            self.finalizar_intro()
            return

        escena = self.escenas[self.indice_escena]

        es_pc = escena.get("transicion_pc", False)
        self.panel.setVisible(not es_pc)
        self.tarjeta_pc.setVisible(es_pc)
        if es_pc:
            self.tarjeta_pc.raise_()

        self.indice_caracter = 0

        self.texto_actual = escena["texto"]

        self.titulo.setText(
            escena["titulo"]
        )

        self.narracion.setText("")

        ruta_retrato = escena.get("retrato")
        self.retrato.clear()
        self.retrato.setVisible(bool(ruta_retrato))
        if ruta_retrato:
            retrato = QPixmap(str(BASE_DIR / ruta_retrato)) if (BASE_DIR / ruta_retrato).is_file() else QPixmap()
            if retrato.isNull():
                self.retrato.setText("RETRATO PENDIENTE")
            else:
                self.retrato.setPixmap(retrato.scaled(self.retrato.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
            self.retrato.raise_()

        # Cargar imagen de fondo
        ruta = BASE_DIR / escena["imagen"] if escena["imagen"] else None

        if ruta and os.path.exists(ruta):

            imagen = QPixmap(str(ruta))

            imagen = imagen.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                Qt.TransformationMode.SmoothTransformation
            )

            self.fondo.setPixmap(imagen)

            self.fondo.setStyleSheet("")

        else:

            self.fondo.setPixmap(QPixmap())

            if self.indice_escena == 0 or es_pc:

                self.fondo.setStyleSheet(
                    "background-color: black;"
                )

            else:

                self.fondo.setStyleSheet(
                    "background-color: #101510;"
                )

        # Mantener la capa VHS sobre la imagen
        self.vhs.raise_()

        self.escribiendo = False
        self.timer_escena.stop()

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
            caracter = texto[-1]
            self.timer_escritura.setInterval(300 if caracter in ".!?" else 180 if caracter in ",;:\n" else 50)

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
        self.grupo_salida.start()

    def pausa_transicion(self):
        if not self.intro_finalizada:
            self.timer_pausa.start(500)

    def cambiar_escena(self):

        self.indice_escena += 1

        if self.indice_escena >= len(self.escenas):

            self.finalizar_intro()
            return

        # Cargar la siguiente escena
        self.mostrar_escena()

        # Mostrar el nuevo fondo
        self.grupo_entrada.start()

    def terminar_transicion(self):
        if self.intro_finalizada:
            return
        self.transicionando = False
        if self.escenas[self.indice_escena].get("transicion_pc"):
            self.escribiendo = False
            self.timer_escena.start(3000)
            return
        self.escribiendo = True
        self.timer_escritura.start(50)

    # ======================================
    # CONTROLES DEL TECLADO
    # ======================================

    def keyPressEvent(self, event):

        if event.key() == Qt.Key.Key_Escape:

            self.finalizar_intro()

        elif event.isAutoRepeat() or self.transicionando:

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

        self.timer_pausa.stop()
        self.grupo_salida.stop()
        self.grupo_entrada.stop()
        self.vhs.timer_vhs.stop()

        from windows.desktop_window import DesktopWindow

        self.ventana_escritorio = DesktopWindow()

        self.ventana_escritorio.show()

        self.close()
