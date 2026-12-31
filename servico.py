from configuracao import carregar_configuracoes
from logs import configurar_logging
from monitor import monitorar
from healthcheck import registrar_processo


def main():
    configurar_logging()

    try:
        configuracoes = carregar_configuracoes()

    except (FileNotFoundError, ValueError) as erro:
        print(f"Erro na configuração: {erro}")
        return

    limite_cpu = configuracoes["limites"]["cpu"]
    limite_memoria = configuracoes["limites"]["memoria"]
    limite_disco = configuracoes["limites"]["disco"]
    intervalo = configuracoes["intervalo"]

    estados_alerta = {
        "cpu": False,
        "memoria": False,
        "disco": False
    }

    estados_proximidade = {
        "cpu": False,
        "memoria": False,
        "disco": False
    }

    registrar_processo()

    monitorar(
        limite_cpu,
        limite_memoria,
        limite_disco,
        estados_alerta,
        estados_proximidade,
        intervalo
    )


if __name__ == "__main__":
    main()
