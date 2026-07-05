"""Regras de negocio para calculo da gorjeta sugerida no fechamento do pedido."""


def calcular_gorjeta(valor_conta: float, percentual: float = 10.0) -> float:
    if valor_conta < 0:
        raise ValueError("Valor da conta invalido")

    if percentual < 0 or percentual > 100:
        raise ValueError("Percentual de gorjeta invalido")

    return round(valor_conta * percentual / 100, 2)
