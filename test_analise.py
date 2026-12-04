import unittest
from analise import (
    calcular_media_cpu,
    calcular_maximo_cpu,
    calcular_media_memoria,
    calcular_maximo_memoria,
    calcular_media_disco,
    calcular_maximo_disco
)

class TestarAnalise(unittest.TestCase):

    def test_calcular_media_cpu(self):
        registros = [
            {"CPU": "30.0"},
            {"CPU": "60.0"},
            {"CPU": "90.0"}
        ]

        resultado = calcular_media_cpu(registros)

        self.assertEqual(resultado, 60.0)

    def test_calcular_media_cpu_historico_vazio(self):
        resultado = calcular_media_cpu([])

        self.assertEqual(resultado, 0)

    def test_calcular_maximo_cpu(self):
        registros = [
            {"CPU": "30.0"},
            {"CPU": "60.0"},
            {"CPU": "90.0"}
        ]

        resultado = calcular_maximo_cpu(registros)

        self.assertEqual(resultado, 90.0)

    def test_calcular_maximo_cpu_historico_vazio(self):
        resultado = calcular_maximo_cpu([])

        self.assertEqual(resultado, 0)

    def test_calcular_media_memoria(self):
        registros = [
            {"Memória": "40.0"},
            {"Memória": "60.0"},
            {"Memória": "80.0"}
        ]

        resultado = calcular_media_memoria(registros)

        self.assertEqual(resultado, 60.0)

    def test_calcular_maximo_memoria(self):
        registros = [
            {"Memória": "40.0"},
            {"Memória": "60.0"},
            {"Memória": "95.0"}
        ]

        resultado = calcular_maximo_memoria(registros)

        self.assertEqual(resultado, 95.0)

    def test_calcular_maximo_memoria_historico_vazio(self):
        resultado = calcular_maximo_memoria([])

        self.assertEqual(resultado, 0)

    def test_calcular_media_disco(self):
        registros = [
            {"Disco": "20.0"},
            {"Disco": "40.0"},
            {"Disco": "60.0"}
        ]

        resultado = calcular_media_disco(registros)

        self.assertEqual(resultado, 40.0)

    def test_calcular_maximo_disco(self):
        registros = [
            {"Disco": "20.0"},
            {"Disco": "40.0"},
            {"Disco": "95.0"}
        ]

        resultado = calcular_maximo_disco(registros)

        self.assertEqual(resultado, 95.0)

    def test_calcular_maximo_disco_historico_vazio(self):
        resultado = calcular_maximo_disco([])

        self.assertEqual(resultado, 0)

    def test_calcular_media_memoria_historico_vazio(self):
        resultado = calcular_media_memoria([])

        self.assertEqual(resultado, 0)

    def test_calcular_media_disco_historico_vazio(self):
        resultado = calcular_media_disco([])

        self.assertEqual(resultado, 0)

if __name__ == "__main__":
    unittest.main()