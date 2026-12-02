import unittest
import csv
import os
import tempfile
from historico import registrar_historico

class TestarHistorico(unittest.TestCase):
    def test_criar_historico_com_cabecalho(self):
        with tempfile.TemporaryDirectory() as diretorio:
            diretorio_original = os.getcwd()
            os.chdir(diretorio)

            try:
                registrar_historico(30.0, 65.0, 30.0)

                with open("historico.csv", newline="") as arquivo:
                    registros = list(csv.reader(arquivo))

            finally:
                os.chdir(diretorio_original)

        self.assertEqual(
            registros[0],
            ["Data", "Horário", "CPU", "Memória", "Disco"]
        )

        self.assertEqual(
            registros[1][2:],
            ["30.0", "65.0", "30.0"]
        )

    def test_adicionar_registros_sem_repetir_cabecalho(self):
        with tempfile.TemporaryDirectory() as diretorio:
            diretorio_original = os.getcwd()
            os.chdir(diretorio)

            try:
                registrar_historico(30.0, 65.0, 30.0)
                registrar_historico(45.0, 70.0, 35.0)

                with open("historico.csv", newline="") as arquivo:
                    registros = list(csv.reader(arquivo))

            finally:
                os.chdir(diretorio_original)

        self.assertEqual(len(registros), 3)
        self.assertEqual(
            registros[2][2:],
            ["45.0", "70.0", "35.0"]
        )
