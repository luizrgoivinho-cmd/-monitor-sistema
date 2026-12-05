import time

from graficos import gerar_grafico_cpu

from analise import (
    calcular_media_cpu,
    calcular_maximo_cpu,
    calcular_media_memoria,
    calcular_maximo_memoria,
    calcular_media_disco,
    calcular_maximo_disco
)

from historico import (
    registrar_historico,
    ler_historico
)

from logs import (
    configurar_logging
)

from configuracao import (
    carregar_configuracoes
)

from coleta import (
    coletar_cpu,
    coletar_memoria,
    coletar_disco
)

from funcoes import (
    normalizar_cpu,
    verificar_cpu,
    verificar_memoria,
    verificar_disco,
    registrar_alertas,
    controlar_alerta,
    verificar_proximidade
)

from interface import (
    limpar_tela,
    exibir_cabecalho,
    exibir_recursos,
    exibir_status,
    exibir_rodape,
    exibir_historico,
    exibir_analise,
    exibir_menu
)

def executar_ciclo(
    limite_cpu,
    limite_memoria,
    limite_disco,
    estados_alerta,
    estados_proximidade,
    intervalo
):

    cpu = coletar_cpu()
    memoria = coletar_memoria()
    disco = coletar_disco().percent

    registrar_historico(cpu, memoria.percent, disco)

    limpar_tela()
    exibir_cabecalho()
    exibir_recursos(cpu, memoria.percent, disco)

    alertas = []
    novos_alertas = []

    alerta_cpu = verificar_cpu(cpu, limite_cpu)
    proximidade_cpu = (
        None if alerta_cpu is not None
        else verificar_proximidade(cpu, limite_cpu)
    )

    if alerta_cpu is not None:
        estados_proximidade["cpu"] = False
    else:
        novos, estados_proximidade["cpu"] = controlar_alerta(
            estados_proximidade["cpu"],
            proximidade_cpu,
            "CPU voltou à faixa normal."
        )

        alertas.extend(novos)
        novos_alertas.extend(novos)

    novos, estados_alerta["cpu"] = controlar_alerta(
        estados_alerta["cpu"],
        alerta_cpu,
        normalizar_cpu(cpu)
    )

    if alerta_cpu is not None:
        alertas.append(alerta_cpu)

    novos_alertas.extend(novos)
    alerta_memoria = verificar_memoria(
        memoria.percent, limite_memoria
    )

    proximidade_memoria = (
        None if alerta_memoria is not None
        else verificar_proximidade(
            memoria.percent, limite_memoria
        )
    )

    if alerta_memoria is not None:
        estados_proximidade["memoria"] = False
    else:
        novos, estados_proximidade["memoria"] = controlar_alerta(
            estados_proximidade["memoria"],
            proximidade_memoria,
            "Memória RAM voltou à faixa normal."
        )

        alertas.extend(novos)
        novos_alertas.extend(novos)

    novos, estados_alerta["memoria"] = controlar_alerta(
        estados_alerta["memoria"],
        alerta_memoria,
        f"Memória RAM normalizada: {memoria.percent}%"
    )

    if alerta_memoria is not None:
        alertas.append(alerta_memoria)

    novos_alertas.extend(novos)

    alerta_disco = verificar_disco(disco, limite_disco)

    proximidade_disco = (
        None if alerta_disco is not None
        else verificar_proximidade(disco, limite_disco)
    )

    if alerta_disco is not None:
        estados_proximidade["disco"] = False
    else:
        novos, estados_proximidade["disco"] = controlar_alerta(
            estados_proximidade["disco"],
            proximidade_disco,
            "Disco voltou à faixa normal."
        )

        alertas.extend(novos)
        novos_alertas.extend(novos)

    novos, estados_alerta["disco"] = controlar_alerta(
        estados_alerta["disco"],
        alerta_disco,
        f"Disco normalizado: {disco}%"
    )

    if alerta_disco is not None:
        alertas.append(alerta_disco)

    novos_alertas.extend(novos)

    exibir_status(alertas)

    if novos_alertas:
        registrar_alertas(novos_alertas)

    exibir_rodape(intervalo)

def consultar_historico():
    registros = ler_historico()
    limpar_tela()
    exibir_historico(registros)
    input("\nPressione Enter para voltar ao menu...")

def consultar_analise():
    registros = ler_historico()

    media_cpu = calcular_media_cpu(registros)
    maximo_cpu = calcular_maximo_cpu(registros)

    media_memoria = calcular_media_memoria(registros)
    maximo_memoria = calcular_maximo_memoria(registros)

    media_disco = calcular_media_disco(registros)
    maximo_disco = calcular_maximo_disco(registros)

    limpar_tela()

    exibir_analise(
        registros,
        media_cpu,
        maximo_cpu,
        media_memoria,
        maximo_memoria,
        media_disco,
        maximo_disco
    )

    input("\nPressione Enter para voltar ao menu...")

def consultar_grafico_cpu():
    registros = ler_historico()
    limpar_tela()
    gerar_grafico_cpu(registros)
    input("\nPressione Enter para voltar ao menu...")

def monitorar(
    limite_cpu,
    limite_memoria,
    limite_disco,
    estados_alerta,
    estados_proximidade,
    intervalo
):
    while True:
        try:
            executar_ciclo(
                limite_cpu,
                limite_memoria,
                limite_disco,
                estados_alerta,
                estados_proximidade,
                intervalo
            )

            time.sleep(intervalo)

        except KeyboardInterrupt:
            print("\nMonitoramento encerrado.")
            break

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

    while True:
        limpar_tela()
        exibir_cabecalho()
        exibir_menu()

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            monitorar(
                limite_cpu,
                limite_memoria,
                limite_disco,
                estados_alerta,
                estados_proximidade,
                intervalo
            )

        elif opcao == "2":
            consultar_historico()

        elif opcao == "3":
            consultar_analise()

        elif opcao == "4":
            print("\nEncerrando o programa...")
            break

        elif opcao == "5":
            consultar_grafico_cpu()

        else:
            print("\nOpção inválida!")
            input("Pressione Enter para continuar...")

if __name__ == "__main__":
    main()