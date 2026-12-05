import matplotlib.pyplot as plt


def gerar_grafico_cpu(registros):
    if not registros:
        print("Não existem registros para gerar o gráfico.")
        return

    horarios = [
        f"{registro['Data']} {registro['Horário']}"
        for registro in registros
    ]

    valores_cpu = [
        float(registro["CPU"])
        for registro in registros
    ]

    plt.figure(figsize=(12, 6))
    plt.plot(horarios, valores_cpu, marker="o")
    plt.title("Utilização da CPU ao longo do tempo")
    plt.xlabel("Data e horário")
    plt.ylabel("Utilização (%)")
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()