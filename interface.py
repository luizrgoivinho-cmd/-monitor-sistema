import os


def limpar_tela():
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

def exibir_menu():
    print("\n========== MENU ==========")
    print("1 - Monitorar sistema")
    print("2 - Consultar histórico")
    print("3 - Sair")