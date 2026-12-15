import csv
from datetime import datetime
import os
from caminhos import DIRETORIO_DADOS


def registrar_historico(cpu, memoria, disco):
    agora = datetime.now()
    data = agora.strftime("%Y-%m-%d")
    horario = agora.strftime("%H:%M:%S")

    with open(
        os.path.join(DIRETORIO_DADOS, "historico.csv"),
        "a",
        newline=""
    ) as arquivo:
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
        with open(
            os.path.join(DIRETORIO_DADOS, "historico.csv"),
            "r",
            newline=""
        ) as arquivo:
            leitor = csv.DictReader(arquivo)
            return list(leitor)

    except FileNotFoundError:
        return []