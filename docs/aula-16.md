# Aula 16 - Qualidade em metodologias ageis do Local Eats

> Disciplina: Qualidade de Software  
> Estudo de caso: Local Eats  
> PBL 11 - Entrega 3

---

## Integrantes

- Guilherme Coelho Muller
- Arthur Ortiz Fonseca
- Joao Pedro da Silva Caldeira

---

## 1. Analise de praticas ageis no processo

A tabela avalia a presenca de praticas ageis no processo de desenvolvimento do Local Eats,
considerando conceitos de Scrum, XP, Kanban e Lean.

| Pratica | Existe no processo? | Como e aplicada atualmente | Pode ser melhorada? |
|---------|---------------------|----------------------------|---------------------|
| Planejamento iterativo | Parcial | Cada PBL funciona como uma iteracao curta com uma entrega ao final | Formalizar o inicio e o fim de cada iteracao com metas claras |
| Priorizacao de funcionalidades | Parcial | A priorizacao segue a ordem dos enunciados das atividades | Usar um backlog para priorizar de forma explicita |
| Entregas incrementais | Sim | A cada aula uma nova funcionalidade ou tipo de teste e entregue | Manter, garantindo que cada incremento fique testado |
| Feedback frequente | Parcial | O feedback vem da revisao no Pull Request e da correcao das atividades | Encurtar o ciclo de feedback com verificacao automatica |
| Trabalho colaborativo | Sim | Divisao de regras de negocio entre integrantes e revisao mutua | Ampliar praticas como programacao em par em partes criticas |
| Controle visual das atividades | Nao | Nao ha um quadro para acompanhar o andamento das tarefas | Adotar um quadro Kanban (GitHub Projects) |
| Melhoria continua | Parcial | Ajustes surgem de forma informal entre uma entrega e outra | Realizar retrospectivas curtas ao fim de cada entrega |

### Conclusao

O processo do Local Eats ja incorpora varias praticas ageis, com destaque para as entregas
incrementais e o trabalho colaborativo, que funcionam bem por causa da divisao clara de
responsabilidades e da revisao por Pull Request. Os principais pontos de melhoria estao na
visibilidade do trabalho e na formalizacao das iteracoes: hoje falta um controle visual das tarefas
e um momento estruturado de melhoria continua. Tornar o feedback mais rapido, com verificacao
automatica dos testes, e organizar as demandas em um quadro sao os passos que mais elevariam a
qualidade e a organizacao do processo sem adicionar burocracia desnecessaria.

---

## 2. Propostas de melhoria agil

| Melhoria proposta | Metodologia relacionada | Beneficio esperado |
|-------------------|-------------------------|--------------------|
| Utilizar um quadro Kanban (GitHub Projects) para acompanhar as tarefas | Kanban | Maior visibilidade do andamento e do que esta em desenvolvimento |
| Manter um backlog priorizado das funcionalidades e correcoes | Scrum | Clareza sobre o que sera feito primeiro e por que |
| Adotar integracao continua para rodar os testes a cada alteracao | XP (integracao continua) | Feedback rapido e reducao do risco de regressao |
| Realizar uma retrospectiva curta ao final de cada entrega | Scrum / Lean | Identificacao de melhorias no proprio processo (melhoria continua) |
| Limitar o trabalho em andamento para focar em poucas tarefas por vez | Kanban / Lean | Menos troca de contexto e entregas mais rapidas |

---

## 3. Definition of Ready (DoR)

Uma funcionalidade so entra em desenvolvimento quando atende aos criterios abaixo:

- O requisito possui uma descricao clara do comportamento esperado.
- Os criterios de aceitacao estao definidos.
- A regra de negocio envolvida esta compreendida por quem vai implementar.
- A funcionalidade esta priorizada e alguem ficou responsavel por ela.
- As dependencias necessarias (dados, telas ou funcoes de apoio) estao identificadas.

---

## 4. Definition of Done (DoD)

Uma funcionalidade e considerada concluida quando atende aos criterios abaixo:

- Os criterios de aceitacao da funcionalidade foram atendidos.
- O codigo foi implementado seguindo o padrao do projeto.
- Existem testes automatizados cobrindo a funcionalidade e todos passam.
- O codigo foi revisado por outro integrante no Pull Request.
- A documentacao correspondente (docs e README, quando aplicavel) foi atualizada.
- A alteracao foi integrada a branch main sem quebrar a suite de testes.
