import os


def limpar_tela():
    if os.isatty(1) and os.getenv("TERM"):
        os.system("clear")

def exibir_cabecalho():
    print("=" * 35)
    print("       MONITOR DE SISTEMAS")
    print("=" * 35)


def exibir_recursos(cpu, memoria, disco):
    print(f"\nCPU:       {cpu}%")
    print(f"Memória:   {memoria}%")
    print(f"Disco:     {disco}%")


def exibir_status(alertas):
    if alertas:
        print("\nStatus: Alerta! Uso elevado.")

    else:
        print("\nStatus: Sistema normal.")


def exibir_rodape(intervalo):
    print("=" * 35)
    print(f"\nAtualizando a cada {intervalo} segundos...")
    print("=" * 35)

def exibir_historico(registros):
    print("\n========== HISTÓRICO ==========")

    if not registros:
        print("Nenhum registro encontrado.")
        return

    for registro in registros[-10:]:
        print(
            f"Data: {registro['Data']} | "
            f"Horário: {registro['Horário']} | "
            f"CPU: {registro['CPU']}% | "
            f"Memória: {registro['Memória']}% | "
            f"Disco: {registro['Disco']}%"
        )

def exibir_analise(registros, media_cpu, maximo_cpu,
                   media_memoria, maximo_memoria,
                   media_disco, maximo_disco):

    print("\n========== ANÁLISE DO HISTÓRICO ==========")

    if not registros:
        print("Nenhum registro encontrado para análise.")
        return

    print(f"\nRegistros analisados: {len(registros)}")

    print("\nCPU:")
    print(f"Média: {media_cpu:.2f}%")
    print(f"Máximo: {maximo_cpu:.2f}%")

    print("\nMemória RAM:")
    print(f"Média: {media_memoria:.2f}%")
    print(f"Máximo: {maximo_memoria:.2f}%")

    print("\nDisco:")
    print(f"Média: {media_disco:.2f}%")
    print(f"Máximo: {maximo_disco:.2f}%")

def exibir_menu():
    print("\n========== MENU ==========")
    print("1 - Monitorar sistema")
    print("2 - Consultar histórico")
    print("3 - Consultar análise")
    print("4 - Sair")
    print("5 - Gerar gráfico de CPU")
