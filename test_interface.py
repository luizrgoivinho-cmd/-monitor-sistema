import unittest
from unittest.mock import patch

from interface import (
    limpar_tela,
    exibir_cabecalho,
    exibir_recursos,
    exibir_status,
    exibir_rodape,
    exibir_historico,
    exibir_menu,
    exibir_analise
)

class TestarInterface(unittest.TestCase):

    @patch("interface.os.getenv", return_value="xterm")
    @patch("interface.os.isatty", return_value=True)
    @patch("interface.os.system")
    def test_limpar_tela_terminal_interativo(
        self, mock_system, mock_isatty, mock_getenv
    ):
        limpar_tela()

        mock_system.assert_called_once_with("clear")


    @patch("interface.os.getenv", return_value=None)
    @patch("interface.os.isatty", return_value=False)
    @patch("interface.os.system")
    def test_nao_limpar_tela_servico(
        self, mock_system, mock_isatty, mock_getenv
    ):
        limpar_tela()

        mock_system.assert_not_called()

    def test_exibir_cabecalho(self):
        with patch("builtins.print") as mock_print:
            exibir_cabecalho()

            chamadas = [
                call.args[0] for call in mock_print.call_args_list
            ]

            self.assertEqual(chamadas, [
                "=" * 35,
                "       MONITOR DE SISTEMAS",
                "=" * 35
            ])


    def test_exibir_recursos(self):
        with patch("builtins.print") as mock_print:
            exibir_recursos(25.5, 70.0, 80.0)

            chamadas = [
                call.args[0] for call in mock_print.call_args_list
            ]

            self.assertEqual(chamadas, [
                "\nCPU:       25.5%",
                "Memória:   70.0%",
                "Disco:     80.0%"
            ])

    def test_exibir_status_alerta(self):
        with patch("builtins.print") as mock_print:
            exibir_status(["CPU elevada: 90%"])

            mock_print.assert_called_once_with(
                "\nStatus: Alerta! Uso elevado."
            )

    def test_exibir_status_normal(self):
        with patch("builtins.print") as mock_print:
            exibir_status([])

            mock_print.assert_called_once_with(
                "\nStatus: Sistema normal."
            )

    def test_exibir_rodape(self):
        with patch("builtins.print") as mock_print:
            exibir_rodape(1)

            chamadas = [
                call.args[0] for call in mock_print.call_args_list
            ]

            self.assertEqual(chamadas, [
                "=" * 35,
                "\nAtualizando a cada 1 segundos...",
                "=" * 35
            ])

    def test_exibir_historico_vazio(self):
        with patch("builtins.print") as mock_print:
            exibir_historico([])

            chamadas = [
                call.args[0] for call in mock_print.call_args_list
            ]

            self.assertEqual(chamadas, [
                "\n========== HISTÓRICO ==========",
                "Nenhum registro encontrado."
            ])

    def test_exibir_historico_com_registros(self):
        registros = [
            {
                "Data": "2026-12-03",
                "Horário": "05:30:00",
                "CPU": "30.0",
                "Memória": "65.0",
                "Disco": "30.0"
            }
        ]

        with patch("builtins.print") as mock_print:
            exibir_historico(registros)

            chamadas = [
                call.args[0] for call in mock_print.call_args_list
            ]

            self.assertEqual(chamadas, [
                "\n========== HISTÓRICO ==========",
                (
                    "Data: 2026-12-03 | Horário: 05:30:00 | "
                    "CPU: 30.0% | Memória: 65.0% | Disco: 30.0%"
                )
            ])

    def test_exibir_apenas_ultimos_dez_registros(self):
        registros = [
            {
                "Data": "2026-12-03",
                "Horário": f"05:{min(i, 59):02d}:00",
                "CPU": str(i),
                "Memória": "65.0",
                "Disco": "30.0"
            }
            for i in range(15)
        ]

        with patch("builtins.print") as mock_print:
            exibir_historico(registros)

            self.assertEqual(mock_print.call_count, 11)

    def test_exibir_menu(self):
        with patch("builtins.print") as mock_print:
            exibir_menu()

        chamadas = [
            chamada.args[0]
            for chamada in mock_print.call_args_list
        ]

        self.assertEqual(chamadas, [
            "\n========== MENU ==========",
            "1 - Monitorar sistema",
            "2 - Consultar histórico",
            "3 - Consultar análise",
            "4 - Sair",
            "5 - Gerar gráfico de CPU"
        ])

    def test_exibir_analise(self):
        registros = [
            {"CPU": "30.0"},
            {"CPU": "60.0"}
        ]

        with patch("builtins.print") as mock_print:
            exibir_analise(
                registros,
                45.0, 60.0,
                50.0, 70.0,
                30.0, 40.0
            )

        self.assertTrue(mock_print.called)

    def test_exibir_analise_historico_vazio(self):
        with patch("builtins.print") as mock_print:
            exibir_analise([], 0, 0, 0, 0, 0, 0)

        mock_print.assert_any_call(
            "Nenhum registro encontrado para análise."
        )

if __name__ == "__main__":
    unittest.main()