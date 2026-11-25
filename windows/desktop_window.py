from PySide6.QtCore import QEvent, QPoint, Qt, QTimer
from PySide6.QtGui import QGuiApplication, QKeyEvent, QTextCursor
from PySide6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

class TerminalWindow(QDialog):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowFlags(
            Qt.WindowType.Dialog | Qt.WindowType.FramelessWindowHint
        )
        self.setWindowTitle("CABIN_OS - Terminal")
        self.setFixedSize(900, 520)

        self.setStyleSheet("""
            QDialog {
                background-color: #030603;
                border: 1px solid #4c8c4c;
            }
        """)

        self.mensajes = [
            "CABIN_OS [VERSION 1.04] : ",
            "INICIALIZANDO SISTEMA...",
            "VERIFICANDO ARCHIVOS LOCALES... ",
            "ARCHIVOS ENCONTRADOS.",
            "EcH=0",
            "ULTIMA ACTIVIDAD REGISTRADA: DESCONOCIDA. ",
            "...",
            "PRESIONE ENTER PARA CONTINUAR."
        ]

        self.indice_mensaje = 0
        self.indice_caracter = 0
        self.escribiendo = False
        self.hay_cursor_dibujado = False

        # Contador para las pulsaciones automáticas iniciales
        self.auto_press_restantes = 7

        self.crear_interfaz()
        self.centrar_ventana()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.escribir_texto)

        self.cursor_timer = QTimer(self)
        self.cursor_timer.timeout.connect(self.parpadear_cursor)
        self.cursor_visible = False
        self.cursor_timer.start(500)

        # Timer para simular keyPressEvent automáticamente
        self.auto_key_timer = QTimer(self)
        self.auto_key_timer.timeout.connect(self.simular_enter_automatico)
        self.auto_key_timer.start(3000)

        self.mostrar_siguiente_mensaje()

    def centrar_ventana(self):
        if self.parent() is not None:
            geo_padre = self.parent().frameGeometry()
            punto = geo_padre.center() - QPoint(self.width() // 2, self.height() // 2)
            self.move(punto)
            return

        pantalla = QGuiApplication.primaryScreen()
        if pantalla is not None:
            geo_pantalla = pantalla.availableGeometry()
            punto = geo_pantalla.center() - QPoint(self.width() // 2, self.height() // 2)
            self.move(punto)

    def _borrar_cursor_si_existe(self):
        if not self.hay_cursor_dibujado:
            return

        if self.terminal.toPlainText().endswith("_"):
            cursor = self.terminal.textCursor()
            cursor.movePosition(QTextCursor.MoveOperation.End)
            cursor.deletePreviousChar()
            self.terminal.setTextCursor(cursor)

        self.hay_cursor_dibujado = False

    def _finalizar_linea_actual(self):
        self.timer.stop()
        self._borrar_cursor_si_existe()

        cursor = self.terminal.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        self.terminal.setTextCursor(cursor)

        if self.indice_caracter < len(self.texto_actual):
            self.terminal.insertPlainText(
                self.texto_actual[self.indice_caracter:]
            )
            self.indice_caracter = len(self.texto_actual)

        # Salto de línea fijo al cerrar la línea actual
        self.terminal.insertPlainText("\n")

        self.escribiendo = False
        self.indice_mensaje += 1

    def simular_enter_automatico(self):
        if self.auto_press_restantes <= 0:
            self.auto_key_timer.stop()
            return

        self.auto_press_restantes -= 1

        evento_enter = QKeyEvent(
            QEvent.Type.KeyPress,
            Qt.Key.Key_Return,
            Qt.KeyboardModifier.NoModifier
        )
        self.keyPressEvent(evento_enter)

        if self.auto_press_restantes <= 0:
            self.auto_key_timer.stop()

    def crear_interfaz(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        barra_superior = QWidget()
        barra_superior.setFixedHeight(44)
        barra_superior.setStyleSheet("""
            QWidget {
                background-color: #030603;
                border-bottom: 1px solid #315c31;
            }
        """)

        header_layout = QHBoxLayout(barra_superior)
        header_layout.setContentsMargins(12, 0, 12, 0)
        header_layout.setSpacing(10)

        titulo = QLabel("CABIN_OS // TERMINAL")
        titulo.setStyleSheet("""
            color: #75ff75;
            font-family: Consolas;
            font-size: 16px;
            border: none;
        """)

        hint_esc = QLabel("PRESIONE ESC PARA SALIR")
        hint_esc.setStyleSheet("""
            color: #4c8c4c;
            font-family: Consolas;
            font-size: 13px;
            border: none;
        """)

        header_layout.addWidget(titulo, 0, Qt.AlignmentFlag.AlignVCenter)
        header_layout.addStretch()
        header_layout.addWidget(hint_esc, 0, Qt.AlignmentFlag.AlignVCenter)

        self.terminal = QTextEdit()
        self.terminal.setReadOnly(True)
        self.terminal.setFocusPolicy(
            Qt.FocusPolicy.NoFocus
        )

        self.terminal.setStyleSheet("""
            QTextEdit {
                background-color: #030603;
                color: #75ff75;
                border: none;
                font-family: Consolas;
                font-size: 16px;
                padding: 15px;
            }
        """)

        layout.addWidget(barra_superior)
        layout.addWidget(self.terminal)

    def mostrar_siguiente_mensaje(self):
        if self.indice_mensaje >= len(self.mensajes):
            self.timer.stop()
            self.escribiendo = False
            return

        self._borrar_cursor_si_existe()

        self.texto_actual = self.mensajes[self.indice_mensaje]
        self.indice_caracter = 0
        self.escribiendo = True

        cursor = self.terminal.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        self.terminal.setTextCursor(cursor)

        self.timer.start(35)

    def escribir_texto(self):
        if self.indice_caracter < len(self.texto_actual):
            caracter = self.texto_actual[self.indice_caracter]

            cursor = self.terminal.textCursor()
            cursor.movePosition(QTextCursor.MoveOperation.End)
            self.terminal.setTextCursor(cursor)

            self.terminal.insertPlainText(caracter)
            self.indice_caracter += 1
        else:
            self._finalizar_linea_actual()

    def parpadear_cursor(self):
        if self.escribiendo:
            return

        cursor = self.terminal.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.End)
        self.terminal.setTextCursor(cursor)

        self.cursor_visible = not self.cursor_visible

        if self.cursor_visible:
            if not self.hay_cursor_dibujado:
                self.terminal.insertPlainText("_")
                self.hay_cursor_dibujado = True
        else:
            self._borrar_cursor_si_existe()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Return:
            if self.escribiendo:
                self._finalizar_linea_actual()
            else:
                self.mostrar_siguiente_mensaje()

        elif event.key() == Qt.Key.Key_Escape:
            self.close()

        else:
            super().keyPressEvent(event)

    def closeEvent(self, event):
        self.timer.stop()
        self.cursor_timer.stop()
        self.auto_key_timer.stop()

        super().closeEvent(event)


class DesktopWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("CABIN_OS")
        self.setFixedSize(1280, 720)

        self.setStyleSheet("""
            QWidget {
                background-color: #080d09;
                color: #a6ff9c;
                font-family: Consolas;
            }

            QLabel#barra {
                background-color: #17251a;
                color: #a6ff9c;
                padding: 12px;
                font-size: 16px;
                border-bottom: 1px solid #47794b;
            }

            QPushButton {
                background-color: #142017;
                color: #a6ff9c;
                border: 1px solid #47794b;
                padding: 15px;
                font-size: 15px;
            }

            QPushButton:hover {
                background-color: #29452e;
            }
        """)

        self.crear_escritorio()

    def crear_escritorio(self):

        layout_principal = QVBoxLayout()
        layout_principal.setContentsMargins(0, 0, 0, 0)
        layout_principal.setSpacing(0)

        barra = QLabel(" CABIN_OS     |     SISTEMA LOCAL")
        barra.setObjectName("barra")

        contenido = QWidget()
        layout_contenido = QVBoxLayout()

        bienvenida = QLabel(
            "BIENVENIDO AL SISTEMA CABIN_OS"
        )

        bienvenida.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        bienvenida.setStyleSheet("""
            font-size: 26px;
            font-weight: bold;
        """)

        descripcion = QLabel(
            "SELECCIONE UNA APLICACION"
        )

        descripcion.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        boton_terminal = QPushButton(
            "[ TERMINAL ]"
        )

        boton_terminal.setFixedSize(220, 90)
        boton_terminal.clicked.connect(
            self.abrir_terminal
        )

        layout_contenido.addStretch()
        layout_contenido.addWidget(bienvenida)
        layout_contenido.addWidget(descripcion)
        layout_contenido.addSpacing(30)

        layout_contenido.addWidget(
            boton_terminal,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout_contenido.addStretch()

        contenido.setLayout(layout_contenido)

        pie = QLabel(
            "CABIN_OS  |  ESTADO: ACTIVO"
        )

        pie.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        pie.setStyleSheet("""
            background-color: #101910;
            padding: 10px;
            color: #75a879;
        """)

        layout_principal.addWidget(barra)
        layout_principal.addWidget(contenido)
        layout_principal.addWidget(pie)

        self.setLayout(layout_principal)

    def abrir_terminal(self):

        terminal = TerminalWindow(self)
        terminal.exec()