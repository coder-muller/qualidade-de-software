import pytest

from src.gorjeta import calcular_gorjeta


@pytest.mark.unit
def test_gorjeta_padrao_dez_porcento():
    assert calcular_gorjeta(100.0) == 10.0


@pytest.mark.unit
def test_gorjeta_percentual_customizado():
    assert calcular_gorjeta(80.0, percentual=15.0) == 12.0


@pytest.mark.unit
def test_gorjeta_arredonda_para_duas_casas():
    # 33.33 * 10% = 3.333, deve ser arredondado para 3.33
    assert calcular_gorjeta(33.33, percentual=10.0) == 3.33


@pytest.mark.unit
def test_gorjeta_zero_porcento():
    assert calcular_gorjeta(50.0, percentual=0.0) == 0.0


@pytest.mark.unit
def test_valor_conta_negativo_deve_falhar():
    with pytest.raises(ValueError, match="Valor da conta invalido"):
        calcular_gorjeta(-10.0)


@pytest.mark.unit
def test_percentual_acima_de_cem_deve_falhar():
    with pytest.raises(ValueError, match="Percentual de gorjeta invalido"):
        calcular_gorjeta(100.0, percentual=110.0)


@pytest.mark.unit
def test_percentual_negativo_deve_falhar():
    with pytest.raises(ValueError, match="Percentual de gorjeta invalido"):
        calcular_gorjeta(100.0, percentual=-5.0)
