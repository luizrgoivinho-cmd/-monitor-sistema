import json
import os
import math
from caminhos import DIRETORIO_DADOS


def validar_limite(valor, recurso):
    if not isinstance(valor, (int, float)) or isinstance(valor, bool):
        raise ValueError(f"O limite de {recurso} deve ser numérico.")

    try:
        finito = math.isfinite(valor)
    except OverflowError:
        finito = False

    if not finito:
        raise ValueError(f"O limite de {recurso} deve ser um número finito.")

    if not 0 <= valor <= 100:
        raise ValueError(
            f"O limite de {recurso} deve estar entre 0 e 100."
        )

def carregar_configuracoes():
    try:
        with open(
            os.path.join(DIRETORIO_DADOS, "config.json"),
            "r"
        ) as arquivo:
            configuracoes = json.load(arquivo)

        if not isinstance(configuracoes, dict):
            raise ValueError(
                "A configuração deve ser um objeto JSON."
            )

        if "limites" in configuracoes and not isinstance(
            configuracoes["limites"], dict
        ):
            raise ValueError(
                "A seção 'limites' deve ser um objeto JSON."
            )

        limite_cpu = configuracoes["limites"]["cpu"]
        validar_limite(limite_cpu, "CPU")

        limite_memoria = configuracoes["limites"]["memoria"]
        validar_limite(limite_memoria, "memória")

        limite_disco = configuracoes["limites"]["disco"]
        validar_limite(limite_disco, "disco")

        intervalo = configuracoes["intervalo"]

        if not isinstance(intervalo, (int, float)) or isinstance(intervalo, bool):
            raise ValueError("O intervalo deve ser numérico.")

        try:
            finito = math.isfinite(intervalo)
        except OverflowError:
            finito = False

        if not finito:
            raise ValueError("O intervalo deve ser um número finito.")

        if intervalo <= 0:
            raise ValueError("O intervalo deve ser maior que zero.")

    except FileNotFoundError:
        raise FileNotFoundError(
            "Arquivo config.json não encontrado."
        )

    except json.JSONDecodeError:
        raise ValueError(
            "O arquivo config.json contém um JSON inválido."
        )

    except KeyError as erro:
        raise ValueError(
            f"Configuração obrigatória ausente: {erro.args[0]}."
        )

    return configuracoes
