from unittest.mock import patch, call
import unittest
import monitor
import runpy

def criar_recurso_simulado(percent):
    return type(
        "Recurso",
        (),
        {"percent": percent}
    )()

class TestarMonitor(unittest.TestCase):

    @staticmethod
    def criar_estados_proximidade():
        return {
            "cpu": False,
            "memoria": False,
            "disco": False
        }

    def test_executar_arquivo_diretamente(self):
        with (
            patch(
                "configuracao.carregar_configuracoes",
                return_value={
                    "limites": {
                        "cpu": 80,
                        "memoria": 80,
                        "disco": 80
                    },
                    "intervalo": 1
                }
            ) as mock_configuracoes,
            patch("builtins.input", return_value="1"),
            patch("coleta.coletar_cpu", side_effect=StopIteration) as mock_cpu
        ):
            with self.assertRaises(StopIteration):
                runpy.run_path("monitor.py", run_name="__main__")

        mock_configuracoes.assert_called_once()

        mock_cpu.assert_called_once()
    

    def test_configurar_limites(self):
        with (
            patch(
                "monitor.carregar_configuracoes",
                return_value={
                    "limites": {
                        "cpu": 80,
                        "memoria": 80,
                        "disco": 80
                    },
                    "intervalo": 1
                }
            ) as mock_configuracoes,
            patch("builtins.input", return_value="1"),
            patch(
                "monitor.coletar_cpu",
                side_effect=StopIteration
            )
        ):
            with self.assertRaises(StopIteration):
                monitor.main()

        mock_configuracoes.assert_called_once()

    def test_coletar_recursos(self):
        memoria_simulada = criar_recurso_simulado(50.0)
        disco_simulado = criar_recurso_simulado(60.0)

        with (
            patch(
                "monitor.carregar_configuracoes",
                return_value={
                    "limites": {
                        "cpu": 80,
                        "memoria": 80,
                        "disco": 80
                    },
                    "intervalo": 1
                }
            ),
            patch("monitor.coletar_cpu", return_value=30.0) as mock_cpu,
            patch("monitor.coletar_memoria", return_value=memoria_simulada) as mock_memoria,
            patch("monitor.coletar_disco", return_value=disco_simulado) as mock_disco,
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos"),
            patch("monitor.exibir_status"),
            patch("monitor.exibir_rodape"),
            patch("builtins.input", return_value="1"),
            patch("monitor.time.sleep", side_effect=StopIteration)
        ):
            with self.assertRaises(StopIteration):
                monitor.main()
        mock_cpu.assert_called_once()
        mock_memoria.assert_called_once()
        mock_disco.assert_called_once()

    def test_identificar_alerta_cpu(self):

        memoria_simulada = criar_recurso_simulado(50.0)
        disco_simulado = criar_recurso_simulado(60.0)

        with (
            patch(
                "monitor.carregar_configuracoes",
                return_value={
                    "limites": {
                        "cpu": 80,
                        "memoria": 80,
                        "disco": 80
                    },
                    "intervalo": 1
                }
            ),
                        patch("monitor.coletar_cpu", return_value=90.0),
            patch("monitor.coletar_memoria", return_value=memoria_simulada),
            patch("monitor.coletar_disco", return_value=disco_simulado),
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos"),
            patch("monitor.exibir_status"),
            patch("monitor.exibir_rodape"),
            patch("monitor.registrar_alertas") as mock_registrar,
            patch("builtins.input", return_value="1"),
            patch("monitor.time.sleep", side_effect=StopIteration)
        ):
            with self.assertRaises(StopIteration):
                monitor.main()

        mock_registrar.assert_called_once_with([
            "CPU elevada: 90.0%"
        ])

    def test_normalizar_cpu(self):

        memoria_simulada = criar_recurso_simulado(50.0)
        disco_simulado = criar_recurso_simulado(60.0)

        with (
            patch(
                "monitor.carregar_configuracoes",
                return_value={
                    "limites": {
                        "cpu": 80,
                        "memoria": 80,
                        "disco": 80
                    },
                    "intervalo": 1
                }
            ),
            patch("monitor.coletar_cpu", side_effect=[90.0, 30.0]),
            patch("monitor.coletar_memoria", return_value=memoria_simulada),
            patch("monitor.coletar_disco", return_value=disco_simulado),
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos"),
            patch("monitor.exibir_status"),
            patch("monitor.exibir_rodape"),
            patch("monitor.registrar_alertas") as mock_registrar,
            patch("builtins.input", return_value="1"),
            patch("monitor.time.sleep", side_effect=[None, StopIteration])
        ):
            with self.assertRaises(StopIteration):
                monitor.main()

        mock_registrar.assert_has_calls([
            call(["CPU elevada: 90.0%"]),
            call(["CPU normalizada: 30.0%"])
        ])

        self.assertEqual(mock_registrar.call_count, 2)

    def test_evitar_alertas_repetidos(self):

        memoria_simulada = criar_recurso_simulado(50.0)
        disco_simulado = criar_recurso_simulado(60.0)

        with (
            patch(
                "monitor.carregar_configuracoes",
                return_value={
                    "limites": {
                        "cpu": 80,
                        "memoria": 80,
                        "disco": 80
                    },
                    "intervalo": 1
                }
            ),
            patch("monitor.coletar_cpu", side_effect=[90.0, 95.0]),
            patch("monitor.coletar_memoria", return_value=memoria_simulada),
            patch("monitor.coletar_disco", return_value=disco_simulado),
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos"),
            patch("monitor.exibir_status"),
            patch("monitor.exibir_rodape"),
            patch("monitor.registrar_alertas") as mock_registrar,
            patch("builtins.input", return_value="1"),
            patch("monitor.time.sleep", side_effect=[None, StopIteration])
        ):
            with self.assertRaises(StopIteration):
                monitor.main()

        mock_registrar.assert_called_once_with([
            "CPU elevada: 90.0%"
        ])

    def test_evitar_alertas_repetidos_memoria_disco(self):
        memorias_simuladas = [
            criar_recurso_simulado(90.0),
            criar_recurso_simulado(95.0)
        ]

        discos_simulados = [
            criar_recurso_simulado(90.0),
            criar_recurso_simulado(95.0)
        ]

        with (
            patch(
                "monitor.carregar_configuracoes",
                return_value={
                    "limites": {
                        "cpu": 80,
                        "memoria": 80,
                        "disco": 80
                    },
                    "intervalo": 1
                }
            ),
            patch("monitor.coletar_cpu", return_value=30.0),
            patch("monitor.coletar_memoria", side_effect=memorias_simuladas),
            patch("monitor.coletar_disco", side_effect=discos_simulados),
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos"),
            patch("monitor.exibir_status"),
            patch("monitor.exibir_rodape"),
            patch("monitor.registrar_alertas") as mock_registrar,
            patch("builtins.input", return_value="1"),
            patch("monitor.time.sleep", side_effect=[None, StopIteration])
        ):
            with self.assertRaises(StopIteration):
                monitor.main()

        mock_registrar.assert_called_once_with([
            "Memória RAM elevada: 90.0%",
            "uso do disco elevado: 90.0%"
        ])


    def test_normalizar_memoria_disco(self):
        memorias_simuladas = [
            criar_recurso_simulado(90.0),
            criar_recurso_simulado(50.0)
        ]

        discos_simulados = [
            criar_recurso_simulado(90.0),
            criar_recurso_simulado(60.0)
        ]

        with (
patch(
    "monitor.carregar_configuracoes",
    return_value={
        "limites": {
            "cpu": 80,
            "memoria": 80,
            "disco": 80
        },
        "intervalo": 1
    }
),
            patch("monitor.coletar_cpu", return_value=30.0),
            patch("monitor.coletar_memoria", side_effect=memorias_simuladas),
            patch("monitor.coletar_disco", side_effect=discos_simulados),
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos"),
            patch("monitor.exibir_status"),
            patch("monitor.exibir_rodape"),
            patch("monitor.registrar_alertas") as mock_registrar,
            patch("builtins.input", return_value="1"),
            patch("monitor.time.sleep", side_effect=[None, StopIteration])
        ):
            with self.assertRaises(StopIteration):
                monitor.main()

        mock_registrar.assert_has_calls([
            call([
                "Memória RAM elevada: 90.0%",
                "uso do disco elevado: 90.0%"
            ]),
            call([
                "Memória RAM normalizada: 50.0%",
                "Disco normalizado: 60.0%"
            ])
        ])

        self.assertEqual(mock_registrar.call_count, 2)


    def test_executar_ciclo_coletar_recursos(self):
        memoria_simulada = criar_recurso_simulado(50.0)
        disco_simulado = criar_recurso_simulado(60.0)

        estados_alerta = {
            "cpu": False,
            "memoria": False,
            "disco": False
        }

        estados_proximidade = self.criar_estados_proximidade()

        with (
            patch("monitor.coletar_cpu", return_value=30.0) as mock_cpu,
            patch("monitor.coletar_memoria", return_value=memoria_simulada) as mock_memoria,
            patch("monitor.coletar_disco", return_value=disco_simulado) as mock_disco,
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos") as mock_recursos,
            patch("monitor.exibir_status"),
            patch("monitor.exibir_rodape")
        ):
            monitor.executar_ciclo(
                80,
                80,
                80,
                estados_alerta,
                estados_proximidade,
                1
            )

        mock_cpu.assert_called_once()
        mock_memoria.assert_called_once()
        mock_disco.assert_called_once()

        mock_recursos.assert_called_once_with(
            30.0,
            50.0,
            60.0
        )

    def test_executar_ciclo_alerta_cpu(self):
        memoria_simulada = criar_recurso_simulado(50.0)
        disco_simulado = criar_recurso_simulado(60.0)

        estados_alerta = {
            "cpu": False,
            "memoria": False,
            "disco": False
        }

        estados_proximidade = self.criar_estados_proximidade()

        with (
            patch("monitor.coletar_cpu", return_value=90.0) as mock_cpu,
            patch("monitor.coletar_memoria", return_value=memoria_simulada) as mock_memoria,
            patch("monitor.coletar_disco", return_value=disco_simulado) as mock_disco,
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos") as mock_recursos,
            patch("monitor.exibir_status"),
            patch("monitor.registrar_alertas") as mock_registrar,
            patch("monitor.exibir_rodape")
        ):
            monitor.executar_ciclo(
                80,
                80,
                80,
                estados_alerta,
                estados_proximidade,
                1
            )

        mock_cpu.assert_called_once()
        mock_memoria.assert_called_once()
        mock_disco.assert_called_once()

        mock_recursos.assert_called_once_with(
            90.0,
            50.0,
            60.0
        )

        self.assertTrue(estados_alerta["cpu"])

        mock_registrar.assert_called_once_with([
            "CPU elevada: 90.0%"
        ])

    def test_executar_ciclo_normalizar_cpu(self):
        memoria_simulada = criar_recurso_simulado(50.0)
        disco_simulado = criar_recurso_simulado(60.0)

        estados_alerta = {
            "cpu": False,
            "memoria": False,
            "disco": False
        }

        estados_proximidade = self.criar_estados_proximidade()

        with (
            patch("monitor.coletar_cpu", side_effect=[90.0, 30.0]) as mock_cpu,
            patch("monitor.coletar_memoria", return_value=memoria_simulada) as mock_memoria,
            patch("monitor.coletar_disco", return_value=disco_simulado) as mock_disco,
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos") as mock_recursos,
            patch("monitor.exibir_status"),
            patch("monitor.registrar_alertas") as mock_registrar,
            patch("monitor.exibir_rodape")
        ):
            monitor.executar_ciclo(
                80,
                80,
                80,
                estados_alerta,
                estados_proximidade,
                1
            )

            monitor.executar_ciclo(
                80,
                80,
                80,
                estados_alerta,
                estados_proximidade,
                1
            )

        mock_cpu.assert_has_calls([
            call(),
            call()
        ])

        self.assertEqual(mock_cpu.call_count, 2)

        self.assertEqual(mock_memoria.call_count, 2)
        self.assertEqual(mock_disco.call_count, 2)

        mock_recursos.assert_has_calls([
            call(90.0, 50.0, 60.0),
            call(30.0, 50.0, 60.0)
        ])

        self.assertEqual(mock_recursos.call_count, 2)
        self.assertFalse(estados_alerta["cpu"])


        mock_registrar.assert_has_calls([
            call(["CPU elevada: 90.0%"]),
            call(["CPU normalizada: 30.0%"])
        ])

        self.assertEqual(mock_registrar.call_count, 2)

    def test_executar_ciclo_alerta_memoria(self):
        memoria_simulada = criar_recurso_simulado(90.0)
        disco_simulado = criar_recurso_simulado(60.0)

        estados_alerta = {
            "cpu": False,
            "memoria": False,
            "disco": False
        }

        estados_proximidade = self.criar_estados_proximidade()

        with (
            patch("monitor.coletar_cpu", return_value=30.0) as mock_cpu,
            patch("monitor.coletar_memoria", return_value=memoria_simulada) as mock_memoria,
            patch("monitor.coletar_disco", return_value=disco_simulado) as mock_disco,
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos") as mock_recursos,
            patch("monitor.exibir_status"),
            patch("monitor.registrar_alertas") as mock_registrar,
            patch("monitor.exibir_rodape")
        ):
            monitor.executar_ciclo(
                80,
                80,
                80,
                estados_alerta,
                estados_proximidade,
                1
            )

        mock_cpu.assert_called_once()
        mock_memoria.assert_called_once()
        mock_disco.assert_called_once()

        mock_recursos.assert_called_once_with(
            30.0,
            90.0,
            60.0
        )

        self.assertTrue(estados_alerta["memoria"])


        mock_registrar.assert_called_once_with([
            "Memória RAM elevada: 90.0%"
        ])

    def test_executar_ciclo_normalizar_memoria(self):

        memoria_simulada_1 = criar_recurso_simulado(90.0)
        memoria_simulada_2 = criar_recurso_simulado(50.0)
        disco_simulado = criar_recurso_simulado(60.0)

        estados_alerta = {
            "cpu": False,
            "memoria": False,
            "disco": False
        }

        estados_proximidade = self.criar_estados_proximidade()

        with (
            patch("monitor.coletar_cpu", return_value=30.0) as mock_cpu,
            patch(
                "monitor.coletar_memoria",
                side_effect=[memoria_simulada_1, memoria_simulada_2]
            ) as mock_memoria,
            patch("monitor.coletar_disco", return_value=disco_simulado) as mock_disco,
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos") as mock_recursos,
            patch("monitor.exibir_status"),
            patch("monitor.registrar_alertas") as mock_registrar,
            patch("monitor.exibir_rodape")
        ):
            monitor.executar_ciclo(
                80,
                80,
                80,
                estados_alerta,
                estados_proximidade,
                1
            )

            monitor.executar_ciclo(
                80,
                80,
                80,
                estados_alerta,
                estados_proximidade,
                1
            )

        mock_cpu.assert_has_calls([
            call(),
            call()
        ])

        self.assertEqual(mock_cpu.call_count, 2)

        self.assertEqual(mock_memoria.call_count, 2)
        self.assertEqual(mock_disco.call_count, 2)

        mock_recursos.assert_has_calls([
            call(30.0, 90.0, 60.0),
            call(30.0, 50.0, 60.0)
        ])

        self.assertEqual(mock_recursos.call_count, 2)
        self.assertFalse(estados_alerta["memoria"])


        mock_registrar.assert_has_calls([
            call(["Memória RAM elevada: 90.0%"]),
            call(["Memória RAM normalizada: 50.0%"])
        ])

        self.assertEqual(mock_registrar.call_count, 2)

    def test_executar_ciclo_alerta_disco(self):
        memoria_simulada = criar_recurso_simulado(50.0)
        disco_simulado = criar_recurso_simulado(90.0)

        estados_alerta = {
            "cpu": False,
            "memoria": False,
            "disco": False
        }

        estados_proximidade = self.criar_estados_proximidade()

        with (
            patch("monitor.coletar_cpu", return_value=30.0) as mock_cpu,
            patch("monitor.coletar_memoria", return_value=memoria_simulada) as mock_memoria,
            patch("monitor.coletar_disco", return_value=disco_simulado) as mock_disco,
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos") as mock_recursos,
            patch("monitor.exibir_status"),
            patch("monitor.registrar_alertas") as mock_registrar,
            patch("monitor.exibir_rodape")
        ):
            monitor.executar_ciclo(
                80,
                80,
                80,
                estados_alerta,
                estados_proximidade,
                1
            )

        mock_cpu.assert_called_once()
        mock_memoria.assert_called_once()
        mock_disco.assert_called_once()

        mock_recursos.assert_called_once_with(
            30.0,
            50.0,
            90.0
        )

        self.assertTrue(estados_alerta["disco"])


        mock_registrar.assert_called_once_with([
            "uso do disco elevado: 90.0%"
        ])

    def test_executar_ciclo_normalizar_disco(self):

        memoria_simulada = criar_recurso_simulado(50.0)

        disco_simulado_1 = criar_recurso_simulado(90.0)
        disco_simulado_2 = criar_recurso_simulado(60.0)

        estados_alerta = {
            "cpu": False,
            "memoria": False,
            "disco": False
        }

        estados_proximidade = self.criar_estados_proximidade()

        with (
            patch("monitor.coletar_cpu", return_value=30.0) as mock_cpu,
            patch(
                "monitor.coletar_memoria",
                return_value=memoria_simulada
            ) as mock_memoria,
            patch(
                "monitor.coletar_disco",
                side_effect=[disco_simulado_1, disco_simulado_2]
            ) as mock_disco,
            patch("monitor.limpar_tela"),
            patch("monitor.exibir_cabecalho"),
            patch("monitor.exibir_recursos") as mock_recursos,
            patch("monitor.exibir_status"),
            patch("monitor.registrar_alertas") as mock_registrar,
            patch("monitor.exibir_rodape")
        ):
            monitor.executar_ciclo(
                80,
                80,
                80,
                estados_alerta,
                estados_proximidade,
                1
            )

            monitor.executar_ciclo(
                80,
                80,
                80,
                estados_alerta,
                estados_proximidade,
                1
            )

        mock_cpu.assert_has_calls([
            call(),
            call()
        ])

        self.assertEqual(mock_cpu.call_count, 2)

        self.assertEqual(mock_memoria.call_count, 2)
        self.assertEqual(mock_disco.call_count, 2)

        mock_recursos.assert_has_calls([
            call(30.0, 50.0, 90.0),
            call(30.0, 50.0, 60.0)
        ])

        self.assertEqual(mock_recursos.call_count, 2)
        self.assertFalse(estados_alerta["disco"])


        mock_registrar.assert_has_calls([
            call(["uso do disco elevado: 90.0%"]),
            call(["Disco normalizado: 60.0%"])
        ])

        self.assertEqual(mock_registrar.call_count, 2)

    def test_arquivo_configuracao_inexistente(self):
        with (
            patch(
                "monitor.carregar_configuracoes",
                side_effect=FileNotFoundError(
                    "Arquivo config.json não encontrado."
                )
            ),
            patch("builtins.input", return_value="1"),
            patch("builtins.print") as mock_print
        ):
            monitor.main()

        mock_print.assert_called_once_with(
            "Erro na configuração: Arquivo config.json não encontrado."
        )

    def test_json_configuracao_invalido(self):
        with (
            patch(
                "monitor.carregar_configuracoes",
                side_effect=ValueError(
                    "O arquivo config.json contém um JSON inválido."
                )
            ),
            patch("builtins.input", return_value="1"),
            patch("builtins.print") as mock_print
        ):
            monitor.main()

        mock_print.assert_called_once_with(
            "Erro na configuração: O arquivo config.json contém um JSON inválido."
        )

    @patch("monitor.time.sleep", side_effect=KeyboardInterrupt)
    @patch("monitor.executar_ciclo")
    def test_monitorar_encerrar_com_keyboard_interrupt(
        self, mock_ciclo, mock_sleep
    ):
        monitor.monitorar(
            80,
            80,
            80,
            {"cpu": False, "memoria": False, "disco": False},
            {"cpu": False, "memoria": False, "disco": False},
            1
        )

        mock_ciclo.assert_called_once()
        mock_sleep.assert_called_once_with(1)

    @patch("monitor.input")
    @patch("monitor.exibir_historico")
    @patch("monitor.limpar_tela")
    @patch("monitor.ler_historico")
    def test_consultar_historico(
        self, mock_ler, mock_limpar, mock_exibir, mock_input
    ):
        registros = [{"Data": "2026-12-03"}]
        mock_ler.return_value = registros

        monitor.consultar_historico()

        mock_ler.assert_called_once()
        mock_limpar.assert_called_once()
        mock_exibir.assert_called_once_with(registros)
        mock_input.assert_called_once_with(
            "\nPressione Enter para voltar ao menu..."
        )

    @patch("monitor.input", return_value="4")
    @patch("monitor.exibir_menu")
    @patch("monitor.exibir_cabecalho")
    @patch("monitor.limpar_tela")
    @patch("monitor.carregar_configuracoes")
    @patch("monitor.configurar_logging")
    def test_main_encerrar_programa(
        self, mock_logging, mock_config, mock_limpar,
        mock_cabecalho, mock_menu, mock_input
    ):
        mock_config.return_value = {
            "limites": {
                "cpu": 80,
                "memoria": 80,
                "disco": 80
            },
            "intervalo": 1
        }

        monitor.main()

        mock_input.assert_called_once_with("\nEscolha uma opção: ")

    @patch("monitor.input", side_effect=["9", "", "4"])
    @patch("monitor.exibir_menu")
    @patch("monitor.exibir_cabecalho")
    @patch("monitor.limpar_tela")
    @patch("monitor.carregar_configuracoes")
    @patch("monitor.configurar_logging")
    def test_main_opcao_invalida(
        self, mock_logging, mock_config, mock_limpar,
        mock_cabecalho, mock_menu, mock_input
    ):
        mock_config.return_value = {
            "limites": {
                "cpu": 80,
                "memoria": 80,
                "disco": 80
            },
            "intervalo": 1
        }

        monitor.main()

        self.assertEqual(mock_input.call_count, 3)

    @patch("monitor.input", side_effect=["2", "4"])
    @patch("monitor.consultar_historico")
    @patch("monitor.exibir_menu")
    @patch("monitor.exibir_cabecalho")
    @patch("monitor.limpar_tela")
    @patch("monitor.carregar_configuracoes")
    @patch("monitor.configurar_logging")
    def test_main_consultar_historico(
        self, mock_logging, mock_config, mock_limpar,
        mock_cabecalho, mock_menu, mock_consultar, mock_input
    ):
        mock_config.return_value = {
            "limites": {
                "cpu": 80,
                "memoria": 80,
                "disco": 80
            },
            "intervalo": 1
        }

        monitor.main()

        mock_consultar.assert_called_once()

    @patch("monitor.input")
    @patch("monitor.exibir_analise")
    @patch("monitor.limpar_tela")
    @patch("monitor.ler_historico")
    def test_consultar_analise(
        self, mock_ler, mock_limpar, mock_exibir, mock_input
    ):
        registros = [
    {
        "Data": "2026-12-03",
        "CPU": "30.0",
        "Memória": "50.0",
        "Disco": "60.0"
    }
]
        mock_ler.return_value = registros

        monitor.consultar_analise()

        mock_ler.assert_called_once()
        mock_limpar.assert_called_once()
        mock_exibir.assert_called_once()
        mock_input.assert_called_once_with(
            "\nPressione Enter para voltar ao menu..."
        )

    @patch("monitor.input", side_effect=["3", "4"])
    @patch("monitor.consultar_analise")
    @patch("monitor.exibir_menu")
    @patch("monitor.exibir_cabecalho")
    @patch("monitor.limpar_tela")
    @patch("monitor.carregar_configuracoes")
    @patch("monitor.configurar_logging")
    def test_main_consultar_analise(
        self, mock_logging, mock_config, mock_limpar,
        mock_cabecalho, mock_menu, mock_consultar, mock_input
    ):
        mock_config.return_value = {
            "limites": {
                "cpu": 80,
                "memoria": 80,
                "disco": 80
            },
            "intervalo": 1
        }

        monitor.main()

        mock_consultar.assert_called_once()

    @patch("monitor.input")
    @patch("monitor.gerar_grafico_cpu")
    @patch("monitor.limpar_tela")
    @patch("monitor.ler_historico")
    def test_consultar_grafico_cpu(
        self, mock_ler, mock_limpar, mock_grafico, mock_input
    ):
        registros = [
            {
                "Data": "2026-12-05",
                "Horário": "10:00:00",
                "CPU": "30.0"
            }
        ]

        mock_ler.return_value = registros

        monitor.consultar_grafico_cpu()

        mock_ler.assert_called_once()
        mock_limpar.assert_called_once()
        mock_grafico.assert_called_once_with(registros)
        mock_input.assert_called_once_with(
            "\nPressione Enter para voltar ao menu..."
        )

    @patch("monitor.input", side_effect=["5", "4"])
    @patch("monitor.consultar_grafico_cpu")
    @patch("monitor.exibir_menu")
    @patch("monitor.exibir_cabecalho")
    @patch("monitor.limpar_tela")
    @patch("monitor.carregar_configuracoes")
    @patch("monitor.configurar_logging")
    def test_main_consultar_grafico_cpu(
        self, mock_logging, mock_config, mock_limpar,
        mock_cabecalho, mock_menu, mock_grafico, mock_input
    ):
        mock_config.return_value = {
            "limites": {
                "cpu": 80,
                "memoria": 80,
                "disco": 80
            },
            "intervalo": 1
        }

        monitor.main()

        mock_grafico.assert_called_once()

if __name__ == "__main__":
    unittest.main()