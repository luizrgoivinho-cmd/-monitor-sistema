import time
from healthcheck import registrar_processo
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

def processar_recurso(
    nome,
    valor,
    limite,
    verificar_alerta_recurso,
    estados_alerta,
    estados_proximidade,
    mensagem_normalizacao,
    mensagem_proximidade_normalizacao
):
    alerta = verificar_alerta_recurso(valor, limite)

    proximidade = (
        None if alerta is not None
        else verificar_proximidade(valor, limite)
    )

    alertas = []
    novos_alertas = []

    if alerta is not None:
        estados_proximidade[nome] = False

    else:
        novos, estados_proximidade[nome] = controlar_alerta(
            estados_proximidade[nome],
            proximidade,
            mensagem_proximidade_normalizacao
        )

        alertas.extend(novos)
        novos_alertas.extend(novos)

    novos, estados_alerta[nome] = controlar_alerta(
        estados_alerta[nome],
        alerta,
        mensagem_normalizacao
    )

    if alerta is not None:
        alertas.append(alerta)

    novos_alertas.extend(novos)

    return alertas, novos_alertas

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

    alertas_cpu, novos_cpu = processar_recurso(
        nome="cpu",
        valor=cpu,
        limite=limite_cpu,
        verificar_alerta_recurso=verificar_cpu,
        estados_alerta=estados_alerta,
        estados_proximidade=estados_proximidade,
        mensagem_normalizacao=normalizar_cpu(cpu),
        mensagem_proximidade_normalizacao="CPU voltou à faixa normal."
    )

    alertas_memoria, novos_memoria = processar_recurso(
        nome="memoria",
        valor=memoria.percent,
        limite=limite_memoria,
        verificar_alerta_recurso=verificar_memoria,
        estados_alerta=estados_alerta,
        estados_proximidade=estados_proximidade,
        mensagem_normalizacao=f"Memória RAM normalizada: {memoria.percent}%",
        mensagem_proximidade_normalizacao="Memória RAM voltou à faixa normal."
    )

    alertas_disco, novos_disco = processar_recurso(
        nome="disco",
        valor=disco,
        limite=limite_disco,
        verificar_alerta_recurso=verificar_disco,
        estados_alerta=estados_alerta,
        estados_proximidade=estados_proximidade,
        mensagem_normalizacao=f"Disco normalizado: {disco}%",
        mensagem_proximidade_normalizacao="Disco voltou à faixa normal."
    )

    alertas.extend(alertas_cpu)
    alertas.extend(alertas_memoria)
    alertas.extend(alertas_disco)

    novos_alertas.extend(novos_cpu)
    novos_alertas.extend(novos_memoria)
    novos_alertas.extend(novos_disco)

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

    registrar_processo()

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