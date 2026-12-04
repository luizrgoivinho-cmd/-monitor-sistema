def calcular_media_cpu(registros):
    if not registros:
        return 0

    valores = [
        float(registro["CPU"])
        for registro in registros
    ]

    return sum(valores) / len(valores)


def calcular_maximo_cpu(registros):
    if not registros:
        return 0

    valores = [
        float(registro["CPU"])
        for registro in registros
    ]

    return max(valores)

def calcular_media_memoria(registros):
    if not registros:
        return 0

    valores = [
        float(registro["Memória"])
        for registro in registros
    ]

    return sum(valores) / len(valores)

def calcular_maximo_memoria(registros):
    if not registros:
        return 0

    valores = [
        float(registro["Memória"])
        for registro in registros
    ]

    return max(valores)

def calcular_media_disco(registros):
    if not registros:
        return 0

    valores = [
        float(registro["Disco"])
        for registro in registros
    ]

    return sum(valores) / len(valores)

def calcular_maximo_disco(registros):
    if not registros:
        return 0

    valores = [
        float(registro["Disco"])
        for registro in registros
    ]

    return max(valores)