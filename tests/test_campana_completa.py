from copy import deepcopy
from itertools import product
import json
from pathlib import Path
from random import Random
import re
import tempfile
import unittest
import wave
from unittest.mock import patch

from core.game_engine import GameState
from core.resources import DIRECTORIO_FONDOS, FONDOS_NUEVOS, FONDOS_PROVISIONALES, eventos_nuevos, resources
from core.save_manager import cargar, guardar
from probar_capitulo import preparar_estado
from story.campaign import CAPITULOS, DECISIONES, TRANSICIONES, cierre_capitulo, decision_actual, transicion_actual
from story.evidence_catalog import EVIDENCIAS, RAIZ
from story.future_rules import MUERTES
from story.narrativa_revisada import TEXTOS


class TestCampanaCompleta(unittest.TestCase):
    def test_catalogo_y_fondos(self):
        self.assertEqual(len(DECISIONES), len(TRANSICIONES))
        self.assertEqual(len(DECISIONES), 300)
        registrados = {}
        alcanzables = set()
        for capitulo, modulo in enumerate(CAPITULOS[2:], 3):
            self.assertTrue(all(len(datos) == 30 for datos in (
                modulo.DECISIONES, modulo.FONDOS, modulo.LUGARES, modulo.PREGUNTAS, modulo.TRANSICIONES,
            )))
            for numero, clave in modulo.EVIDENCIAS.items():
                self.assertNotIn(numero, registrados)
                registrados[numero] = clave
            estado = preparar_estado(capitulo, {16: 2} if capitulo == 3 else None)
            for _ in modulo.DECISIONES:
                fondo, _, ambientes, eventos = resources(estado)
                self.assertTrue((DIRECTORIO_FONDOS / f'{fondo}.png').is_file())
                self.assertTrue(all(any((RAIZ / 'assets' / 'audio' / carpeta / f'{a}.wav').is_file()
                                        for carpeta in ('effects', 'recordings')) for a in eventos))
                self.assertTrue(all((RAIZ / 'assets' / 'audio' / 'ambience' / f'{a}.wav').is_file()
                                    for a in ambientes))
                for opcion, (etiqueta, _, efectos) in enumerate(decision_actual(estado)[3]):
                    for clave in efectos.get('evidencias', ()):
                        ficha = EVIDENCIAS[clave]
                        self.assertNotIn(clave, alcanzables)
                        alcanzables.add(clave)
                        self.assertEqual(ficha['decision'], estado.indice + 1)
                        self.assertEqual(ficha['capitulo'], capitulo)
                        self.assertEqual(ficha['obtencion'], etiqueta)
                        self.assertEqual(ficha['condicion'], f'{chr(65 + opcion)}: {etiqueta}')
                        self.assertEqual((RAIZ / ficha['archivo']).suffix, '.wav' if ficha['tipo'] == 'audio' else '.png')
                        variante = deepcopy(estado)
                        variante.elegir(opcion)
                        self.assertIn(clave, variante.evidencias)
                        self.assertIn(clave, variante.notas_evidencias)
                estado.elegir(0)
                estado.avanzar()
            self.assertTrue(cierre_capitulo(capitulo, estado))
        self.assertEqual(set(registrados), set(range(40, 203)))
        self.assertEqual(alcanzables, set(EVIDENCIAS))
        self.assertEqual({f'EV-{n:03}': clave for n, clave in registrados.items()},
                         {ficha['id']: clave for clave, ficha in EVIDENCIAS.items()})
        self.assertTrue(all(type(ficha['multimedia_prioritario']) is bool for ficha in EVIDENCIAS.values()))
        self.assertEqual(sum(f['multimedia_prioritario'] and f['tipo'] == 'imagen' for f in EVIDENCIAS.values()), 21)
        self.assertEqual(sum(f['multimedia_prioritario'] and f['tipo'] == 'audio' for f in EVIDENCIAS.values()), 14)

    def test_inventario_definitivo(self):
        documento = (RAIZ / 'RECURSOS_DEFINITIVOS.md').read_text(encoding='utf-8')
        bloque_evidencias, bloque_fondos = documento.split('## Fondos reutilizables')
        secciones = re.split(r'^### (EV-\d{3}) ', bloque_evidencias, flags=re.M)
        bloques = dict(zip(secciones[1::2], secciones[2::2]))
        prioritarias = {f['id']: f for f in EVIDENCIAS.values() if f['multimedia_prioritario']}
        self.assertEqual(set(bloques), set(prioritarias))
        for identificador, ficha in prioritarias.items():
            for campo in (f"DEC-{ficha['decision']:03}", ficha['archivo'], ficha['condicion'],
                          ficha['reproduccion'], ficha['contenido']):
                self.assertIn(campo, bloques[identificador])
            ruta = RAIZ / ficha['archivo']
            self.assertIn(ruta.name, {archivo.name for archivo in ruta.parent.iterdir()})
            self.assertTrue(ruta.is_file(), identificador)
            if ficha['tipo'] == 'audio':
                with wave.open(str(ruta)) as grabacion:
                    self.assertEqual(grabacion.getparams()[:3], (1, 2, 22050), identificador)
                    self.assertEqual(grabacion.getcomptype(), 'NONE', identificador)
        fondos = re.findall(r'assets/backgrounds/([^\s`]+)\.png', bloque_fondos)
        self.assertEqual(len(fondos), 8)
        self.assertEqual(set(fondos), set(FONDOS_NUEVOS.values()))
        for fondo in fondos:
            self.assertTrue((DIRECTORIO_FONDOS / f'{fondo}.png').is_file(), fondo)
        self.assertEqual(FONDOS_NUEVOS.keys(), FONDOS_PROVISIONALES.keys())

    def test_fases_de_las_catorce_grabaciones(self):
        audios = [f for f in EVIDENCIAS.values() if f['tipo'] == 'audio' and f['multimedia_prioritario']]
        self.assertEqual(sum(f['reproduccion'] == 'al entrar en la escena' for f in audios), 9)
        self.assertEqual(sum(f['reproduccion'] == 'al obtener la evidencia' for f in audios), 5)
        # Solo se simula la disponibilidad para probar las ramas con multimedia pendiente.
        with patch('core.resources.archivo_disponible', side_effect=lambda f: RAIZ / f['archivo']):
            for ficha in audios:
                with self.subTest(identificador=ficha['id']):
                    clave = ficha['clave']
                    nombre = Path(ficha['archivo']).stem
                    estado = GameState(indice=ficha['decision'] - 1)
                    entrada = ficha['reproduccion'] == 'al entrar en la escena'
                    if ficha['id'] == 'EV-042':
                        self.assertNotIn(nombre, eventos_nuevos(estado))
                        estado.inventario['radio_onda_corta'] = 1
                    self.assertEqual(nombre in eventos_nuevos(estado), entrada)
                    opcion = ord(ficha['condicion'][0]) - ord('A')
                    alternativa = deepcopy(estado)
                    alternativa.elegir((opcion + 1) % 3)
                    self.assertNotIn(nombre, eventos_nuevos(alternativa, (clave,)))
                    estado.elegir(opcion)
                    self.assertNotIn(nombre, eventos_nuevos(estado))
                    self.assertEqual(nombre in eventos_nuevos(estado, (clave,)), not entrada)

    def test_evidencia_051_conserva_la_frase_de_la_partida(self):
        estado = preparar_estado(3)
        while estado.indice < 83:
            estado.elegir(1 if estado.indice == 60 else 0)
            estado.avanzar()
        estado.elegir(0)
        registro = estado.notas_evidencias['conversacion_medianoche']
        self.assertIn('[Voz de Miguel]: Primero escuchemos', registro)

    def test_todas_las_opciones_principales_son_jugables(self):
        base = deepcopy(DECISIONES)
        visitadas = set()
        for semilla in range(40):
            azar = Random(semilla)
            estado = GameState()
            for numero, (_, _, _, opciones_base) in enumerate(base, 1):
                opciones = decision_actual(estado)[3]
                self.assertEqual(len(opciones), len(opciones_base))
                opcion = azar.randrange(len(opciones))
                visitadas.add((numero, opcion))
                self.assertTrue(estado.elegir(opcion))
                self.assertEqual(estado.historial[-1], {'id': f'DEC-{numero:03}', 'opcion': opcion})
                estado.avanzar()
            self.assertEqual(estado.indice, 300)
        self.assertEqual(visitadas, {(n, i) for n, decision in enumerate(base, 1)
                                     for i in range(len(decision[3]))})
        self.assertEqual(DECISIONES, base)

    def test_revision_y_continuidad_de_los_puentes(self):
        for presion in (False, True):
            estado = preparar_estado(3, {21: int(presion)})
            while estado.indice < 65:
                estado.elegir(0)
                estado.avanzar()
            estado.confianza['Tania'] = 65
            texto = decision_actual(estado)[2]
            self.assertEqual('Gracias por no obligarme' in texto, not presion)
            estado.confianza['Tania'] = 58
            texto = decision_actual(estado)[2]
            estado.elegir(1)
            self.assertEqual(decision_actual(estado)[2], texto)
        self.assertEqual(set(TEXTOS), set(range(91, 301)))
        self.assertEqual(TRANSICIONES[:90], [texto for capitulo in CAPITULOS[:3]
                                           for texto in capitulo.TRANSICIONES])
        estado = preparar_estado(4, {90: 1})
        self.assertIn(TEXTOS[91], decision_actual(estado)[2])
        self.assertIn('reorganizarse', decision_actual(estado)[2])
        while estado.indice < 104:
            estado.elegir(1 if estado.indice == 102 else 0)
            if estado.indice == 103:
                self.assertIn('dos voces', transicion_actual(estado))
            estado.avanzar()
        estado.elegir(2)
        estado.avanzar()
        self.assertIn('ya ha detenido el aparato', decision_actual(estado)[2])

    def test_revision_del_repetidor_y_de_los_supervivientes(self):
        for opcion in (0, 2):
            estado = preparar_estado(7, {135: 2})
            while estado.indice < 203:
                numero = estado.indice + 1
                if numero == 193:
                    escena = decision_actual(estado)[2]
                    self.assertIn(TEXTOS[193], escena)
                    self.assertIn('Fernanda queda', escena)
                estado.elegir({194: 2, 201: opcion}.get(numero, 0))
                estado.avanzar()
            escena = decision_actual(estado)[2]
            self.assertEqual('corte parcial' in escena, opcion == 0)
            while estado.indice < 220:
                estado.elegir(0)
                estado.avanzar()
            self.assertIn('La imagen muestra a Lorenzo', decision_actual(estado)[2])

    def test_supervivencia_y_cinco_desenlaces(self):
        exposicion_alta = {
            n: max(range(len(opciones)), key=lambda i: opciones[i][2].get('exposicion', 0))
            for n, (_, _, _, opciones) in enumerate(DECISIONES, 1) if 91 <= n <= 250
        }
        rutas = {
            'FRECUENCIA MUERTA': {},
            'SILENCIO INCIERTO': {285: 2},
            'V-13 SIGUE ACTIVA': {284: 2},
            'LA SEÑAL CONTINÚA': {247: 1, 273: 1, 274: 2},
            'EL ECO CRUZA EL UMBRAL': {
                **exposicion_alta, 258: 1, 259: 1, 265: 0, 270: 0,
                279: 2, 280: 2, 281: 1, 283: 2, 284: 2, 290: 0, 293: 1,
            },
        }
        for titulo, ruta in rutas.items():
            for muertes in product((False, True), repeat=5):
                with self.subTest(titulo=titulo, muertes=muertes):
                    esperados = dict(zip(MUERTES.values(), (not muerto for muerto in muertes)))
                    elecciones = dict(ruta)
                    for numero, muerto in zip(MUERTES, muertes):
                        elecciones[289 if numero == 300 else numero] = 2 if muerto else 0
                    estado = GameState()
                    for numero in range(1, len(DECISIONES) + 1):
                        vivos = dict(estado.vivos)
                        _, _, texto, opciones = decision_actual(estado)
                        if numero == 300:
                            self.assertTrue(vivos['Miguel'])
                            self.assertNotIn('Fallecidos:', texto)
                        if numero == 271 and all(muertes[:4]):
                            self.assertIn('Miguel llega solo', texto)
                        if numero in (136, 195, 231, 257):
                            persona = MUERTES[numero - 1]
                            self.assertEqual(f'[{persona}]:' in texto, vivos[persona])
                        if numero == 266:
                            for persona, vivo in vivos.items():
                                if persona != 'Miguel':
                                    self.assertEqual(f'[{persona}]:' in texto, vivo)
                        estado.elegir(elecciones.get(numero, 0))
                        cambios = {persona for persona in vivos if vivos[persona] != estado.vivos[persona]}
                        self.assertEqual(cambios, {MUERTES[numero]} if numero in MUERTES and
                                         not esperados[MUERTES[numero]] else set())
                        estado.avanzar()
                    self.assertEqual(estado.vivos, esperados)
                    resultado = cierre_capitulo(10, estado)
                    # Si Miguel muere queda cancelado el riesgo asociado a su salida.
                    esperado = 'V-13 SIGUE ACTIVA' if titulo == 'EL ECO CRUZA EL UMBRAL' and muertes[-1] else titulo
                    self.assertEqual(resultado.splitlines()[0], esperado)
                    if esperado == 'V-13 SIGUE ACTIVA':
                        self.assertIn('En lo alto de la torre, la luz roja continúa parpadeando. '
                                      'La estación sigue esperando una respuesta.', resultado)
                    self.assertTrue(resultado.splitlines()[1].endswith('.'))
                    self.assertIn('Supervivientes:', resultado)
                    for persona, vive in esperados.items():
                        if not vive:
                            self.assertNotIn(f'\n\n{persona}:', resultado)
                    self.assertEqual(len(estado.historial), 300)
                    self.assertEqual(len(estado.evidencias), len(set(estado.evidencias)))

    def test_secuela_de_la_camara_y_reanudacion(self):
        pasajes = {
            290: 'el zumbido que sintió allí sigue en sus oídos',
            291: 'antes de que ceda el temblor',
            293: 'sentir las puntas de los dedos',
            295: 'la respiración se le entrecorta',
            298: 'pierde el hilo a mitad de una frase',
            299: 'una pausa breve para recuperar el aliento',
        }
        inicial = preparar_estado(10)
        while inicial.indice < 288:
            inicial.elegir(0)
            inicial.avanzar()
        for salida in range(3):
            estado = deepcopy(inicial)
            estado.elegir(salida)
            estado.avanzar()
            for numero in range(290, 301):
                _, _, escena, opciones = decision_actual(estado)
                with patch('story.campaign.escena_extra', return_value=''):
                    self.assertEqual(opciones, decision_actual(estado)[3])
                if numero in pasajes:
                    self.assertEqual(pasajes[numero] in escena, salida == 2)
                self.assertTrue(estado.vivos['Miguel'])
                self.assertNotIn('Miguel no sobrevive', escena)
                estado.elegir(0)
                if numero == 295 and salida == 2:
                    with tempfile.TemporaryDirectory() as directorio:
                        ruta = Path(directorio) / 'partida.json'
                        guardar(estado, ruta)
                        estado = cargar(ruta)
                        self.assertTrue(estado.pendiente)
                        self.assertIn(pasajes[numero], decision_actual(estado)[2])
                estado.avanzar()
            self.assertEqual(estado.vivos['Miguel'], salida != 2)

    def test_reacciones_con_perdidas_acumuladas(self):
        reacciones = {
            136: ('Lorenzo', 'el camino de vuelta'),
            195: ('Fernanda', 'mirar hacia el final de la fila'),
            231: ('Alonso', 'discuta la primera explicación'),
            257: ('Tania', 'ya no puede compartirlas con ella'),
        }
        for perdidas in ({135, 194, 230, 256}, {135, 230}, {194}, set()):
            estado = preparar_estado(5)
            for numero in range(121, 298):
                texto = decision_actual(estado)[2]
                if numero in reacciones:
                    persona, recuerdo = reacciones[numero]
                    self.assertEqual(recuerdo in texto, numero - 1 in perdidas)
                    self.assertEqual(f'[{persona}]:' in texto, numero - 1 not in perdidas)
                    for anterior, (_, recuerdo_anterior) in reacciones.items():
                        if anterior < numero:
                            self.assertNotIn(recuerdo_anterior, texto)
                if numero == 266:
                    for momento, (persona, _) in reacciones.items():
                        self.assertEqual(f'[{persona}]:' in texto, momento - 1 not in perdidas)
                if numero == 297:
                    self.assertEqual('Entre un nombre y el siguiente' in texto, len(perdidas) > 1)
                    self.assertEqual('se detiene en el de quien falta' in texto, len(perdidas) == 1)
                estado.elegir(2 if numero in perdidas else 0)
                estado.avanzar()

    def test_continuidad_cinta_y_guardado_pendiente(self):
        estado = preparar_estado(8, {112: 2, 120: 2, 135: 2, 194: 2})
        self.assertEqual(estado.inventario['cinta_04'], 1)
        self.assertEqual(estado.portador_cinta, 'Alonso')
        while estado.indice < 229:
            estado.elegir(0)
            estado.avanzar()
        self.assertEqual(estado.portador_cinta, 'Miguel')
        estado.elegir(2)
        self.assertFalse(estado.vivos['Alonso'])
        with tempfile.TemporaryDirectory() as directorio:
            ruta = Path(directorio) / 'partida.json'
            guardar(estado, ruta)
            reanudado = cargar(ruta)
            self.assertEqual(reanudado, estado)
            with self.assertRaises(ValueError):
                reanudado.elegir(0)
            reanudado.avanzar()
            self.assertNotIn('Alonso', decision_actual(reanudado)[2].split('Presentes:')[1])
            while reanudado.indice < 300:
                reanudado.elegir(0)
                reanudado.avanzar()
            guardar(reanudado, ruta)
            self.assertEqual(cargar(ruta), reanudado)

    def test_reanudar_guardado_v1_terminado_en_iii(self):
        estado = preparar_estado(4, {90: 1})
        with tempfile.TemporaryDirectory() as directorio:
            ruta = Path(directorio) / 'partida.json'
            guardar(estado, ruta)
            datos = json.loads(ruta.read_text(encoding='utf-8'))
            del datos['estado']['portador_cinta']
            ruta.write_text(json.dumps(datos), encoding='utf-8')
            reanudado = cargar(ruta)
        self.assertEqual(reanudado.indice, 90)
        self.assertIn('reorganizarse', decision_actual(reanudado)[2])

    def test_rescate_condicional_y_cuidado(self):
        estado = preparar_estado(7)
        estado.indice = 192
        estado.lesiones['Fernanda'] = 'leve'
        estado.cansancio = 1
        estado.confianza['Fernanda'] = 50
        estado.elegir(0)
        estado.avanzar()
        self.assertNotIn('vivos', decision_actual(estado)[3][0][2])
        self.assertFalse(decision_actual(estado)[3][1][2]['vivos']['Fernanda'])
        estado.lesiones['Fernanda'] = 'atendida'
        estado.cansancio = 0
        estado.elegir(1)
        self.assertTrue(estado.vivos['Fernanda'])
        self.assertIn('fernanda_rescatada', estado.flags)

    def test_aislamiento_y_reactivacion_en_su_orden(self):
        for reactivar in (0, 2):
            estado = preparar_estado(10)
            elecciones = {274: 2, 286: reactivar, 292: 2, 295: 2}
            while estado.indice < 300:
                estado.elegir(elecciones.get(estado.indice + 1, 0))
                estado.avanzar()
            self.assertNotIn('senal_propagada', estado.flags)
            esperado = 'FRECUENCIA MUERTA' if reactivar == 0 else 'V-13 SIGUE ACTIVA'
            self.assertEqual(cierre_capitulo(10, estado).splitlines()[0], esperado)

    def test_sustitucion_depende_de_lo_ocurrido_en_la_camara(self):
        for proximidad, intensidad, verificar in product((False, True), repeat=3):
            with self.subTest(proximidad=proximidad, intensidad=intensidad, verificar=verificar):
                estado = preparar_estado(10, {259: 1})
                estado.indice = 278
                estado.exposicion = 70 if intensidad else 30
                elecciones = {279: 2 if proximidad else 0, 280: 2, 281: 0 if verificar else 1,
                              283: 2, 284: 2, 293: 1}
                while estado.indice < 300:
                    numero = estado.indice + 1
                    if numero == 285:
                        # La exposición acumulada más tarde no cambia lo sucedido en la cámara.
                        estado.exposicion = 100
                    estado.elegir(elecciones.get(numero, 0))
                    estado.avanzar()
                esperado = 'EL ECO CRUZA EL UMBRAL' if proximidad and intensidad and not verificar else 'V-13 SIGUE ACTIVA'
                self.assertEqual(cierre_capitulo(10, estado).splitlines()[0], esperado)
