from dataclasses import replace
from html import escape
from pathlib import Path
import re
from PySide6.QtWidgets import (QWidget,QVBoxLayout,QHBoxLayout,QLabel,QPushButton,QTextBrowser,QMessageBox,QGridLayout,QSizePolicy,QFrame,QScrollArea,QStyle,QDialog,QToolButton,QSlider)
from PySide6.QtCore import Qt, QPointF, QTimer, QSize, QByteArray
from PySide6.QtGui import QPainter,QPixmap,QColor,QTextCursor,QPen,QBrush,QFont,QPolygonF,QIcon
from PySide6.QtSvg import QSvgRenderer
from core.game_engine import GameState
from core.resources import resources
from core.audio_manager import AudioManager
from core.save_manager import guardar
from core.presentacion import resultado_visible
from story.campaign import (
    CAPITULOS, DECISIONES, DECISIONES_POR_CAPITULO, INICIO_III, INICIO_IV, NUMEROS_ROMANOS,
    TITULOS, PUENTE, cierre_capitulo, decision_actual, transicion_actual,
)
from story.chapter_02 import PREGUNTAS as PREGUNTAS_II
from story.chapter_02 import adaptar_escena
from story.chapter_03 import EVIDENCIAS as EVIDENCIAS_III
from story.chapter_03 import LUGARES as LUGARES_III, PREGUNTAS as PREGUNTAS_III
from story.evidence_catalog import EVIDENCIAS as CATALOGO, archivo_disponible, es_documento
from story.future_rules import corte_activo

PREGUNTAS = ['¿Qué quiere explorar Miguel primero?', '¿Cómo investigará la fecha del sistema?', '¿Qué hará con la carpeta protegida?', '¿Cómo examinará la fotografía?', '¿Qué hará con la grabación dañada?', '¿Cómo reaccionará al mensaje?', '¿Qué les contará a sus amigos?', '¿Qué explicación considera más razonable?', '¿Qué quiere preguntarle a Tania o cómo actuará?', '¿Qué hará con la computadora?', '¿Con quién compartirá lo descubierto?', '¿Dónde se instalará Miguel?', '¿Cómo investigará la fotografía de la cabaña?', '¿Cómo investigará la puerta del sótano?', '¿Qué hará con el mapa?', '¿Qué hará con la radio?', '¿Qué suministro llevará consigo?', '¿Con quién quiere pasar un rato Miguel?', '¿Qué le propone a Lorenzo sobre la estación?', '¿Qué hará con la fotografía del viaje?', '¿Cómo responderá a Tania?', '¿Cómo se preparará para la tormenta?', '¿Cómo reaccionará al apagón?', '¿Quién irá a encender el generador?', '¿Cómo reaccionará a la voz del pasillo?', '¿Qué hará con la señal de radio?', '¿Cómo investigará los pasos o protegerá al grupo?', '¿Cómo reaccionará a la transmisión del futuro?', '¿Qué hará ante la sexta presencia?', '¿Qué hará el grupo ante la alerta?']
ETIQUETAS_OPCIONES = {8: {2: 'Ayudar a Tania'}, 10: {1: 'Investigar con Alonso y Lorenzo', 2: 'Guardar información para sí'}, 11: {0: 'Instalarse abajo', 1: 'Subir con Fernanda', 2: 'Compartir habitación con Alonso'}, 16: {0: 'Llevar botiquín', 1: 'Llevar linterna y baterías', 2: 'Llevar herramientas'}, 17: {0: 'Ir con Alonso', 1: 'Ir con Lorenzo', 2: 'Ir con Fernanda', 3: 'Ir con Tania'}, 23: {0: 'Ir con Alonso', 1: 'Enviar a Fernanda y Alonso', 2: 'Quedarse dentro'}}

PREGUNTAS += PREGUNTAS_II + PREGUNTAS_III
PREGUNTAS += [pregunta for capitulo in CAPITULOS[3:] for pregunta in capitulo.PREGUNTAS]
CLAVES_EVIDENCIA_III = frozenset(EVIDENCIAS_III.values())
PERSONAJES={'Miguel','Alonso','Lorenzo','Fernanda','Tania','Radio','Grabación','Registro','Televisor','CABIN_OS','Operador'}
LUGARES=['Sala · Computadora']*6+['Cocina']*3+['Sala · Computadora','Cocina','Habitaciones','Pasillo','Pasillo · Sótano','Sala','Sala','Cocina','Cocina','Sala','Sala','Sala · Ventana','Cabaña','Sala','Cabaña · Generador','Sala · Pasillo','Sala · Radio','Sala · Escaleras','Sala · Televisor','Sala · Televisor','Sala · Televisor']
LUGARES += ["Sala · Entrada"]*3+["Sala"]*7+["Sótano"]*16+["Sala · Ventana","Sala · Entrada","Sala · Entrada","Sala"]
LUGARES += LUGARES_III
LUGARES += [lugar for capitulo in CAPITULOS[3:] for lugar in capitulo.LUGARES]
PANTALLAS={0:'ESCRITORIO\n\n[ ARCHIVOS ]  [ FOTOGRAFÍAS ]\n[ SISTEMA ]   [ GRABACIONES ]',1:'INFORMACIÓN DEL SISTEMA\n\nVersión: 1.04\nFecha: 17/10/1998  23:47:12\nUsuario: V13_ADMIN\nRed: inactiva   EcH=0',2:'EXPLORADOR\n\nDOCUMENTOS / FOTOGRAFÍAS\nMANTENIMIENTO / GRABACIONES\nUMBRAL [RESTRINGIDO]',3:'VISOR DE IMÁGENES\n\nIMG_017.jpg\n17/10/1998\n[ Personal frente a una torre ]',4:'REPRODUCTOR\n\nPRUEBA_04.wav  ·  00:08\n▂▅▃▆▂▇▃▁▅▂\nRegistro de prueba número cuatro...',5:'TERMINAL\n\nRed inactiva · Origen desconocido\nEcH=1\n> ¿PUEDES ESCUCHARME, MIGUEL?',9:'ESCRITORIO\n\nCABIN_OS · Sistema activo',25:'RADIO V-13\n\nSW · Interferencia\n▂▅▃▆▂▇▃▁▅▂',27:'CAM 01  ·  21:17:04\n\n[ Imagen de la sala ]\nCinco personas · Señal inestable',28:'CAM 01  ·  21:17:04\n\nPRESENCIAS DETECTADAS: 06',29:'V-13 / ALERTA DE EMERGENCIA\n\nPRESENCIA NO IDENTIFICADA\nNO CONFÍE EN LAS VOCES\nNO RESPONDA A SU PROPIA VOZ\nLA TRANSMISIÓN YA HA COMENZADO.'}
RESULTADOS={0:['EXPLORADOR\nDOCUMENTOS / MANTENIMIENTO','SISTEMA LOCAL\nRed: inactiva','GALERÍA\n[ Instalaciones y personal ]'],1:[None,None,'ERROR 013 — RELOJ PROTEGIDO'],2:['UMBRAL\nUsuario: V13_ADMIN\nIntroduzca contraseña: ********','UMBRAL\nProtección independiente','REGISTRO DE MANTENIMIENTO\nResponsable: E. Vargas\nReferencia: V-13\nProtocolo P04'],3:['IMG_017.jpg · AMPLIACIÓN\nE. VARGAS — PERSONAL DE INVESTIGACIÓN',None,None],4:['PRUEBA_04.wav\nNo responde... está repitiendo...',None,'REPRODUCTOR CERRADO'],5:['> ¿Quién eres?\nIDENTIFICACIÓN RECIBIDA\nGRACIAS, MIGUEL. EcH=2','CANAL ACTIVO\nConexión externa inactiva\nERROR DE IDENTIFICACIÓN','MIGUEL.\n[ Terminal cerrada ]'],9:['SISTEMA APAGADO','SIN ALIMENTACIÓN','SISTEMA ACTIVO'],25:['...estación V-13...\n...no respondan...','REGISTRO DE AUDIO\n...protocolo... frecuencia... diecisiete...','RADIO APAGADA'],27:[None,None,'CAM 01\n[ Predicción alterada ]'],28:['CAM 01\n[ Figura desconocida ]',None,'PANTALLA CUBIERTA']}

ICONOS = {
 'folder':'<path d="M3 7V5h7l3 3h8v12H3z"/><path d="M3 10h19l-3 10"/>',
 'audio':'<path d="M2 12h2m2-5v10m4-15v20m4-17v14m4-12v10m4-5h1"/>',
 'search':'<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8" cy="8" r="2"/><path d="m4 18 6-6 4 4 3-3 4 5"/>',
 'terminal':'<rect x="2" y="3" width="20" height="18" rx="2"/><path d="m6 8 4 4-4 4m7 0h5"/>',
 'bag':'<rect x="5" y="6" width="14" height="16" rx="3"/><path d="M9 6V3h6v3M5 15h14M9 12h6"/>',
 'users':'<circle cx="9" cy="7" r="4"/><path d="M2 21v-3a7 7 0 0 1 14 0v3M16 3a4 4 0 0 1 0 8m2 3a6 6 0 0 1 4 6"/>',
 'settings':'<path d="m9 3 1-2h4l1 2 3 2 3 0 2 4-2 2v2l2 2-2 4-3 0-3 2-1 2h-4l-1-2-3-2H3l-2-4 2-2v-2L1 9l2-4h3z"/><circle cx="12" cy="12" r="4"/>',
 'medical':'<rect x="3" y="6" width="18" height="15" rx="2"/><path d="M8 6V3h8v3M12 9v9m-4-4h8"/>',
 'flashlight':'<path d="M8 3h8v5l-2 4v9h-4v-9L8 8zM8 8h8M10 15h4"/>',
 'battery':'<rect x="6" y="4" width="12" height="18" rx="2"/><path d="M10 4V2h4v2m-5 9h6m-3-3v6"/>',
 'tools':'<path d="m14 6 4-4 3 3-4 4-3-1L5 21l-3-3 10-11z"/>',
 'map':'<path d="m2 5 7-3 6 3 7-3v17l-7 3-6-3-7 3zM9 2v17M15 5v17"/>',
 'radio':'<rect x="3" y="8" width="18" height="13" rx="2"/><path d="m5 8 14-6M6 12h6m-6 3h6m-6 3h6"/><circle cx="17" cy="15" r="2"/>',
 'key':'<circle cx="8" cy="8" r="5"/><path d="m12 12 9 9m-4-4 3-3m-6 0 3-3"/>',
 'memory':'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 3v6m4-6v6m4-6v6M8 16h8"/>',
 'pin':'<path d="M20 9c0 6-8 13-8 13S4 15 4 9a8 8 0 0 1 16 0z"/><circle cx="12" cy="9" r="3"/>'}
def icono(nombre,tamano=32):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#94d4af" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{ICONOS[nombre]}</svg>'
    pix=QPixmap(tamano*2,tamano*2); pix.fill(Qt.GlobalColor.transparent)
    painter=QPainter(pix); QSvgRenderer(QByteArray(svg.encode())).render(painter); painter.end(); pix.setDevicePixelRatio(2)
    return QIcon(pix)

def separar(texto, dispositivo=False, *, dialogo_en_linea=False):
    if dialogo_en_linea:
        texto = re.sub(r' ?\[([^\[\]\n]+)\]:', r'\n\1:', texto)
    partes=[]
    for linea in texto.splitlines():
        linea=linea.strip()
        if not linea: continue
        nombre,sep,frase=linea.partition(':')
        if dispositivo and nombre in ('CABIN_OS','Voz en pantalla','Registro','Grabación','Radio','Televisor'): continue
        if sep and (nombre in PERSONAJES or nombre=='Operador' or nombre.startswith('Voz') or
                    (dialogo_en_linea and nombre.endswith(', cinta'))):
            partes.append(f'<p style="margin:9px 0"><b>[{escape(nombre)}]:</b> {escape(frase.strip())}</p>')
        else: partes.append(f'<p style="margin:10px 0;color:#b8bdb5"><i>{escape(linea)}</i></p>')
    return ''.join(partes)


IMAGEN_EVIDENCIA={'identificacion_vargas':'archivo_zoom','residencia_auxiliar_v13':'cabana','sendero_antiguo':'cabana','ubicacion_estacion_v13':'mapa','figura_en_bosque':'viaje_zoom','fotografia_viaje_original':'viaje','transmision_futura':'camara','angulo_imposible':'camara','sexto_integrante':'seis'}
IMAGEN_EVIDENCIA.update({'luz_intermitente': 'ev024_luz_intermitente', 'carta_elena': 'ev025_carta_elena', 'fotografia_familiar': 'ev026_fotografia_familiar', 'registro_personal': 'ev027_registro_personal', 'director_proyecto': 'ev028_director', 'participacion_elena': 'ev029_expediente_elena', 'proyecto_umbral': 'ev030_proyecto_umbral', 'advertencia_sotano': 'ev031_advertencia_sotano', 'manual_terminal': 'ev032_manual_operacion', 'canal_activo': 'ev033_canal_activo', 'comunicacion_1998': 'ev034_comunicacion_1998', 'segunda_voz_terminal': 'ev035_voz_oculta', 'registro_transmision': 'ev036_registro_transmision', 'advertencia_contacto_visual': 'ev037_contacto_visual', 'figura_exterior': 'ev038_figura_exterior', 'imitacion_lorenzo': 'ev039_imitacion_lorenzo'})

def tiene_imagen_evidencia(clave):
    ficha = CATALOGO.get(clave)
    if ficha:
        return ficha['tipo'] == 'imagen' and archivo_disponible(ficha) is not None
    nombre = IMAGEN_EVIDENCIA.get(clave)
    return bool(nombre and (Path(__file__).resolve().parents[1] / 'assets' / 'evidences' / (nombre + '.png')).is_file())


def imagen_html(nombre):
    ruta=Path(__file__).resolve().parents[1]/'assets'/'evidences'/(nombre+'.png')
    if not ruta.is_file(): return '<p>Imagen no disponible.</p>'
    return f'<p align="center"><img src="{ruta.as_uri()}" width="420" /></p>'

def pantalla_html(n,texto,s):
    if not texto: return ''
    opcion=s.historial[-1]['opcion'] if s.pendiente else -1
    imagen={3:'archivo_zoom' if opcion==0 else 'archivo',12:'cabana',14:'mapa',19:'viaje_zoom' if opcion==0 else 'viaje',27:'camara',28:'seis'}.get(n)
    if n==0 and opcion==2: imagen='archivo'
    if n==28 and opcion==2: imagen=None
    if n==27 and opcion==2: imagen=None
    if n==9 and opcion in (0,1): return '<p style="color:#738075">Sin señal</p>'
    if n<6 or n==9:
        apps=['Escritorio','Sistema','Explorador','Visor de imágenes','Reproductor','Terminal']
        barra='<table width="100%" bgcolor="#294a35"><tr><td><b>CABIN_OS 1.04</b></td><td align="right">LOCAL &nbsp; 23:47</td></tr></table>'
        barra+='<p style="color:#8aa58c">ARCHIVOS &nbsp; | &nbsp; FOTOS &nbsp; | &nbsp; AUDIO &nbsp; | &nbsp; SISTEMA</p>'
        barra+='<table width="100%" bgcolor="#42604a"><tr><td><b>'+apps[n if n<6 else 0]+'</b></td><td align="right">_ &nbsp; □ &nbsp; ×</td></tr></table>'
        if n==0 and opcion<0:
            return barra+'<table width="100%" cellspacing="12"><tr><td bgcolor="#203c2a">[ DIR ]<br>Archivos</td><td bgcolor="#203c2a">[ JPG ]<br>Fotografías</td></tr><tr><td bgcolor="#203c2a">[ WAV ]<br>Grabaciones</td><td bgcolor="#203c2a">[ SYS ]<br>Sistema</td></tr></table><p>V13_ADMIN · Sesión local</p>'
        if n==2 and opcion<0:
            return barra+'<p>C:\\CABIN_OS\\</p><table width="100%" cellspacing="6">'+''.join('<tr><td bgcolor="#203c2a">[DIR] '+x+'</td></tr>' for x in ['DOCUMENTOS','FOTOGRAFIAS','MANTENIMIENTO','GRABACIONES','UMBRAL · RESTRINGIDO'])+'</table>'
    else: barra='<table width="100%" bgcolor="#29372e"><tr><td><b>'+('TELÉFONO / GALERÍA' if n==19 else 'V-13 / RECEPTOR' if n==25 else 'V-13 / VIDEO' if n==59 else 'V-13 / CONTROL' if n>=INICIO_IV else 'V-13 / TERMINAL AUXILIAR' if n>=30 else 'V-13 / VIDEO' if n>=27 else 'DOCUMENTO FÍSICO')+'</b></td></tr></table>'
    return barra+(imagen_html(imagen) if imagen else '')+'<p style="white-space:pre-wrap">'+escape(texto).replace('\n','<br>')+'</p>'


MONITORES_V13 = {
    160: 'MONITOR DEL GRUPO', 183: 'CONSOLA AISLADA', 187: 'PANEL DE OBSERVACIÓN',
    192: 'IMAGEN FIJA', 219: 'FOTOGRAMA DE LA CABAÑA', 250: 'CONTROL AISLADO',
    272: 'TRANSMISOR PRINCIPAL ACTIVO', 273: 'SALIDA EXTERIOR', 277: 'IMAGEN DE MIGUEL',
    283: 'SESIÓN DE OBSERVACIÓN', 284: 'CIERRE DEL TRANSMISOR', 285: 'INDICADOR DEL TRANSMISOR',
}
MONITORES_APAGADOS = {(187, 1), (219, 2), (277, 0)}


def monitor_v13(estado):
    numero = estado.indice + 1
    texto = MONITORES_V13.get(numero)
    if texto is None:
        return None
    opcion = estado.historial[-1]['opcion'] if estado.pendiente else -1
    if (numero, opcion) in MONITORES_APAGADOS:
        return None
    if numero == 273 and 'salida_senal_bloqueada' in estado.flags:
        texto += '\nCANAL AISLADO'
    if numero == 283 and 'sesion_cerrada' in estado.flags:
        texto += '\nSESIÓN CERRADA'
    if numero == 285 and estado.pendiente and opcion == 0:
        texto += '\n' + ('DETENIDO' if corte_activo(estado.flags) else 'ACTIVO')
    return texto

class MonitorAjustable(QTextBrowser):
    """Ajusta el documento completo al espacio visible, conservando enlaces."""
    def __init__(self):
        super().__init__()
        self._original = ''
        self.escritorio = False
        self.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self._timer = QTimer(self)
        self._timer.setSingleShot(True)
        self._timer.timeout.connect(self.ajustar)

    def setHtml(self, html):
        self._original = html
        self.ajustar()
        self._timer.start(0)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._timer.start(0)

    def ajustar(self):
        import re
        ancho = self.viewport().width()
        alto = self.viewport().height()
        if ancho < 20 or alto < 20:
            return
        # Escalar también imágenes y espacios HTML, no solo la fuente.
        def render(escala):
            html = re.sub(r'(width|height|cellpadding|cellspacing)="(\d+)"',
                          lambda m: f'{m[1]}="{max(1, int(int(m[2])*escala))}"', self._original)
            html = re.sub(r'(\d+(?:\.\d+)?)px',
                          lambda m: f'{max(1, float(m[1])*escala):.1f}px', html)
            fuente = QFont('Consolas')
            fuente.setPixelSize(max(1, int(16*escala)))
            self.document().setDefaultFont(fuente)
            super(MonitorAjustable, self).setHtml(html)
            self.document().setTextWidth(ancho)
            tam = self.document().size()
            return tam.height() <= alto-2 and tam.width() <= ancho
        if not render(1.25):
            bajo, alto_factor = 0.85, 1.25
            for _ in range(12):
                medio = (bajo+alto_factor)/2
                if render(medio): bajo = medio
                else: alto_factor = medio
            render(bajo)
        self.verticalScrollBar().setValue(0)
        self.horizontalScrollBar().setValue(0)

class Escenario(QFrame):
    def __init__(self):
        super().__init__(); self.imagen=QPixmap(); self.oscuro=False; self.setMinimumSize(320,300)
        self.monitor_principal = False
        QVBoxLayout(self)
        self.ajustar_margenes()

    def configurar_monitor(self, principal):
        self.monitor_principal = principal
        self.ajustar_margenes()

    def ajustar_margenes(self):
        horizontal = round(self.width() * .03) if self.monitor_principal else 16
        vertical = round(self.height() * .03) if self.monitor_principal else 16
        self.layout().setContentsMargins(horizontal, vertical, horizontal, vertical)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.ajustar_margenes()

    def cambiar(self,nombre,oscuro):
        base=Path(__file__).resolve().parents[1]/'assets'/'backgrounds'
        variante=base/(nombre+'_dark.png')
        ruta=variante if oscuro and variante.is_file() else base/(nombre+'.png')
        if not ruta.is_file(): ruta=base/('computer.png' if nombre=='cabin_computer' else 'cabin.png')
        self.imagen=QPixmap(str(ruta)); self.oscuro=oscuro and ruta!=variante; self.update()
    def paintEvent(self,event):
        p=QPainter(self); p.fillRect(self.rect(),QColor('#292e28'))
        if not self.imagen.isNull():
            img=self.imagen.scaled(self.size(),Qt.AspectRatioMode.KeepAspectRatioByExpanding,Qt.TransformationMode.SmoothTransformation)
            p.drawPixmap((self.width()-img.width())//2,(self.height()-img.height())//2,img)
        p.fillRect(self.rect(),QColor(0,0,0,85 if self.oscuro else 0))

class StoryWindow(QWidget):
    def __init__(self,estado=None, *, capitulo_aislado=None):
        super().__init__()
        self.estado=estado or GameState()
        self.capitulo_aislado = capitulo_aislado
        self.limite = capitulo_aislado * DECISIONES_POR_CAPITULO if capitulo_aislado else len(DECISIONES)
        self.audio=AudioManager(self); self._audio_key=None
        self.setWindowTitle('Frecuencia Muerta')
        self.resize(1440,850); self.setMinimumSize(1000,650)
        self.setStyleSheet("""QWidget{background:#090e0c;color:#dce6df;font-family:Consolas;font-size:15px}
        QLabel#marca{color:#91c9aa;font-size:23px;font-weight:bold}
        QLabel#meta,QLabel#ubicacion{color:#91b6a0;font-size:13px}
        QLabel#titulo{font-size:23px;font-weight:bold;color:#b6d9c4}
        QFrame#narrativa,QFrame#lateral,QFrame#elecciones{background:#101a15;border:1px solid #355344;border-radius:7px}
        QPushButton{background:#14251c;border:1px solid #547e65;border-radius:5px;padding:8px;color:#dcece1}
        QPushButton:hover{background:#294638;border-color:#a1d9b6}
        QPushButton:pressed{background:#385e48}
        QPushButton#decision{text-align:left;font-size:14px}
        QPushButton#continuar{background:#294b38;font-weight:bold}
        QPushButton#herramienta{font-size:13px;padding:8px}
        QToolButton{background:transparent;border:1px solid transparent;border-radius:5px;color:#b5d4c1;font-size:12px;padding:3px} QToolButton:hover{background:#20362a;border-color:#547e65} QToolButton:disabled{color:#52685b} QPushButton:checked{background:#395849}
        QTextBrowser{background:#101713;border:0;padding:10px;font-size:16px}
        QTextBrowser#monitor{background:#08150d;color:#b1d7a7;border:5px solid #42604b;border-radius:9px;padding:8px;font-family:Consolas}
        QTextBrowser#cabinOS{background:#080d09;color:#a6ff9c;border:1px solid #47794b;padding:15px;font-family:Consolas;font-size:16px}
        QLabel#indicacion{color:#d6e8dc;font-size:15px;font-weight:bold}
        QScrollBar:vertical{background:#101a15;width:8px} QScrollBar::handle:vertical{background:#547e65;min-height:25px;border-radius:4px} QScrollBar::add-line:vertical,QScrollBar::sub-line:vertical{height:0px}
        """)
        layout=QVBoxLayout(self); layout.setContentsMargins(12,10,12,10); layout.setSpacing(9)
        cabecera=QHBoxLayout(); marca=QLabel('▥  FRECUENCIA MUERTA'); marca.setObjectName('marca'); cabecera.addWidget(marca); cabecera.addStretch()
        self.meta=QLabel(); self.meta.setObjectName('meta'); cabecera.addWidget(self.meta); layout.addLayout(cabecera)
        cuerpo=QHBoxLayout(); cuerpo.setSpacing(10); layout.addLayout(cuerpo,1)
        lateral=QFrame(); lateral.setObjectName('lateral'); lateral.setFixedWidth(145); cuerpo.addWidget(lateral)
        menu=QVBoxLayout(lateral); menu.setContentsMargins(8,12,8,12); menu.setSpacing(3)
        for nombre,clave,fn in [('Documentos','folder',self.documentos),('Grabaciones','audio',self.grabaciones),('Evidencias','search',self.evidencias),('Terminal','terminal',self.abrir_terminal),('Inventario','bag',self.inventario),('Personajes','users',self.personajes),('Configuración','settings',self.ajustes)]:
            b=QToolButton(); b.setText(nombre); b.setIcon(icono(clave)); b.setIconSize(QSize(30,30)); b.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon); b.setSizePolicy(QSizePolicy.Policy.Expanding,QSizePolicy.Policy.Expanding); b.setMinimumHeight(57); b.clicked.connect(fn); menu.addWidget(b)
            if clave=='terminal': self.b_terminal=b
        menu.addStretch()
        izquierda=QVBoxLayout(); izquierda.setSpacing(8); cuerpo.addLayout(izquierda,3)
        self.escenario=Escenario(); self.escenario.setObjectName('escenario'); izquierda.addWidget(self.escenario,1)
        escena_layout=self.escenario.layout()
        self.monitor=MonitorAjustable(); self.monitor.setObjectName('monitor'); self.monitor.setOpenLinks(False); self.monitor.anchorClicked.connect(self.accion_monitor)
        self.monitor.setMinimumHeight(140); self.monitor.setMaximumHeight(210); self.monitor.setMaximumWidth(620); self.monitor.setSizePolicy(QSizePolicy.Policy.Expanding,QSizePolicy.Policy.Expanding); escena_layout.addStretch(1); escena_layout.addWidget(self.monitor,0,Qt.AlignmentFlag.AlignHCenter)
        elecciones=QFrame(); elecciones.setObjectName('elecciones'); izquierda.addWidget(elecciones)
        el=QVBoxLayout(elecciones); el.setContentsMargins(12,10,12,10); el.setSpacing(7)
        self.indicacion=QLabel(); self.indicacion.setObjectName('indicacion'); self.indicacion.setWordWrap(True); self.indicacion.setAlignment(Qt.AlignmentFlag.AlignCenter); el.addWidget(self.indicacion)
        self.opciones=QGridLayout(); self.opciones.setSpacing(6); self.opciones.setColumnStretch(0,1); el.addLayout(self.opciones)
        panel=QFrame(); panel.setObjectName('narrativa'); panel.setMinimumWidth(300); cuerpo.addWidget(panel,2)
        derecha=QVBoxLayout(panel); derecha.setContentsMargins(14,14,14,12); derecha.setSpacing(8)
        etiqueta=QLabel('REGISTRO NARRATIVO'); etiqueta.setObjectName('meta'); derecha.addWidget(etiqueta)
        self.titulo=QLabel(); self.titulo.setObjectName('titulo'); self.titulo.setWordWrap(True); derecha.addWidget(self.titulo)
        self.texto=QTextBrowser(); derecha.addWidget(self.texto,1)
        barra=QHBoxLayout(); layout.addLayout(barra)
        self.ubicacion=QLabel(); self.ubicacion.setObjectName('ubicacion'); pin=QLabel(); pin.setPixmap(icono("pin",26).pixmap(26,26)); barra.addWidget(pin); barra.addWidget(self.ubicacion); barra.addStretch()
        self.silencio=QPushButton('Silenciar'); self.silencio.setCheckable(True); self.silencio.toggled.connect(self.audio.mute); self.silencio.toggled.connect(lambda v:self.silencio.setText('Activar audio' if v else 'Silenciar')); barra.addWidget(self.silencio)
        self.volumen=QSlider(Qt.Orientation.Horizontal); self.volumen.setRange(0,100); self.volumen.setValue(65); self.volumen.setFixedWidth(100); self.volumen.valueChanged.connect(self.audio.set_volume); barra.addWidget(self.volumen)
        omitir=QPushButton('Omitir sonido'); omitir.clicked.connect(self.audio.skip); barra.addWidget(omitir)
        self.mostrar()
    def ventana_emergente(self,titulo,clave,subtitulo,ancho=650,alto=480):
        d=QDialog(self); d.setWindowTitle(titulo); d.resize(ancho,alto)
        d.setStyleSheet(self.styleSheet()+"""
        QDialog{background:#090e0c} QFrame#popupCard{background:#14231b;border:1px solid #355344;border-radius:7px}
        QLabel#popupTitle{font-size:24px;font-weight:bold;color:#94d4af}
        QLabel#popupSub{font-size:12px;color:#91b6a0} QLabel#itemTitle{font-size:16px;font-weight:bold;color:#dcece1}
        QLabel#itemDesc{font-size:13px;color:#a8bdb0} QLabel#itemCount{color:#94d4af;font-weight:bold;font-size:15px}
        QScrollArea{border:0;background:#090e0c} QFrame#popupLine{background:#355344;max-height:1px}
        """)
        l=QVBoxLayout(d); l.setContentsMargins(22,20,22,18); l.setSpacing(12)
        cab=QHBoxLayout(); ico=QLabel(); ico.setPixmap(icono(clave,42).pixmap(42,42)); cab.addWidget(ico)
        tit=QVBoxLayout(); t=QLabel(titulo.upper()); t.setObjectName('popupTitle'); tit.addWidget(t)
        sub=QLabel(subtitulo); sub.setObjectName('popupSub'); sub.setWordWrap(True); tit.addWidget(sub); cab.addLayout(tit,1); l.addLayout(cab)
        linea=QFrame(); linea.setObjectName('popupLine'); linea.setFixedHeight(1); l.addWidget(linea)
        return d,l
    def aviso(self,titulo,mensaje):
        d,l=self.ventana_emergente(titulo,'terminal','FRECUENCIA MUERTA',440,220)
        texto=QLabel(mensaje); texto.setWordWrap(True); l.addWidget(texto,1)
        b=QPushButton('Aceptar'); b.clicked.connect(d.accept); l.addWidget(b); d.exec()
    def documentos(self):
        self.archivo_filtrado('Documentos',lambda k: es_documento(k) if k in CATALOGO else any(x in k for x in ('registro','carta','manual','fecha','protocolo','personal','proyecto','director','advertencia','canal')))
    def archivo_filtrado(self,titulo,filtro):
        d,l=self.ventana_emergente(titulo,'folder','Archivos descubiertos durante la partida',620,440); v=QTextBrowser(); l.addWidget(v)
        v.setHtml(''.join(self.html_evidencia(k) if k in CATALOGO else '<h3>'+escape(k.replace('_',' ').capitalize())+'</h3>' for k in self.estado.evidencias if filtro(k)) or 'No hay archivos descubiertos.'); b=QPushButton('Volver'); b.clicked.connect(d.accept); l.addWidget(b); d.exec()
    def grabaciones(self):
        d,l=self.ventana_emergente('Grabaciones','audio','Archivo sonoro recuperado',560,380)
        pistas={'voz_secundaria':('Prueba 04 alterada','prueba_04_replay'),'grabacion_radio':('Registro de radio','radio_protocol'),'advertencia_radio':('Advertencia de radio','radio_warning')}
        pistas.update({'comunicacion_1998':('Comunicación de 1998','operator_1998'),'segunda_voz_terminal':('Segunda voz oculta','hidden_voice'),'imitacion_lorenzo':('Imitación de Lorenzo','lorenzo_echo')})
        disponibles=[v for k,v in pistas.items() if k in self.estado.evidencias and (self.audio.root/'recordings'/(v[1]+'.wav')).is_file()]
        nuevas = [CATALOGO[k] for k in self.estado.evidencias if k in CATALOGO and CATALOGO[k]['tipo'] == 'audio']
        for ficha in nuevas:
            ruta = archivo_disponible(ficha)
            if ruta:
                disponibles.append(('Reproducir ' + ficha['titulo'], ruta.stem))
        if not disponibles and not nuevas: l.addWidget(QLabel('No hay grabaciones disponibles.'))
        reproduccion_iniciada = False

        def reproducir(archivo):
            nonlocal reproduccion_iniciada
            reproduccion_iniciada = True
            self.audio.play([archivo])

        if nuevas:
            vista = QTextBrowser()
            vista.setHtml(''.join(self.html_evidencia(ficha['clave']) for ficha in nuevas))
            l.addWidget(vista, 1)
        if disponibles:
            area = QScrollArea()
            area.setWidgetResizable(True)
            contenido = QWidget()
            lista = QVBoxLayout(contenido)
            for nombre, archivo in disponibles:
                boton = QPushButton(nombre)
                boton.clicked.connect(lambda checked=False, ruta=archivo: reproducir(ruta))
                lista.addWidget(boton)
            lista.addStretch()
            area.setWidget(contenido)
            l.addWidget(area, 1)
        b=QPushButton('Volver'); b.clicked.connect(d.accept); l.addWidget(b); d.exec()
        if reproduccion_iniciada:
            self.audio.skip()
        d.deleteLater()
    def abrir_terminal(self):
        if not self.monitor.isVisible():
            return
        dialogo = QDialog(self)
        dialogo.setWindowTitle('CABIN_OS' if self.monitor.escritorio else 'Terminal V-13')
        pantalla = self.screen().availableGeometry()
        ancho, alto = (900, 520) if self.estado.indice == 5 else (1280, 720)
        dialogo.resize(min(ancho, pantalla.width() - 40), min(alto, pantalla.height() - 80))
        layout = QVBoxLayout(dialogo)
        visor = MonitorAjustable()
        visor.setObjectName('cabinOS' if self.monitor.escritorio else 'monitor')
        visor.setOpenLinks(False)
        visor.setHtml(self.monitor._original)
        layout.addWidget(visor)
        cerrar = QPushButton('Volver')
        cerrar.clicked.connect(dialogo.accept)
        layout.addWidget(cerrar)

        def abrir_enlace(url):
            pendiente = self.estado.pendiente
            self.accion_monitor(url)
            if self.estado.pendiente != pendiente:
                dialogo.accept()

        visor.anchorClicked.connect(abrir_enlace)
        dialogo.exec()
    def ajustes(self):
        d,l=self.ventana_emergente('Configuración','settings','Preferencias y progreso',500,340)
        b=QPushButton('Guardar partida'); b.clicked.connect(self.guardar_manual); l.addWidget(b)
        b=QPushButton('Alternar pantalla completa'); b.clicked.connect(lambda: (self.showNormal() if self.isFullScreen() else self.showFullScreen(),d.accept())); l.addWidget(b)
        b=QPushButton('Volver'); b.clicked.connect(d.accept); l.addWidget(b); d.exec()
    def personajes(self):
        d,l=self.ventana_emergente('Personajes','users','Estado de los integrantes',750,540); v=QTextBrowser(); l.addWidget(v)
        raiz=Path(__file__).resolve().parents[1]/'assets'/'characters'
        contenido=[]
        lesiones = {'leve': 'Lesión leve', 'atendida_parcial': 'Lesión atendida parcialmente',
                    'atendida': 'Lesión atendida'}
        for nombre,vivo in self.estado.vivos.items():
            ruta=raiz/(nombre+'.png'); foto=f'<img src="{ruta.as_uri()}" width="110">' if ruta.is_file() else ''
            estado = ['Con vida' if vivo else 'Fallecido']
            if vivo and nombre in self.estado.lesiones:
                estado.append(lesiones[self.estado.lesiones[nombre]])
            if vivo and nombre == 'Miguel' and self.estado.cansancio:
                estado.append('Cansado')
            contenido.append(f'<tr><td>{foto}</td><td><h3>{escape(nombre)}</h3>{" · ".join(estado)}</td></tr>')
        v.setHtml('<table cellspacing="12">'+''.join(contenido)+'</table>'); b=QPushButton('Volver'); b.clicked.connect(d.accept); l.addWidget(b); d.exec()
    def cerrar_final(self):
        if self.audio.busy():
            self.indicacion.setText("Espera a que termine el audio o pulsa Omitir sonido."); return
        self.close()
    def closeEvent(self,event):
        self.audio.stop(); super().closeEvent(event)
    def guardar(self):
        if self.capitulo_aislado:
            return False
        try: guardar(self.estado); return True
        except OSError as ex: self.aviso('Error de guardado',str(ex)); return False
    def guardar_manual(self):
        if self.capitulo_aislado:
            self.aviso('Prueba de capítulo', 'El progreso de prueba se mantiene en esta ventana.')
            return
        if self.guardar(): self.aviso('Guardado','Progreso guardado.')
    def inventario(self):
        datos={
            'botiquin':('Botiquín','medical','Material de primeros auxilios.','Usos'),
            'linterna':('Linterna','flashlight','Iluminación portátil para explorar lugares oscuros.','Cantidad'),
            'baterias':('Baterías','battery','Pilas de repuesto para la linterna.','Cantidad'),
            'kit_herramientas':('Kit de herramientas','tools','Herramientas para inspeccionar y reparar equipos.','Cantidad'),
            'mapa_sector_v13':('Mapa del sector V-13','map','Referencia de caminos y alrededores de la estación.','Cantidad'),
            'radio_onda_corta':('Radio de onda corta','radio','Receptor portátil; no permite transmitir.','Cantidad'),
            'cinta_04':('Cinta 04','audio','Cinta recuperada del puesto de relevo.','Cantidad'),
            'llave_sotano':('Llave del sótano','key','Llave de acceso al nivel inferior de la residencia.','Cantidad'),
            'memoria_terminal':('Registro de terminal','memory','Registro conservado de la terminal auxiliar.','Cantidad')}
        objetos=[(k,v) for k,v in self.estado.inventario.items() if v>0]
        d,l=self.ventana_emergente('Inventario','bag',f'Equipo de Miguel  /  {len(objetos):02d} tipos de objetos',740,560)
        area=QScrollArea(); area.setWidgetResizable(True); contenido=QWidget(); lista=QVBoxLayout(contenido); lista.setContentsMargins(0,0,8,0); lista.setSpacing(9)
        if not objetos:
            vacio=QLabel('No llevas ningún objeto todavía.\nLos suministros que recojas aparecerán aquí.'); vacio.setAlignment(Qt.AlignmentFlag.AlignCenter); vacio.setWordWrap(True); lista.addWidget(vacio,1)
        for k,v in objetos:
            nombre,clave,desc,unidad=datos.get(k,(k.replace('_',' ').capitalize(),'bag','Objeto obtenido durante la partida.','Cantidad'))
            tarjeta=QFrame(); tarjeta.setObjectName('popupCard'); fila=QHBoxLayout(tarjeta); fila.setContentsMargins(14,12,14,12); fila.setSpacing(16)
            imagen=QLabel(); imagen.setPixmap(icono(clave,48).pixmap(48,48)); fila.addWidget(imagen)
            textos=QVBoxLayout(); titulo=QLabel(nombre); titulo.setObjectName('itemTitle'); titulo.setWordWrap(True); textos.addWidget(titulo)
            detalle=QLabel(desc); detalle.setObjectName('itemDesc'); detalle.setWordWrap(True); textos.addWidget(detalle); fila.addLayout(textos,1)
            cantidad=QLabel(f'{unidad}\n{v:02d}'); cantidad.setObjectName('itemCount'); cantidad.setAlignment(Qt.AlignmentFlag.AlignCenter); fila.addWidget(cantidad); lista.addWidget(tarjeta)
        lista.addStretch(); area.setWidget(contenido); l.addWidget(area,1)
        nota=QLabel('Los objetos se utilizan cuando la historia lo permite.'); nota.setObjectName('popupSub'); nota.setWordWrap(True); l.addWidget(nota)
        cerrar=QPushButton('Volver a la historia'); cerrar.clicked.connect(d.accept); l.addWidget(cerrar); d.exec()
    def evidencias(self):
        d,l=self.ventana_emergente('Evidencias','search','Pistas recopiladas durante la investigación',700,540)
        vista=QTextBrowser(); l.addWidget(vista)
        vista.setHtml(''.join(self.html_evidencia(k) for k in self.estado.evidencias if tiene_imagen_evidencia(k)) or 'Sin evidencias visuales'); cerrar=QPushButton('Cerrar'); cerrar.clicked.connect(d.accept); l.addWidget(cerrar); d.exec()
    def html_evidencia(self, clave):
        ficha = CATALOGO.get(clave)
        if ficha:
            titulo = f"{ficha['id']} · {ficha['titulo']}"
            ruta = archivo_disponible(ficha) if ficha['tipo'] == 'imagen' else None
            imagen = (f'<p align="center"><img src="{ruta.as_uri()}" width="420" /></p>'
                      if ruta else '')
            nota = ficha['contenido']
            registro = self.estado.notas_evidencias.get(clave, '')
            if clave == 'conversacion_medianoche':
                if '[Voz de Miguel]' in registro:
                    nota = registro
                else:
                    escena = decision_actual(replace(self.estado, indice=ficha['decision'] - 1))[2]
                    nota = '\n\n'.join(filter(None, (escena, registro)))
            elif registro and registro not in nota:
                nota += '\n\nRegistro de la partida:\n' + registro
            return '<h3>' + escape(titulo) + '</h3>' + imagen + separar(nota, dialogo_en_linea=True)
        titulo = '<h3>' + escape(clave.replace('_', ' ').capitalize()) + '</h3>'
        if clave in IMAGEN_EVIDENCIA:
            return titulo + imagen_html(IMAGEN_EVIDENCIA[clave])
        return titulo + separar(self.estado.notas_evidencias.get(clave, ''))
    def boton(self,texto,fn,i=0):
        continuar=texto=='Continuar →' or texto=='Cerrar'
        b=QPushButton(texto if continuar else f'{chr(65+i)}.  {texto}')
        b.setObjectName('continuar' if continuar else 'decision'); b.setMinimumHeight(38); b.setMaximumWidth(16777215)
        b.setSizePolicy(QSizePolicy.Policy.Expanding,QSizePolicy.Policy.Fixed); b.clicked.connect(fn)
        self.opciones.addWidget(b,i,0)
        b.setMinimumWidth(0)
    def mostrar(self, *, evidencias_nuevas=()):
        while self.opciones.count(): self.opciones.takeAt(0).widget().deleteLater()
        s=self.estado; n=s.indice
        fondo,oscuro,ambientes,eventos=resources(s, limite=self.limite, evidencias_nuevas=evidencias_nuevas); self.escenario.cambiar(fondo,oscuro)
        self.audio.ambience(ambientes)
        clave=(n,s.pendiente)
        if clave!=self._audio_key:
            self._audio_key=clave; self.audio.play(eventos)
        if n == self.limite:
            numero = n // DECISIONES_POR_CAPITULO
            self.b_terminal.setEnabled(False)
            self.monitor.hide()
            self.ubicacion.setText('Fin del capítulo' if numero < len(CAPITULOS) else 'Fin de la campaña')
            self.meta.setText(f'CAPÍTULO {NUMEROS_ROMANOS[numero - 1]} · {n}/{len(DECISIONES)} decisiones')
            self.titulo.setText(TITULOS[numero - 1] + ' — Fin del capítulo')
            self.texto.setHtml(separar(cierre_capitulo(numero, s)))
            self.indicacion.setText('Prueba de capítulo finalizada.' if self.capitulo_aislado else 'Progreso guardado automáticamente.')
            self.boton('Cerrar',self.cerrar_final)
            return
        titulo,hora,escena,opciones=decision_actual(s)
        capitulo, local = divmod(n, DECISIONES_POR_CAPITULO)
        romano = NUMEROS_ROMANOS[capitulo]
        self.meta.setText(f'CAPÍTULO {romano} · DECISIÓN {n+1:03}/{len(DECISIONES)} · {hora}')
        self.titulo.setText(titulo); self.ubicacion.setText(LUGARES[n]); self.b_terminal.setEnabled(n<6 or n==9 or 46<=n<=55)
        if n >= INICIO_III and local == 0:
            escena = f'CAPÍTULO {romano} — {TITULOS[capitulo].upper()}\n\n' + escena
        if n==30:
            anterior=s.historial[29]['opcion']
            escena=PUENTE+'\n\nCAPÍTULO II — LA PRIMERA TRANSMISIÓN\n\n'+['Fernanda recoge sus cosas para salir.','Alonso reconsidera esperar después del estruendo.','Tania intenta responder, pero todos miran hacia la carretera.'][anterior]+'\n\n'+escena
        if n==31 and 'inspeccion_entrada' in s.flags: escena='Fernanda y Lorenzo regresan hasta la entrada y describen el derrumbe.\n\n'+escena
        if n==36 and 'identificacion_vargas' in s.evidencias: escena+='\nMiguel reconoce el apellido de la identificación antigua.'
        escena=adaptar_escena(n, escena, s.flags)
        if n==53 and 'eco_respondido' in s.flags: escena+='\nMiguel recuerda que ya había respondido a una voz desconocida.'
        if n==30 and len(s.historial)>=30:
            escena=escena.replace('Tania intenta responder, pero todos miran hacia la carretera.', 'Tania abre la boca para responder, pero Fernanda le pide que esperen hasta comprobar el camino.')
        if n==37 and s.confianza['Tania']>=65: escena+='\nTania: Quería contarles cuando estuviera segura de lo que había encontrado.'
        if n==39 and 'tania_restringe_sotano' in s.flags: escena+='\nMiguel recuerda que Tania había evitado hablar de la puerta.'
        if n==42 and 'acceso_umbral_solicitado' in s.flags: escena+='\nMiguel reconoce el nombre de la carpeta protegida de CABIN_OS.'
        if n==47 and 'canal_prueba_13' in s.evidencias: escena+='\nMiguel reconoce el canal de prueba de la radio.'
        if n==49 and 'contacto_terminal' not in s.flags: escena='Aunque nadie ha respondido, la voz insiste.\n\n'+escena
        if n==50 and 'fecha_1998' in s.evidencias: escena+='\nMiguel recuerda la misma fecha en la computadora.'
        if n==56 and 'accesos_asegurados' in s.flags: escena+='\nFernanda comprueba desde la sala que los cierres siguen en su sitio.'
        pantalla=PANTALLAS.get(n)
        if n >= INICIO_IV:
            pantalla = monitor_v13(s)
        if n==59 and 'bateria_desconectada' in s.flags:
            pantalla='TELEVISOR\nV-13 / CANAL 13\nRECEPCIÓN CONFIRMADA'
        if 46<=n<=55:
            estados={46:'EN ESPERA',47:'CANAL 13 · SEÑAL ESTABLE',48:'RECEPCIÓN · VOZ DESCONOCIDA',49:'RECEPCIÓN · OPERADOR V-13',50:'REGISTRO · 17/10/1998',51:'RECEPCIÓN · PREGUNTA POR ELENA',52:'RECEPCIÓN · VOZ NO IDENTIFICADA',53:'RECEPCIÓN · MIGUEL',54:'MEMORIA INTERNA · REGISTRO DISPONIBLE',55:'RECEPCIÓN CONFIRMADA\nIDENTIFICACIÓN INCOMPLETA\nNO ESTABLECER CONTACTO VISUAL'}
            pantalla='TERMINAL AUXILIAR 02\n'+estados[n]
            if s.pendiente:
                o=s.historial[-1]['opcion']
                cambios={(46,0):'RECEPCIÓN ACTIVADA',(46,1):'RECEPCIÓN ACTIVADA',(46,2):'RECEPCIÓN ACTIVADA',(50,1):'INTERFERENCIA',(50,2):'RECEPTOR APAGADO',(52,2):'ALTAVOZ SILENCIADO',(53,1):'MICRÓFONO DESCONECTADO',(54,0):'REPRODUCCIÓN · SEGUNDA VOZ',(54,1):'REGISTRO EXPORTADO',(54,2):'REGISTRO PROTEGIDO',(55,1):'SIN ALIMENTACIÓN',(55,2):'FIN DE CONSULTA'}
                if (n,o) in cambios: pantalla='TERMINAL AUXILIAR 02\n'+cambios[n,o]
                if (n,o)==(55,2): pantalla=None
            if pantalla and 53<=n<=55 and 'altavoz_silenciado' in s.flags:
                pantalla+='\nALTAVOZ SILENCIADO'
            if pantalla and 54<=n<=55 and 'microfono_desconectado' in s.flags:
                pantalla+='\nMICRÓFONO DESCONECTADO'
        if s.pendiente and n in RESULTADOS: pantalla=RESULTADOS[n][s.historial[-1]['opcion']] or pantalla
        if pantalla and s.pendiente and n==25 and 'protocolo_emergencia_v13' in s.evidencias and s.historial[-1]['opcion']==0: pantalla+='\nSi escucha una voz familiar, no responda.'
        if n in (12,14,19): pantalla = {12:'FOTOGRAFÍA ENMARCADA',14:'MAPA DEL SECTOR V-13',19:'IMG_0042.jpg · Teléfono de Fernanda'}[n]
        if pantalla is not None:
            fuente=s.resultado if s.pendiente else escena
            mensajes=[linea for linea in fuente.splitlines() if linea.partition(':')[0] in ('CABIN_OS','Voz en pantalla','Registro','Grabación','Radio','Televisor')]
            if mensajes and n not in (1,29) and (n != 5 or s.pendiente): pantalla+='\n\n'+'\n'.join(mensajes)
        if s.pendiente and ((n==50 and s.historial[-1]['opcion']==2) or (n==55 and s.historial[-1]['opcion']==1)): pantalla='SIN ALIMENTACIÓN' if n==55 else 'RECEPTOR APAGADO'
        escritorio = n < 6 or n == 9
        self.monitor.escritorio = escritorio
        self.monitor.setObjectName('cabinOS' if escritorio else 'monitor')
        self.monitor.style().unpolish(self.monitor)
        self.monitor.style().polish(self.monitor)
        principal = pantalla is not None and (escritorio or 46 <= n <= 55 or n + 1 in MONITORES_V13 or n in (25, 27, 28, 29, 59))
        ancho_maximo, alto_maximo = (16777215, 16777215) if principal else (900, 320)
        self.monitor.setMaximumSize(ancho_maximo, alto_maximo)
        self.monitor.setMinimumHeight(0 if principal else 180)
        self.escenario.configurar_monitor(principal)
        escena_layout = self.escenario.layout()
        escena_layout.setStretch(0, 0 if principal else 1)
        escena_layout.setStretch(1, 1 if principal else 0)
        escena_layout.setAlignment(self.monitor, Qt.AlignmentFlag(0) if principal else Qt.AlignmentFlag.AlignHCenter)
        self.b_terminal.setText('Ampliar CABIN_OS' if escritorio else 'Ampliar terminal')
        self.b_terminal.setEnabled(pantalla is not None)
        self.monitor.setVisible(pantalla is not None)
        html_monitor = self.contenido_monitor(n, pantalla or '') if escritorio else pantalla_html(n, pantalla or '', s)
        self.monitor.setHtml(html_monitor)
        if n==25 and 'radio_onda_corta' in s.inventario: escena='Miguel entrega la radio a Alonso.\n\n'+escena
        if n==29 and 'pantalla_cubierta' in s.flags: escena='Alonso retira la manta al oír la alarma.\n\n'+escena
        if n==27 and not s.generador_encendido: escena='Alonso: Eso es imposible. El generador sigue apagado.\n\n'+escena
        if n==28:
            escena=('El reloj del teléfono marca las 21:17. Alonso mira el vaso intacto sobre la mesa.' if 'prediccion_alterada' in s.flags else 'El reloj del teléfono marca las 21:17. Alonso se sobresalta y el vaso cae al suelo. La imagen había anticipado exactamente ese movimiento.')+'\n\n'+escena
        if n==23 and s.pendiente and s.historial[-1]['opcion']==1: self.ubicacion.setText('Sala · Esperando a Alonso y Fernanda')
        if n==23 and s.pendiente and s.historial[-1]['opcion']==2: self.ubicacion.setText('Sala')
        if n==7 and 'grupo_informado' not in s.flags: escena=escena.replace('Quizá tenga un programa que se ejecuta automáticamente.','Quizá los archivos pertenezcan a un sistema de mantenimiento automático.').replace('¿Y eso explica todo?','¿Y por qué dejaron todo aquí?')
        lugar=self.ubicacion.text()
        if n==31: lugar='Entrada de la cabaña' if 'inspeccion_entrada' in s.flags else 'Carretera de montaña'
        if n==32: lugar='Entrada de la cabaña · Vista al bosque'
        if n==30 and s.pendiente and s.historial[-1]['opcion'] in (0,1): lugar='Exterior de la cabaña'
        if 40<=n<=55: lugar='Entrada del sótano' if n==40 and not s.pendiente else 'Sótano de la cabaña'
        if n==23 and s.pendiente and s.historial[-1]['opcion']==0: lugar='Cobertizo del generador'
        self.ubicacion.setText(lugar+'  ·  '+hora+' h')
        html=separar(escena, False, dialogo_en_linea=n >= INICIO_IV)
        if s.pendiente:
            html+='<hr><p><a name="continuacion"></a><b>Continuación</b></p>'+separar(resultado_visible(s, tiene_imagen_evidencia),False)+separar(transicion_actual(s)); self.indicacion.setText(''); self.boton('Continuar →',self.avanzar)
            if capitulo >= 1 and local == DECISIONES_POR_CAPITULO - 1 and n + 1 < self.limite:
                html += separar(cierre_capitulo(capitulo + 1, s))
        else:
            self.indicacion.setText(PREGUNTAS[n])
            for i,(nombre,_,__) in enumerate(opciones): self.boton(ETIQUETAS_OPCIONES.get(n, {}).get(i, nombre),lambda checked=False,i=i:self.elegir(i),i)
        self.texto.setHtml(html)
        self.texto.moveCursor(QTextCursor.MoveOperation.Start)
        if s.pendiente: self.texto.scrollToAnchor("continuacion")
    def contenido_monitor(self,n,pantalla):
        s=self.estado
        if n==9 and s.pendiente and s.estado_computadora!='encendida':
            return '<p align="center" style="color:#718074">SIN SEÑAL</p>'
        def enlace(texto,accion):
            return f'<a style="color:#c6e0b9;text-decoration:none;font-weight:bold" href="{accion}">{escape(texto)}</a>'
        if n == 5 and not s.pendiente:
            barra = '<table width="100%" bgcolor="#17251a" cellpadding="12"><tr><td><b>CABIN_OS // TERMINAL</b></td><td align="right">23:47</td></tr></table>'
            mensaje = escape(pantalla).replace('\n', '<br>')
            acciones = enlace('Responder al mensaje', 'choose:0') + ' &nbsp; ' + enlace('Cerrar terminal', 'choose:2')
            return barra + '<p style="color:#a0c795">' + mensaje + '</p><p>' + acciones + '</p>'
        barra='<table width="100%" bgcolor="#17251a" cellpadding="12"><tr><td><b>CABIN_OS | SISTEMA LOCAL</b></td><td align="right">23:47</td></tr></table>'
        barra+='<table width="100%" bgcolor="#203829" cellpadding="4"><tr>'+''.join('<td>'+enlace(t,'app:'+k)+'</td>' for k,t in [('home','Inicio'),('files','Archivos'),('photos','Fotos'),('audio','Audio'),('system','Sistema')])+'</tr></table>'
        if s.pendiente:
            contenido=pantalla_html(n,pantalla,s)
            return contenido
        if n==0:
            cuerpo='<h2 align="center" style="font-size:26px">BIENVENIDO AL SISTEMA CABIN_OS</h2><table width="100%" cellspacing="6" cellpadding="10">'
            for fila in [[('▣  Archivos','choose:0'),('▧  Fotografías','choose:2')],[('▤  Sistema','choose:1'),('♫  Grabaciones','app:audio')]]:
                cuerpo+='<tr>'+''.join('<td bgcolor="#294332">'+enlace(t,k)+'</td>' for t,k in fila)+'</tr>'
            cuerpo+='</table><p>Seleccione una aplicación para comenzar la investigación.</p>'
        elif n==2:
            cuerpo='<h3>C:/CABIN_OS/</h3><table width="100%" cellpadding="8" cellspacing="3">'+''.join('<tr><td bgcolor="#203829">'+enlace(t,k)+'</td></tr>' for t,k in [('DOCUMENTOS','choose:2'),('FOTOGRAFÍAS','app:photos'),('MANTENIMIENTO','choose:2'),('GRABACIONES','app:audio'),('UMBRAL [RESTRINGIDO]','choose:0')])+'</table>'
        elif n==3:
            cuerpo='<h3>IMG_017.jpg</h3>'+imagen_html('archivo')+'<p>'+enlace('Ampliar identificación','choose:0')+'</p>'
        elif n==4:
            cuerpo='<h3>PRUEBA_04.wav</h3><p>00:08 / 00:08</p><p style="font-size:28px">▂▅▃▆▂▇▃▁▅▂</p><p>'+enlace('Reproducir nuevamente','choose:0')+' &nbsp; '+enlace('Cerrar reproductor','choose:2')+'</p><p>Registro de prueba número cuatro... diecisiete de octubre... ¿puede escucharme?</p>'
        elif n==1:
            cuerpo='<h3>Información del sistema</h3><table width="100%" cellpadding="3">'+''.join('<tr><td bgcolor="#203829">'+a+'</td><td>'+b+'</td></tr>' for a,b in [('Versión','1.04'),('Fecha','17/10/1998'),('Hora','23:47:12'),('Usuario','V13_ADMIN'),('Red','INACTIVA'),('EcH','0')])+'</table><p>'+enlace('Ajustar reloj','choose:2')+'</p>'
        else:
            cuerpo='<h3>Control de alimentación</h3><p>'+enlace('Apagar sistema','choose:0')+' &nbsp; '+enlace('Desconectar','choose:1')+'</p>'
        return barra+cuerpo
    def accion_monitor(self,url):
        accion=url.toString(); s=self.estado; n=s.indice
        if not (n<6 or n==9): return
        if accion.startswith('choose:') and not s.pendiente:
            try: i=int(accion.split(':')[1])
            except ValueError: return
            if 0<=i<len(DECISIONES[n][3]): self.elegir(i)
            return
        if not accion.startswith('app:'): return
        app=accion.split(':')[1]
        if n==5 and not s.pendiente:
            self.aviso('CABIN_OS','La terminal está ocupando la pantalla.'); return
        if n==0 and not s.pendiente and app in ('files','photos','system'):
            self.elegir({'files':0,'photos':2,'system':1}[app]); return
        if n==9 and s.pendiente and s.estado_computadora!='encendida': return
        if app=='home': self.mostrar(); return
        permitido={'files':n>=2,'photos':n>=3,'audio':n>=4,'system':n>=1}.get(app,False)
        if not permitido:
            self.aviso('CABIN_OS','Todavía no han revisado esta aplicación.'); return
        d,l=self.ventana_emergente('CABIN_OS — '+app.upper(),'terminal','Sesión local',650,470)
        v=MonitorAjustable(); v.setObjectName('monitor'); l.addWidget(v)
        contenido={'files':'<h3>Explorador local</h3><p>DOCUMENTOS<br>FOTOGRAFÍAS<br>MANTENIMIENTO<br>GRABACIONES<br>UMBRAL [RESTRINGIDO]</p>', 'photos':'<h3>IMG_017.jpg</h3>'+imagen_html('archivo'), 'audio':'<h3>PRUEBA_04.wav</h3><p>Duración: 00:08</p><p>Registro de prueba número cuatro...</p>', 'system':'<h3>Información del sistema</h3><p>Versión 1.04<br>17/10/1998 · 23:47:12<br>V13_ADMIN<br>Red inactiva</p>'}[app]
        v.setHtml(contenido); b=QPushButton('Volver'); b.clicked.connect(d.accept); l.addWidget(b); d.exec()
    def elegir(self,i):
        if self.estado.pendiente:return
        if self.audio.busy():
            self.indicacion.setText('Espera a que termine el audio o pulsa Omitir sonido.'); return
        previas=set(self.estado.evidencias)
        try:
            self.estado.elegir(i)
        except ValueError:
            self.indicacion.setText('Opción inválida. Selecciona una de las opciones disponibles.')
            return
        nuevas=[k for k in self.estado.evidencias if k not in previas and (k in IMAGEN_EVIDENCIA or k in CLAVES_EVIDENCIA_III or k in CATALOGO)]
        self.guardar(); self.mostrar(evidencias_nuevas=nuevas)
        visuales = [k for k in nuevas if tiene_imagen_evidencia(k)]
        if visuales:
            d,l=self.ventana_emergente('Evidencia obtenida','search','Nueva pista incorporada al registro',760,600)
            vista=QTextBrowser(); l.addWidget(vista,1)
            vista.setHtml(''.join(self.html_evidencia(clave) for clave in visuales))
            b=QPushButton('Volver a la historia'); b.clicked.connect(d.accept); l.addWidget(b); d.exec()
            d.deleteLater()
    def avanzar(self):
        if not self.estado.pendiente:return
        if self.audio.busy():
            self.indicacion.setText('Espera a que termine el audio o pulsa Omitir sonido.'); return
        self.estado.avanzar(); self.guardar(); self.mostrar()
