import unittest
from core.game_engine import GameState
from core.presentacion import resultado_visible
from core.resources import resources
from story.campaign import decision_actual
from story.evidence_catalog import EVIDENCIAS, archivo_disponible


def tiene_imagen(k):
    f = EVIDENCIAS.get(k)
    return bool(f and f['tipo'] == 'imagen' and archivo_disponible(f))


def llegar(n, elecciones=None):
    s = GameState()
    elecciones = elecciones or {}
    while s.indice < n-1:
        s.elegir(elecciones.get(s.indice+1, 0))
        s.avanzar()
    return s


class TestPresentacionFinal(unittest.TestCase):
    def test_cruce_sin_imagen(self):
        s = llegar(70)
        s.elegir(1)
        self.assertIn('cruce_sendero', s.evidencias)
        self.assertIn('roca y el tronco', resultado_visible(s, tiene_imagen))
        self.assertNotIn('Conserva una imagen', resultado_visible(s, tiene_imagen))

        s = llegar(3)
        s.elegir(2)
        visible = resultado_visible(s, tiene_imagen)
        self.assertIn('Responsable E. Vargas', visible)
        self.assertNotIn('Miguel guarda una nota.', visible)
        self.assertIn('Miguel guarda una nota.', s.resultado)

    def test_imagen_real_conserva_resultado(self):
        s = llegar(73)
        s.elegir(1)
        self.assertTrue(tiene_imagen('huellas_coincidentes'))
        self.assertEqual(resultado_visible(s, tiene_imagen), s.resultado)

    def test_rutas_del_bosque(self):
        for i, referencia in enumerate(('acceso de servicio', 'franja elevada', 'referencias del terreno')):
            s = llegar(70, {67:i})
            self.assertIn(referencia, decision_actual(s)[2])
        self.assertEqual(resources(llegar(71))[0], 'forest_day')
        self.assertEqual(resources(llegar(87))[0], 'basement_interior')

    def test_resultados_visibles_en_campana(self):
        for i in range(3):
            s = GameState()
            while s.indice < 300:
                s.elegir(min(i, len(decision_actual(s)[3])-1))
                self.assertIsInstance(resultado_visible(s, tiene_imagen), str)
                s.avanzar()

    def test_antena_detenida(self):
        for numero in range(291, 295):
            with self.subTest(decision=numero):
                s = GameState(indice=numero - 1, flags=['principal_detenido'])
                self.assertEqual(resources(s)[:2], ('station_tower_off', False))
                s.flags.append('reactivacion_final')
                self.assertEqual(resources(s)[:2], ('station_exterior', False))
        self.assertEqual(resources(llegar(292, {284: 2}))[0], 'station_exterior')
        self.assertEqual(resources(llegar(292, {286: 2}))[0], 'station_exterior')
        self.assertEqual(resources(llegar(295))[:2], ('forest_day', True))

    def test_fondos_por_ubicacion(self):
        esperados = {
            **dict.fromkeys(range(80, 86), 'forest_slope'),
            86: 'maintenance_shelter',
            **dict.fromkeys(range(87, 90), 'basement_interior'),
            90: 'maintenance_shelter',
            126: 'station_exterior_day',
            **dict.fromkeys(range(127, 130), 'station_corridor'),
            **dict.fromkeys(range(130, 136), 'station_exterior_day'),
            136: 'forest_day',
            **dict.fromkeys(range(137, 151), 'station_exterior_day'),
            151: 'station_corridor',
            290: 'station_corridor',
        }
        for numero, fondo in esperados.items():
            with self.subTest(decision=numero):
                self.assertEqual(resources(llegar(numero))[0], fondo)

    def test_audio_sin_foto_se_conserva_sin_anuncio(self):
        s = llegar(84)
        s.elegir(0)
        clave = 'conversacion_medianoche'
        self.assertIn(clave, s.evidencias)
        self.assertNotIn('Conserva un fragmento', resultado_visible(s, tiene_imagen))
        self.assertIn('ev051_conversacion_medianoche', resources(s, evidencias_nuevas=(clave,))[3])

if __name__ == '__main__':
    unittest.main()
