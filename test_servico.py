import runpy
import unittest
from unittest.mock import patch

import servico


class TestarServico(unittest.TestCase):

    @patch("servico.monitorar")
    @patch("servico.carregar_configuracoes")
    @patch("servico.configurar_logging")
    def test_main_configuracao_valida(
        self,
        mock_logging,
        mock_configuracoes,
        mock_monitorar
    ):
        mock_configuracoes.return_value = {
            "limites": {
                "cpu": 80,
                "memoria": 80,
                "disco": 80
            },
            "intervalo": 1
        }

        servico.main()

        mock_logging.assert_called_once()
        mock_configuracoes.assert_called_once()

        mock_monitorar.assert_called_once_with(
            80,
            80,
            80,
            {
                "cpu": False,
                "memoria": False,
                "disco": False
            },
            {
                "cpu": False,
                "memoria": False,
                "disco": False
            },
            1
        )

    @patch("builtins.print")
    @patch("servico.carregar_configuracoes")
    @patch("servico.configurar_logging")
    def test_main_arquivo_configuracao_ausente(
        self,
        mock_logging,
        mock_configuracoes,
        mock_print
    ):
        mock_configuracoes.side_effect = FileNotFoundError(
            "Arquivo não encontrado"
        )

        servico.main()

        mock_print.assert_called_once_with(
            "Erro na configuração: Arquivo não encontrado"
        )

    @patch("builtins.print")
    @patch("servico.carregar_configuracoes")
    @patch("servico.configurar_logging")
    def test_main_configuracao_invalida(
        self,
        mock_logging,
        mock_configuracoes,
        mock_print
    ):
        mock_configuracoes.side_effect = ValueError(
            "Configuração inválida"
        )

        servico.main()

        mock_print.assert_called_once_with(
            "Erro na configuração: Configuração inválida"
        )

    @patch("monitor.monitorar")
    @patch("configuracao.carregar_configuracoes")
    @patch("logs.configurar_logging")
    def test_execucao_direta(
        self,
        mock_logging,
        mock_configuracoes,
        mock_monitorar
    ):
        mock_configuracoes.return_value = {
            "limites": {
                "cpu": 80,
                "memoria": 80,
                "disco": 80
            },
            "intervalo": 1
        }

        runpy.run_path(
            "servico.py",
            run_name="__main__"
        )

        mock_logging.assert_called_once()
        mock_monitorar.assert_called_once()


if __name__ == "__main__":
    unittest.main()
