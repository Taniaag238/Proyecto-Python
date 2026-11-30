import json
import random
import tempfile
import unittest
from pathlib import Path

from core.game_engine import GameState
from core.resources import resources
from core.save_manager import cargar, guardar
from story.campaign import DECISIONES, INICIO_III, INICIO_IV, TRANSICIONES, decision_actual
from story.chapter_03 import EVIDENCIAS, FONDOS, LUGARES, PREGUNTAS


class TestCapituloTres(unittest.TestCase):
    def test_reanudar_capitulo_dos_con_cada_prioridad(self):
        for opcion, personaje in enumerate(('Lorenzo', 'Fernanda', 'Tania')):
            with self.subTest(opcion=opcion), tempfile.TemporaryDirectory() as directorio:
                estado = GameState()
                for indice in range(INICIO_III):
                    estado.elegir(opcion if indice == INICIO_III - 1 else 0)
                    if indice < INICIO_III - 1:
                        estado.avanzar()
                ruta = Path(directorio) / 'partida.json'
                guardar(estado, ruta)
                partida_anterior = json.loads(ruta.read_text(encoding='utf-8'))
                for campo in ('notas_evidencias', 'lesiones', 'cansancio', 'orientacion'):
                    del partida_anterior['estado'][campo]
                ruta.write_text(json.dumps(partida_anterior), encoding='utf-8')
                estado = cargar(ruta)
                self.assertTrue(estado.pendiente)
                estado.avanzar()
                self.assertIn(personaje, decision_actual(estado)[2])
                confianza = estado.confianza[personaje]
                self.assertEqual(estado.elegir(0), '[Miguel]: Mantengamos el plan que acordamos.')
                self.assertEqual(estado.confianza[personaje], min(100, confianza + 5))
                guardar(estado, ruta)
                reanudado = cargar(ruta)
                with self.assertRaises(ValueError):
                    reanudado.elegir(0)
                reanudado.avanzar()
                self.assertEqual(reanudado.indice, 61)

    def test_objetos_y_pruebas_opcionales(self):
        sin_botiquin = GameState(indice=82, lesiones={'Miguel': 'leve'})
        self.assertEqual(decision_actual(sin_botiquin)[3][0][0], 'Limpiar las heridas')
        sin_botiquin.elegir(0)
        self.assertNotIn('botiquin', sin_botiquin.inventario)
        self.assertEqual(sin_botiquin.lesiones, {'Miguel': 'atendida_parcial'})
        con_botiquin = GameState(indice=82, inventario={'botiquin': 1}, lesiones={'Fernanda': 'leve'})
        self.assertEqual(con_botiquin.elegir(0), 'Atienden las lesiones.')
        self.assertNotIn('botiquin', con_botiquin.inventario)
        self.assertEqual(con_botiquin.lesiones, {'Fernanda': 'atendida'})

        estado = GameState(indice=80, inventario={'baterias': 1})
        estado.elegir(1)
        self.assertNotIn('baterias', estado.inventario)
        for _ in range(4):
            estado.avanzar()
            if estado.indice < 84:
                estado.elegir(2)
        estado.elegir(0)
        self.assertEqual(estado.inventario['baterias'], 1)
        self.assertIn('bateria_recuperada', estado.flags)

        sin_audio = GameState(indice=75)
        sin_audio.elegir(1)
        self.assertIn('origen_aviso_contrastado', sin_audio.flags)
        con_audio = GameState(indice=75, evidencias=['imitacion_fernanda'])
        con_audio.elegir(1)
        self.assertIn('audio_incompleto', con_audio.flags)

    def test_continuidad_con_evidencias_y_equipo_anteriores(self):
        estado = GameState(indice=61)
        self.assertEqual(decision_actual(estado)[3][1][0], 'Observar su posición')
        estado.evidencias.append('luz_intermitente')
        self.assertEqual(decision_actual(estado)[3][1][0], 'Comparar con la evidencia anterior')
        estado.indice = 62
        estado.flags.append('bateria_desconectada')
        self.assertIn('La terminal está desconectada', decision_actual(estado)[2])
        estado.indice = 66
        self.assertEqual(decision_actual(estado)[3][2][0], 'Comprobar el relieve')
        estado.inventario['mapa_sector_v13'] = 1
        self.assertEqual(decision_actual(estado)[3][2][0], 'Consultar el mapa')
        for tiene_radio in (False, True):
            with self.subTest(tiene_radio=tiene_radio):
                estado = GameState(indice=67, inventario={'radio_onda_corta': 1} if tiene_radio else {})
                estado.elegir(0)
                self.assertEqual('traslado_pendiente' in estado.evidencias, tiene_radio)
                self.assertEqual('radio_interference' in resources(estado)[3], tiene_radio)

    def test_consecuencias_y_recuerdos(self):
        estado = GameState(indice=65)
        estado.elegir(1)
        self.assertEqual(estado.cansancio, 1)
        estado.indice, estado.pendiente = 70, False
        estado.elegir(1)
        self.assertEqual(estado.orientacion, 'desorientado')
        estado.indice, estado.pendiente = 77, False
        estado.elegir(1)
        self.assertEqual(estado.orientacion, 'orientado')
        estado.flags.append('apoyo_comprobado')
        estado.indice, estado.pendiente = 81, False
        estado.elegir(0)
        self.assertEqual(estado.lesiones, {'Miguel': 'leve'})
        estado.avanzar()
        estado.elegir(2)
        self.assertEqual(estado.cansancio, 0)
        self.assertEqual(estado.lesiones, {'Miguel': 'leve'})

        for opcion in range(3):
            estado = GameState(indice=INICIO_III)
            frase = estado.elegir(opcion)
            estado.indice, estado.pendiente = 83, False
            self.assertIn(frase.replace('[Miguel]', '[Voz de Miguel]'), decision_actual(estado)[2])

    def test_migrar_estado_del_bosque_en_un_guardado_v1(self):
        estado = GameState()
        elecciones = {66: 1, 71: 1, 75: 2, 82: 0, 83: 2}
        for numero in range(1, 84):
            estado.elegir(elecciones.get(numero, 0))
            estado.avanzar()
        self.assertEqual(estado.lesiones, {'Miguel': 'leve'})
        self.assertEqual(estado.cansancio, 0)
        self.assertEqual(estado.orientacion, 'orientado')
        with tempfile.TemporaryDirectory() as directorio:
            ruta = Path(directorio) / 'partida.json'
            guardar(estado, ruta)
            legado = json.loads(ruta.read_text(encoding='utf-8'))
            for campo in ('lesiones', 'cansancio', 'orientacion'):
                del legado['estado'][campo]
            ruta.write_text(json.dumps(legado), encoding='utf-8')
            self.assertEqual(cargar(ruta), estado)

    def test_rutas_completas_y_recursos(self):
        self.assertEqual(INICIO_IV - INICIO_III, 30)
        self.assertEqual(len(TRANSICIONES[:INICIO_IV]), INICIO_IV)
        self.assertTrue(all(len(datos) == 30 for datos in (FONDOS, LUGARES, PREGUNTAS)))
        raiz = Path(__file__).resolve().parents[1] / 'assets'
        audios = {ruta.stem for ruta in (raiz / 'audio').rglob('*.wav')}
        descubiertas = set()
        for semilla in range(60):
            estado = GameState()
            azar = random.Random(semilla)
            for _ in DECISIONES[:INICIO_IV]:
                estado.elegir(azar.randrange(len(decision_actual(estado)[3])))
                if estado.indice >= INICIO_III:
                    fondo, _, ambientes, eventos = resources(estado)
                    self.assertTrue((raiz / 'backgrounds' / f'{fondo}.png').is_file())
                    self.assertTrue(set(ambientes + eventos) <= audios)
                estado.avanzar()
            self.assertEqual(estado.historial[-1]['id'], 'DEC-090')
            self.assertTrue(all(estado.vivos.values()))
            self.assertTrue(all(cantidad > 0 for cantidad in estado.inventario.values()))
            self.assertEqual(len(estado.evidencias), len(set(estado.evidencias)))
            self.assertEqual(sum(flag.startswith('objetivo_cinta_') for flag in estado.flags), 1)
            descubiertas.update(estado.notas_evidencias)
        self.assertEqual(set(EVIDENCIAS), set(range(40, 58)))
        self.assertEqual(len(set(EVIDENCIAS.values())), 18)
        self.assertEqual(descubiertas, set(EVIDENCIAS.values()))
        anteriores = {pista for _, _, _, opciones in DECISIONES[:INICIO_III]
                      for _, _, efectos in opciones for pista in efectos.get('evidencias', ())}
        self.assertTrue(descubiertas.isdisjoint(anteriores))
        with tempfile.TemporaryDirectory() as directorio:
            ruta = Path(directorio) / 'partida.json'
            guardar(estado, ruta)
            self.assertEqual(cargar(ruta), estado)
