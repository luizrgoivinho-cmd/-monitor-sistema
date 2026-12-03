import csv
from datetime import datetime

def registrar_historico(cpu, memoria, disco):
    agora = datetime.now()
    data = agora.strftime("%Y-%m-%d")
    horario = agora.strftime("%H:%M:%S")

    with open("historico.csv", "a", newline="") as arquivo:
        escritor = csv.writer(arquivo)

        if arquivo.tell() == 0:
            escritor.writerow([
                "Data",
                "Horário",
                "CPU",
                "Memória",
                "Disco"
            ])

        escritor.writerow([
            data,
            horario,
            cpu,
            memoria,
            disco
        ])

def ler_historico():
    try:
        with open("historico.csv", newline="") as arquivo:
            leitor = csv.DictReader(arquivo)
            return list(leitor)

    except FileNotFoundError:
        return []