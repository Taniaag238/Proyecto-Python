import unittest
from dataclasses import asdict
from core.game_engine import GameState
from story.campaign import decision_actual, transicion_actual
from story.future_rules import corte_activo


def llegar(n, elecciones=None):
    s = GameState()
    while s.indice < n-1:
        s.elegir((elecciones or {}).get(s.indice+1, 0))
        s.avanzar()
    return s


class TestAjustesLogica(unittest.TestCase):
    def test_entrada_invalida_no_modifica_estado(self):
        s = GameState()
        for valor in (-1, 99, 'a', None, True, 1.0):
            antes = asdict(s)
            with self.assertRaises(ValueError):
                s.elegir(valor)
            self.assertEqual(asdict(s), antes)
        s.elegir(0)
        self.assertTrue(s.pendiente)

    def test_radio_no_presupuesta(self):
        s = llegar(67)
        s.inventario.pop('radio_onda_corta', None)
        s.elegir(0)
        self.assertIn('medios de comunicación', transicion_actual(s))
        s.avanzar()
        self.assertIn('No disponen', decision_actual(s)[2])

    def test_retroceso_bosque(self):
        s = llegar(79, {78: 1})
        self.assertIn('último cruce confirmado', decision_actual(s)[2])

    def test_prioridades_enfermeria(self):
        for i, frase in enumerate(('De camino al archivo', 'acceso directo a control', 'Tal como acordaron')):
            s = llegar(155, {154: i})
            self.assertIn(frase, decision_actual(s)[2])

    def test_peligro_fisico_independiente_del_corte(self):
        for corte in (False, True):
            s = llegar(289, {284: 0 if corte else 2})
            self.assertEqual(corte_activo(s.flags), corte)
            self.assertIn('alimentación auxiliar', decision_actual(s)[2])
            self.assertIn('Acercarse', decision_actual(s)[3][2][0])
            self.assertIn('golpea', s.elegir(2))
            s.avanzar()
            while s.indice < 299:
                s.elegir(0); s.avanzar()
            self.assertIn('lesiones', decision_actual(s)[2])
            s.elegir(0)
            self.assertFalse(s.vivos['Miguel'])
