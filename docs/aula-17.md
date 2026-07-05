# Aula 17 - Integracao continua, qualidade automatizada, metricas e gestao de defeitos do Local Eats

> Disciplina: Qualidade de Software  
> Estudo de caso: Local Eats  
> PBL 12 - Entrega 3

---

## Integrantes

- Guilherme Coelho Muller
- Arthur Ortiz Fonseca
- Joao Pedro da Silva Caldeira

---

## 1. Repositorio da atividade

Para esta atividade foi utilizado o proprio repositorio do projeto, onde ja estao as demais entregas
do Local Eats, aproveitando a estrutura de codigo e testes existente.

| Item | Descricao |
|------|-----------|
| Nome do repositorio | qualidade-de-software |
| Link do repositorio | https://github.com/coder-muller/qualidade-de-software |

Estrutura de diretorios envolvida na atividade:

```
qualidade-de-software/
├── .github/
│   └── workflows/
│       └── ci.yml
├── src/
│   └── gorjeta.py
├── tests/
│   └── unit/
│       └── test_gorjeta.py
├── artefatos/
│   └── evidencias/
│       └── pbl12-execucao-ci.log
├── requirements.txt
└── docs/
    └── aula-17.md
```

---

## 2. Planejamento da funcionalidade

A funcionalidade escolhida foi o calculo da gorjeta sugerida no fechamento do pedido, registrada como
uma issue antes do desenvolvimento.

| Item | Descricao |
|------|-----------|
| Titulo da Issue | Calculo de gorjeta sugerida no fechamento do pedido |
| Objetivo da funcionalidade | Sugerir ao cliente um valor de gorjeta a partir de um percentual configuravel (padrao de 10%) sobre o valor da conta |
| Link da Issue | https://github.com/coder-muller/qualidade-de-software/issues/1 |

---

## 3. Teste automatizado

| Item | Descricao |
|------|-----------|
| Tipo de teste | Unitario |
| Objetivo do teste | Validar o calculo da gorjeta, os limites do percentual, as entradas invalidas e o arredondamento para duas casas |
| Link para o arquivo do teste | https://github.com/coder-muller/qualidade-de-software/blob/main/tests/unit/test_gorjeta.py |

Codigo do teste:

```python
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
```

---

## 4. Pipeline de integracao continua

O pipeline foi configurado com GitHub Actions para executar os testes unitarios automaticamente a
cada push e pull request na branch main.

| Item | Descricao |
|------|-----------|
| Nome do workflow | CI - Qualidade Local Eats |
| Evento que dispara a execucao | push e pull_request na branch main |
| Link para o arquivo do workflow | https://github.com/coder-muller/qualidade-de-software/blob/main/.github/workflows/ci.yml |
| Link de uma execucao do workflow | https://github.com/coder-muller/qualidade-de-software/actions/runs/28740583322 |

Codigo do workflow:

```yaml
name: CI - Qualidade Local Eats

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  testes-unitarios:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout do codigo
        uses: actions/checkout@v4

      - name: Configurar Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Instalar dependencias
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt

      - name: Executar testes unitarios
        run: pytest tests/unit -v --cov=src
```

---

## 5. Indicadores de qualidade

Indicadores registrados a partir da execucao do pipeline:

| Indicador | Valor |
|-----------|-------|
| Quantidade de testes executados | 21 |
| Quantidade de testes aprovados | 21 |
| Quantidade de testes com falha | 0 |
| Status final do pipeline | Sucesso |
| Cobertura de codigo (src) | 95% (gorjeta.py com 100%) |

A evidencia completa da execucao esta em `artefatos/evidencias/pbl12-execucao-ci.log`.

---

## 6. Registro de defeito

Durante o desenvolvimento da funcionalidade foi identificado um defeito de arredondamento, registrado
como uma issue de bug.

| Item | Descricao |
|------|-----------|
| Titulo do defeito | Gorjeta retorna valor com casas decimais incorretas |
| Severidade | Media |
| Link da Issue | https://github.com/coder-muller/qualidade-de-software/issues/2 |

**Qual foi o defeito?**  
A primeira versao de `calcular_gorjeta` retornava o valor sem arredondamento, gerando dizimas como
`3.3330000000000002` para uma conta de R$ 33,33 com 10%.

**Como ele foi identificado?**  
O teste `test_gorjeta_arredonda_para_duas_casas` falhou ao comparar o resultado esperado (3.33) com o
valor retornado pela funcao.

**Como foi corrigido?**  
Foi aplicado `round(valor, 2)` no retorno da funcao, garantindo duas casas decimais. Apos a correcao,
o teste passou e o pipeline ficou verde.
