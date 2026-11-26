import unittest,tempfile,random
from pathlib import Path
from core.game_engine import GameState
from core.save_manager import guardar,cargar
from story.chapter_01 import DECISIONES
class TestCapitulo(unittest.TestCase):
    def test_rutas(self):
        for seed in range(100):
            rng=random.Random(seed); s=GameState()
            for d in DECISIONES:
                s.elegir(rng.randrange(len(d[3]))); s.avanzar()
            self.assertEqual(s.indice,30); self.assertEqual(len(s.historial),30); self.assertTrue(all(s.vivos.values())); self.assertIn('alerta_emergencia_v13',s.evidencias)
            self.assertTrue(all(0<=v<=100 for v in [s.exposicion,s.estabilidad,*s.confianza.values()]))
    def test_guardado(self):
        s=GameState(); s.elegir(1)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'save.json'; guardar(s,p); t=cargar(p); self.assertEqual(s,t)
            with self.assertRaises(ValueError): t.elegir(0)
            t.avanzar(); self.assertEqual(t.indice,1)
    def test_condicion_radio(self):
        s=GameState(indice=25,evidencias=['canal_prueba_13']); s.elegir(0); self.assertIn('protocolo_emergencia_v13',s.evidencias)
if __name__=='__main__': unittest.main()
