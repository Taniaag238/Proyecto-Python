from dataclasses import dataclass, field
from story.campaign import DECISIONES, INICIO_III, INICIO_IV, decision_actual
from story.estado_bosque import aplicar_consecuencias
from story.future_rules import MUERTES, aplicar_continuidad

@dataclass
class GameState:
    confianza: dict = field(default_factory=lambda: dict.fromkeys(['Alonso','Lorenzo','Fernanda','Tania'],50))
    vivos: dict = field(default_factory=lambda: dict.fromkeys(['Miguel','Alonso','Lorenzo','Fernanda','Tania'],True))
    exposicion: int = 0
    estabilidad: int = 100
    flags: list = field(default_factory=list)
    evidencias: list = field(default_factory=list)
    inventario: dict = field(default_factory=dict)
    historial: list = field(default_factory=list)
    estado_computadora: str = 'encendida'
    habitacion_miguel: str = ''
    generador_encendido: bool = False
    resultado: str = ''
    pendiente: bool = False
    indice: int = 0
    notas_evidencias: dict = field(default_factory=dict)
    lesiones: dict = field(default_factory=dict)
    cansancio: int = 0
    orientacion: str = 'sin_confirmar'
    portador_cinta: str = ''

    def add(self, campo, valor):
        lista = getattr(self,campo)
        if valor not in lista: lista.append(valor)

    def elegir(self, opcion):
        if self.pendiente or self.indice >= len(DECISIONES): raise ValueError('No hay decisión disponible')
        _, _, escena, opciones = decision_actual(self)
        if type(opcion) is not int or not 0 <= opcion < len(opciones): raise ValueError('Opción inválida')
        _, resultado, efectos = opciones[opcion]
        n = self.indice + 1
        f, e, inv = self.flags, self.evidencias, self.inventario
        ruta_ya_conocida = 'ruta_alternativa_conocida' in f
        pistas_previas = len(e)
        for k,v in efectos.items():
            if k in self.confianza: self.confianza[k] += v
            elif k in ('flags','evidencias'):
                for item in v: self.add(k,item)
            elif k == 'inventario':
                for item, cantidad in v.items():
                    total = inv.get(item, 0) + cantidad
                    if total > 0:
                        inv[item] = total
                    else:
                        inv.pop(item, None)
            elif k in ('exposicion','estabilidad'): setattr(self,k,getattr(self,k)+v)
            elif k == 'vivos':
                persona = MUERTES.get(n)
                if persona and v.get(persona) is False:
                    self.vivos[persona] = False
            else: setattr(self,k,v)
        extra = []
        def flag(x): self.add('flags',x)
        def evidencia(x): self.add('evidencias',x)
        if n==9 and opcion<2 and 'tania_vio_fotografia' in f:
            flag('tania_evita_preguntas'); extra.append('Tania: ¿Sigues pensando en las fotografías?')
        if n==13 and opcion==0 and 'identificacion_vargas' in e:
            flag('conexion_vargas_cabana'); extra.append('Miguel reconoce el apellido Vargas.')
        if n==19:
            if 'ubicacion_estacion_v13' in e: extra.append('Miguel recuerda el camino a V-13.')
            if 'ruta_alternativa_conocida' in f: extra.append('Fernanda recuerda la ruta de servicio.')
            if 'mapa_sector_v13' in inv: extra.append('Miguel muestra el mapa.')
        if n==21:
            t=self.confianza['Tania']
            if t>=65: flag('secreto_familiar_insinuado'); extra.append('Tania: Tiene que ver con mi familia.')
            elif t>=40: extra.append('Tania: Gracias, pero no tienes que resolverlo tú.')
            else: extra.append('Tania se aleja.')
        if n==22:
            if opcion==0 and 'ventana_deteriorada_conocida' in f: flag('ventana_asegurada')
            if opcion==0 and 'kit_herramientas' in inv: flag('seguro_reforzado')
            if opcion==1 and 'kit_herramientas' in inv: flag('conexion_ajustada')
            if opcion==2 and 'linterna' in inv: flag('linterna_preparada')
        if n==23:
            if opcion==0: extra.append('Utiliza '+('la linterna preparada.' if 'linterna_preparada' in f else 'su linterna.' if 'linterna' in inv else 'su teléfono.'))
            if opcion==2 and 'eco_respondido' in f: self.exposicion+=3; extra.append('Voz desconocida: ¿Puedes escucharme?')
        if n==24 and opcion==0:
            if 'kit_herramientas' in inv: extra.append('Las herramientas aceleran la reparación.')
            if 'tablero_electrico_conocido' in f: extra.append('Miguel identifica el circuito.')
            flag('camino_generador_miguel')
        if n==24 and opcion==1: flag('camino_generador_fernanda')
        if n==25:
            if opcion==0 and self.confianza['Tania']>=65: flag('advertencia_tania'); extra.append('Tania: Comprueba quién te llama antes de acercarte.')
            if opcion==2 and 'eco_respondido' in f: self.exposicion+=3; extra.append('Voz desconocida: Gracias, Miguel.')
        if n==26 and opcion==0:
            if 'canal_prueba_13' in e: evidencia('protocolo_emergencia_v13'); extra.append('Radio: Si escucha una voz familiar, no responda. El emisor no es confiable.')
            if 'diagnostico_radio' in f: extra.append('Alonso mejora la recepción.')
            if self.exposicion>=20: extra.append('La radio pronuncia el nombre de Miguel.')
        if n==27:
            if opcion==0 and 'marcas_piso_superior' in f: extra.append('Las huellas son recientes.')
            if opcion<2 and 'linterna' in inv: extra.append('La linterna permite distinguir mejor los detalles.')
            if 'accesos_asegurados' in f: extra.append('Los accesos revisados siguen cerrados.')
            if opcion==2 and self.confianza['Fernanda']<40: extra.append('Fernanda se acerca a las escaleras antes de aceptar quedarse.')
            if not self.generador_encendido: self.estabilidad-=3; extra.append('El grupo nota que sigue sin suministro eléctrico.')
        if n==29 and opcion==0:
            if 'eco_respondido' in f: extra.append('Voz desconocida: Gracias, Miguel.')
            if self.exposicion>=30: extra.append('La figura reproduce sus movimientos.')
            if 'figura_en_bosque' in e: extra.append('Miguel reconoce la silueta de la fotografía.')
        if n==30:
            evidencia('alerta_emergencia_v13')
            if opcion==2 and self.confianza['Tania']+3>=65: self.confianza['Tania']+=3; extra.append('Tania: Tiene que ver con alguien de mi familia.')
        if n == 32 and opcion == 0 and ruta_ya_conocida:
            resultado = (
                'Miguel recuerda el sendero de servicio que marcaron en el mapa. '
                'Podría rodear el derrumbe, pero tendrán que comprobar si la lluvia lo dejó transitable.'
            )
        if n == 60 and opcion == 1 and 'ruta_alternativa_conocida' in f:
            resultado = (
                'Miguel señala el sendero de servicio en el mapa. '
                'Fernanda propone comprobar ese tramo al amanecer antes de decidir si los cinco pueden cruzarlo.'
            )
        if self.indice >= INICIO_IV:
            aplicar_continuidad(self, opcion, efectos)
        elif self.indice >= INICIO_III:
            aplicar_consecuencias(self, opcion, efectos)
        self.confianza={k:max(0,min(100,v)) for k,v in self.confianza.items()}
        self.exposicion=max(0,min(100,self.exposicion)); self.estabilidad=max(0,min(100,self.estabilidad))
        self.historial.append({'id':f'DEC-{n:03}','opcion':opcion})
        self.resultado='\n\n'.join([resultado]+extra); self.pendiente=True
        if self.indice >= INICIO_III:
            for pista in e[pistas_previas:]:
                con_escena = self.indice >= INICIO_IV or pista == 'conversacion_medianoche'
                self.notas_evidencias[pista] = f'{escena}\n\n{resultado}' if con_escena else resultado
        return self.resultado

    def avanzar(self):
        if not self.pendiente: raise ValueError('Primero elige una opción')
        self.indice+=1; self.pendiente=False; self.resultado=''
