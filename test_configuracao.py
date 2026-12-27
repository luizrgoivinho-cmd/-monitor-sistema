import unittest
from unittest.mock import patch, mock_open
import json

from configuracao import (
    validar_limite,
    carregar_configuracoes
)

class TestarConfiguracao(unittest.TestCase):

    def test_limites_nulo(self):
        dados = '{"limites": null, "intervalo": 1}'

        with patch("builtins.open", mock_open(read_data=dados)):
            with self.assertRaisesRegex(
                ValueError,
                "A seção 'limites' deve ser um objeto JSON."
            ):
                carregar_configuracoes()

    def test_validar_limite_valido(self):
        self.assertIsNone(validar_limite(80, "CPU"))
        self.assertIsNone(validar_limite(0, "CPU"))
        self.assertIsNone(validar_limite(100, "CPU"))

    def test_validar_limite_nao_numerico(self):
        with self.assertRaises(ValueError):
            validar_limite("80", "CPU")

        with self.assertRaises(ValueError):
            validar_limite(True, "CPU")

    def test_validar_limite_fora_da_faixa(self):
        with self.assertRaises(ValueError):
            validar_limite(-1, "CPU")

        with self.assertRaises(ValueError):
            validar_limite(101, "CPU")

    def test_carregar_configuracoes_validas(self):
        dados = """
        {
            "limites": {
                "cpu": 80,
                "memoria": 80,
                "disco": 80
            },
            "intervalo": 1
        }
        """

        with patch("builtins.open", mock_open(read_data=dados)):
            configuracoes = carregar_configuracoes()

        self.assertEqual(configuracoes["limites"]["cpu"], 80)
        self.assertEqual(configuracoes["limites"]["memoria"], 80)
        self.assertEqual(configuracoes["limites"]["disco"], 80)
        self.assertEqual(configuracoes["intervalo"], 1)

    def test_intervalo_nao_numerico(self):
        dados = """
        {
            "limites": {
                "cpu": 80,
                "memoria": 80,
                "disco": 80
            },
            "intervalo": "dois"
        }
        """

        with patch("builtins.open", mock_open(read_data=dados)):
            with self.assertRaises(ValueError):
                carregar_configuracoes()

    def test_intervalo_menor_ou_igual_zero(self):
        for intervalo in [0, -1]:
            dados = f"""
            {{
                "limites": {{
                    "cpu": 80,
                    "memoria": 80,
                    "disco": 80
                }},
                "intervalo": {intervalo}
            }}
            """

            with patch("builtins.open", mock_open(read_data=dados)):
                with self.assertRaises(ValueError):
                    carregar_configuracoes()

    def test_intervalo_nao_finito(self):
        for intervalo in ["NaN", "Infinity", "-Infinity"]:
            dados = f"""
            {{
                "limites": {{
                    "cpu": 80,
                    "memoria": 80,
                    "disco": 80
                }},
                "intervalo": {intervalo}
            }}
            """

            with patch("builtins.open", mock_open(read_data=dados)):
                with self.assertRaisesRegex(
                    ValueError,
                    "O intervalo deve ser um número finito."
                ):
                    carregar_configuracoes()

    def test_intervalo_inteiro_muito_grande(self):
        intervalo = "1" + ("0" * 1000)

        dados = f"""
        {{
            "limites": {{
                "cpu": 80,
                "memoria": 80,
                "disco": 80
            }},
            "intervalo": {intervalo}
        }}
        """

        with patch("builtins.open", mock_open(read_data=dados)):
            with self.assertRaisesRegex(
                ValueError,
                "O intervalo deve ser um número finito."
            ):
                carregar_configuracoes()

    def test_carregar_limites_invalidos(self):
        for recurso, valor in [
            ("cpu", 150),
            ("memoria", -10),
            ("disco", "alto"),
            ("cpu", True),
            ("cpu", float("nan")),
            ("memoria", float("inf")),
            ("disco", 10**1000)
        ]:

            dados = {
                "limites": {
                    "cpu": 80,
                    "memoria": 80,
                    "disco": 80
                },
                "intervalo": 1
            }

            dados["limites"][recurso] = valor

            with patch(
                "builtins.open",
                mock_open(read_data=json.dumps(dados))
            ):
                with self.assertRaises(ValueError):
                    carregar_configuracoes()

    def test_campos_ausentes(self):
        configuracoes = {
            "limites": {
                "cpu": 80,
                "memoria": 80,
                "disco": 80
            },
            "intervalo": 1
        }

        casos = [
            ("limites", None),
            ("cpu", "limites"),
            ("memoria", "limites"),
            ("disco", "limites"),
            ("intervalo", None)
        ]

        for campo, grupo in casos:
            dados = {
                "limites": configuracoes["limites"].copy(),
                "intervalo": configuracoes["intervalo"]
            }

            if grupo:
                del dados[grupo][campo]
            else:
                del dados[campo]

            with patch(
                "builtins.open",
                mock_open(read_data=json.dumps(dados))
            ):
                with self.assertRaisesRegex(
                    ValueError,
                    f"Configuração obrigatória ausente: {campo}."
                ):
                    carregar_configuracoes()

    def test_arquivo_configuracao_inexistente(self):
        with patch(
            "builtins.open",
            side_effect=FileNotFoundError
        ):
            with self.assertRaisesRegex(
                FileNotFoundError,
                "Arquivo config.json não encontrado."
            ):
                carregar_configuracoes()

    def test_estrutura_principal_invalida(self):
        dados = "[]"

        with patch("builtins.open", mock_open(read_data=dados)):
            with self.assertRaisesRegex(
                ValueError,
                "A configuração deve ser um objeto JSON."
            ):
                carregar_configuracoes()

    def test_json_invalido(self):
        dados = """
        {
            "limites": {
                "cpu": 80,
                "memoria": 80,
                "disco": 80
            },
            "intervalo": 1,
        }
        """

        with patch("builtins.open", mock_open(read_data=dados)):
            with self.assertRaisesRegex(
                ValueError,
                "O arquivo config.json contém um JSON inválido."
            ):
                carregar_configuracoes()