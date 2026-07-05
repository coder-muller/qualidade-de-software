# Aula 14 - Qualidade de processo do Local Eats

> Disciplina: Qualidade de Software  
> Estudo de caso: Local Eats  
> PBL 9 - Entrega 3

---

## Integrantes

- Guilherme Coelho Muller
- Arthur Ortiz Fonseca
- Joao Pedro da Silva Caldeira

---

## 1. Mapeamento do processo atual

Ate aqui o foco das entregas foi o produto (testes manuais, unitarios, funcionais, TDD e BDD).
Nesta atividade o olhar passa a ser o processo que a equipe usa para desenvolver e validar as
funcionalidades do Local Eats.

O fluxo abaixo representa como a equipe trabalha na pratica, desde o recebimento de uma demanda ate
a entrega da funcionalidade na branch principal.

```mermaid
flowchart TD
    A[Recebimento da demanda] --> B[Planejamento e divisao entre integrantes]
    B --> C[Desenvolvimento em branch]
    C --> D[Escrita e execucao dos testes]
    D --> E{Testes passaram?}
    E -- Nao --> F[Correcao]
    F --> D
    E -- Sim --> G[Revisao do colega no Pull Request]
    G --> H{Aprovado?}
    H -- Nao --> F
    H -- Sim --> I[Merge na main e entrega]
```

Observacoes sobre o fluxo:

- A demanda costuma nascer do enunciado da atividade (PBL) e das funcionalidades do sistema.
- O desenvolvimento acontece em uma branch separada por integrante ou por funcionalidade.
- Os testes sao escritos junto com o codigo (unitarios com TDD) ou a partir do comportamento (BDD).
- A revisao ocorre no Pull Request antes do merge, funcionando como um ponto de verificacao.

---

## 2. Entradas, atividades e saidas

A tabela abaixo detalha as principais etapas do processo, identificando o que entra, o que e feito
e o que e produzido em cada uma.

| Etapa | Entrada | Atividade | Saida |
|-------|---------|-----------|-------|
| Planejamento | Enunciado da atividade e funcionalidades do Local Eats | Entendimento da demanda e divisao das tarefas entre os integrantes | Lista de tarefas e responsaveis definidos |
| Desenvolvimento | Tarefa definida e regra de negocio | Implementacao do codigo em branch dedicada | Codigo desenvolvido (por exemplo `src/pedido.py`) |
| Testes | Codigo desenvolvido e criterios esperados | Escrita e execucao dos testes (unitarios, e2e ou BDD) | Suite executada com resultado aprovado ou reprovado |
| Correcao | Testes reprovados ou observacoes da revisao | Ajuste do codigo ou dos testes | Codigo corrigido e testes passando |
| Revisao | Pull Request aberto | Analise do codigo por outro integrante | Aprovacao ou solicitacao de mudancas |
| Entrega | Pull Request aprovado | Merge na branch main e atualizacao da documentacao | Funcionalidade entregue e documentada |

---

## 3. Reflexao sobre o processo

### O processo utilizado pela equipe esta claramente definido?

Em parte. O fluxo existe e e seguido na pratica (desenvolver em branch, testar, revisar e integrar),
mas ele nasceu de forma informal, pela repeticao ao longo das atividades, e nao estava documentado
ate esta entrega. Registrar o fluxo ajuda a torna-lo explicito para todos.

### Todos os integrantes seguem o mesmo fluxo de trabalho?

Na maior parte sim. Cada integrante ficou responsavel por uma regra de negocio (pedido, desconto e
entrega) e todos passaram pelas etapas de desenvolvimento, teste e revisao. As pequenas diferencas
aparecem no rigor da escrita de testes antes do codigo, que nem sempre segue o TDD a risca.

### Em quais etapas a qualidade e verificada?

A qualidade e verificada principalmente em tres momentos: na escrita dos testes automatizados, na
execucao da suite (que reprova o codigo quando uma regra nao e atendida) e na revisao do Pull Request
feita por outro integrante antes do merge.

### Quais melhorias poderiam tornar o processo mais eficiente?

- Automatizar a execucao dos testes a cada alteracao, para nao depender da execucao manual.
- Registrar as demandas e os defeitos em um quadro ou em issues, dando visibilidade ao andamento.
- Padronizar um checklist minimo antes de abrir o Pull Request (testes passando e documentacao atualizada).

### Como a qualidade do processo impacta a qualidade do produto final?

Um processo claro reduz retrabalho e evita que erros cheguem a main. Quando as etapas de teste e
revisao sao respeitadas, as regras de negocio do Local Eats ficam mais confiaveis e as mudancas
futuras podem ser feitas com menor risco de regressao. Ou seja, a qualidade do processo se converte
diretamente em qualidade e estabilidade do produto entregue.
