def _obter_valores(registros, recurso):
    return [
        float(registro[recurso])
        for registro in registros
    ]


def _calcular_estatistica(registros, recurso, calculo):
    if not registros:
        return 0

    valores = _obter_valores(registros, recurso)

    return calculo(valores)


def calcular_media_cpu(registros):
    return _calcular_estatistica(
        registros,
        "CPU",
        lambda valores: sum(valores) / len(valores)
    )


def calcular_maximo_cpu(registros):
    return _calcular_estatistica(registros, "CPU", max)


def calcular_media_memoria(registros):
    return _calcular_estatistica(
        registros,
        "Memória",
        lambda valores: sum(valores) / len(valores)
    )


def calcular_maximo_memoria(registros):
    return _calcular_estatistica(registros, "Memória", max)


def calcular_media_disco(registros):
    return _calcular_estatistica(
        registros,
        "Disco",
        lambda valores: sum(valores) / len(valores)
    )


def calcular_maximo_disco(registros):
    return _calcular_estatistica(registros, "Disco", max)
