import unittest
from unittest.mock import patch
from graficos import gerar_grafico_cpu


class TestarGraficos(unittest.TestCase):

    @patch("builtins.print")
    def test_grafico_historico_vazio(self, mock_print):
        gerar_grafico_cpu([])

        mock_print.assert_called_once_with(
            "Não existem registros para gerar o gráfico."
        )

    @patch("graficos.plt.show")
    @patch("graficos.plt.tight_layout")
    @patch("graficos.plt.xticks")
    @patch("graficos.plt.grid")
    @patch("graficos.plt.ylabel")
    @patch("graficos.plt.xlabel")
    @patch("graficos.plt.title")
    @patch("graficos.plt.plot")
    @patch("graficos.plt.figure")
    def test_gerar_grafico_cpu(
        self,
        mock_figure,
        mock_plot,
        mock_title,
        mock_xlabel,
        mock_ylabel,
        mock_grid,
        mock_xticks,
        mock_tight_layout,
        mock_show
    ):
        registros = [
            {"Data": "05/12/2026", "Horário": "10:00:00", "CPU": "30.0"},
            {"Data": "05/12/2026", "Horário": "10:01:00", "CPU": "60.0"}
        ]

        gerar_grafico_cpu(registros)

        mock_figure.assert_called_once_with(figsize=(12, 6))
        mock_plot.assert_called_once_with(
            ["05/12/2026 10:00:00", "05/12/2026 10:01:00"],
            [30.0, 60.0],
            marker="o"
        )
        mock_title.assert_called_once()
        mock_xlabel.assert_called_once_with("Data e horário")
        mock_ylabel.assert_called_once()
        mock_grid.assert_called_once_with(True)
        mock_xticks.assert_called_once_with(rotation=45)
        mock_tight_layout.assert_called_once()
        mock_show.assert_called_once()