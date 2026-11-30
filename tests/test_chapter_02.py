import unittest

from core.game_engine import GameState
from core.resources import resources
from story.campaign import DECISIONES
from story.chapter_02 import adaptar_escena


def escena_actual(estado):
    return adaptar_escena(estado.indice, DECISIONES[estado.indice][2], estado.flags)


class TestContinuidadCapituloDos(unittest.TestCase):
    def test_receptor_reanuda_la_senal_despues_de_apagarse(self):
        estado = GameState(indice=50)
        estado.elegir(2)
        self.assertNotIn('radio_static', resources(estado)[2])
        estado.avanzar()

        self.assertIn('interruptor quedó en APAGADO', escena_actual(estado))
        self.assertEqual(resources(estado)[3], ['terminal_start', 'operator_elena'])

    def test_silenciar_altavoz_cambia_el_medio_del_mensaje(self):
        estado = GameState(indice=52)
        estado.elegir(2)
        estado.avanzar()

        self.assertIn('CABIN_OS: MIGUEL', escena_actual(estado))
        self.assertNotIn('radio_static', resources(estado)[2])
        self.assertNotIn('terminal_miguel', resources(estado)[3])
        estado.elegir(1)
        estado.avanzar()
        self.assertIn('auriculares', estado.elegir(0))
        self.assertIn('hidden_voice', resources(estado)[3])

    def test_la_senal_pasa_al_televisor_si_se_corta_la_bateria(self):
        for opcion, fondo, frase in (
            (0, 'cabin_living_room', 'monitor activo'),
            (1, 'cabin_tv', 'monitor sigue apagado'),
        ):
            with self.subTest(opcion=opcion):
                estado = GameState(indice=55)
                estado.elegir(opcion)
                for _ in range(3):
                    estado.avanzar()
                    estado.elegir(0)
                estado.avanzar()
                self.assertIn(frase, escena_actual(estado))
                self.assertEqual(resources(estado)[0], fondo)

    def test_el_sendero_descubierto_se_recuerda_al_elegir_escapar(self):
        estado = GameState(indice=31, flags=['ruta_alternativa_conocida'])
        self.assertIn('recuerda el sendero', estado.elegir(0))
        estado = GameState(indice=59, flags=estado.flags)
        self.assertIn('sendero de servicio', estado.elegir(1))
