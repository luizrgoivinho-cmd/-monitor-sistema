import json


def validar_limite(valor, recurso):
    if not isinstance(valor, (int, float)) or isinstance(valor, bool):
        raise ValueError(f"O limite de {recurso} deve ser numérico.")

    if not 0 <= valor <= 100:
        raise ValueError(
            f"O limite de {recurso} deve estar entre 0 e 100."
        )
        
def carregar_configuracoes():
    with open("config.json", "r") as arquivo:
        configuracoes = json.load(arquivo)

        limite_cpu = configuracoes["limites"]["cpu"]
        validar_limite(limite_cpu, "CPU")

        limite_memoria = configuracoes["limites"]["memoria"]
        validar_limite(limite_memoria, "memória")

        limite_disco = configuracoes["limites"]["disco"]
        validar_limite(limite_disco, "disco")

        intervalo = configuracoes["intervalo"]

        if not isinstance(intervalo, (int, float)) or isinstance(intervalo, bool):
            raise ValueError("O intervalo deve ser numérico.")

        if intervalo <= 0:
            raise ValueError("O intervalo deve ser maior que zero.")

    return configuracoes