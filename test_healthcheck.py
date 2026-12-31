import json
import unittest

from unittest.mock import patch, Mock

import psutil
import runpy
import healthcheck


class TestHealthCheck(unittest.TestCase):

    @patch("healthcheck.ARQUIVO_SAUDE")
    @patch("healthcheck.psutil.Process")
    @patch("healthcheck.os.getpid", return_value=1234)
    def test_registrar_processo(
        self, mock_pid, mock_process, mock_arquivo
    ):
        processo = mock_process.return_value
        processo.pid = 1234
        processo.create_time.return_value = 100.5

        healthcheck.registrar_processo()

        mock_process.assert_called_once_with(1234)
        mock_arquivo.write_text.assert_called_once_with(
            json.dumps({"pid": 1234, "criacao": 100.5}),
            encoding="utf-8"
        )

    @patch("healthcheck.ARQUIVO_SAUDE")
    @patch("healthcheck.psutil.Process")
    def test_verificar_saude_true(self, mock_process, mock_arquivo):
        mock_arquivo.read_text.return_value = json.dumps({
            "pid": 1234,
            "criacao": 100.5
        })

        processo = mock_process.return_value
        processo.is_running.return_value = True
        processo.status.return_value = "running"
        processo.create_time.return_value = 100.5

        self.assertTrue(healthcheck.verificar_saude())

    @patch("healthcheck.ARQUIVO_SAUDE")
    @patch("healthcheck.psutil.Process")
    def test_processo_nao_esta_rodando(
        self, mock_process, mock_arquivo
    ):
        mock_arquivo.read_text.return_value = json.dumps({
            "pid": 1234,
            "criacao": 100.5
        })

        mock_process.return_value.is_running.return_value = False

        self.assertFalse(healthcheck.verificar_saude())

    @patch("healthcheck.ARQUIVO_SAUDE")
    @patch("healthcheck.psutil.Process")
    def test_processo_zumbi(self, mock_process, mock_arquivo):
        mock_arquivo.read_text.return_value = json.dumps({
            "pid": 1234,
            "criacao": 100.5
        })

        processo = mock_process.return_value
        processo.is_running.return_value = True
        processo.status.return_value = psutil.STATUS_ZOMBIE

        self.assertFalse(healthcheck.verificar_saude())

    @patch("healthcheck.ARQUIVO_SAUDE")
    @patch("healthcheck.psutil.Process")
    def test_criacao_diferente(self, mock_process, mock_arquivo):
        mock_arquivo.read_text.return_value = json.dumps({
            "pid": 1234,
            "criacao": 100.5
        })

        processo = mock_process.return_value
        processo.is_running.return_value = True
        processo.status.return_value = "running"
        processo.create_time.return_value = 200.5

        self.assertFalse(healthcheck.verificar_saude())

    @patch("healthcheck.ARQUIVO_SAUDE")
    def test_arquivo_inexistente(self, mock_arquivo):
        mock_arquivo.read_text.side_effect = FileNotFoundError

        self.assertFalse(healthcheck.verificar_saude())

    @patch("healthcheck.ARQUIVO_SAUDE")
    def test_json_invalido(self, mock_arquivo):
        mock_arquivo.read_text.return_value = "{invalido"

        self.assertFalse(healthcheck.verificar_saude())

    @patch("healthcheck.ARQUIVO_SAUDE")
    def test_dados_incompletos(self, mock_arquivo):
        mock_arquivo.read_text.return_value = json.dumps({
            "criacao": 100.5
        })

        self.assertFalse(healthcheck.verificar_saude())

    @patch("healthcheck.ARQUIVO_SAUDE")
    def test_dados_tipo_invalido(self, mock_arquivo):
        mock_arquivo.read_text.return_value = None

        self.assertFalse(healthcheck.verificar_saude())

    @patch("healthcheck.ARQUIVO_SAUDE")
    @patch("healthcheck.psutil.Process")
    def test_processo_inexistente(self, mock_process, mock_arquivo):
        mock_arquivo.read_text.return_value = json.dumps({
            "pid": 1234,
            "criacao": 100.5
        })

        mock_process.side_effect = psutil.NoSuchProcess(1234)

        self.assertFalse(healthcheck.verificar_saude())

    @patch("healthcheck.ARQUIVO_SAUDE")
    @patch("healthcheck.psutil.Process")
    def test_acesso_negado(self, mock_process, mock_arquivo):
        mock_arquivo.read_text.return_value = json.dumps({
            "pid": 1234,
            "criacao": 100.5
        })

        mock_process.side_effect = psutil.AccessDenied(1234)

        self.assertFalse(healthcheck.verificar_saude())

    @patch("pathlib.Path.read_text")
    @patch("psutil.Process")
    def test_execucao_direta_saude_ok(
        self, mock_process, mock_read_text
    ):
        mock_read_text.return_value = json.dumps({
            "pid": 1234,
            "criacao": 100.5
        })

        processo = mock_process.return_value
        processo.is_running.return_value = True
        processo.status.return_value = "running"
        processo.create_time.return_value = 100.5

        with patch("os.getpid", return_value=1234):
            with self.assertRaises(SystemExit) as contexto:
                runpy.run_module("healthcheck", run_name="__main__")

        self.assertEqual(contexto.exception.code, 0)

    @patch("healthcheck.verificar_saude", return_value=False)
    def test_execucao_direta_saude_falha(self, mock_saude):
        with self.assertRaises(SystemExit) as contexto:
            runpy.run_module("healthcheck", run_name="__main__")

        self.assertEqual(contexto.exception.code, 1)

if __name__ == "__main__":
    unittest.main()