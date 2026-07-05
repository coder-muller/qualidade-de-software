# Aula 15 - Modelos de maturidade do Local Eats

> Disciplina: Qualidade de Software  
> Estudo de caso: Local Eats  
> PBL 10 - Entrega 3

---

## Integrantes

- Guilherme Coelho Muller
- Arthur Ortiz Fonseca
- Joao Pedro da Silva Caldeira

---

## 1. Diagnostico de maturidade

Com base no processo mapeado na aula anterior, a equipe avaliou o quanto o processo de
desenvolvimento do Local Eats esta definido, gerenciado e aprimorado. A tabela usa como referencia
os niveis de maturidade do CMMI e do MPS.BR.

| Criterio | Sim | Parcial | Nao |
|----------|-----|---------|-----|
| Os requisitos sao documentados? | | X | |
| Existe controle de mudancas? | X | | |
| Ha atividades de teste definidas? | X | | |
| Os defeitos sao registrados? | | | X |
| O processo de desenvolvimento e conhecido por toda a equipe? | X | | |
| As tarefas sao planejadas e acompanhadas regularmente? | | X | |
| Existe padronizacao para implementacao de funcionalidades? | | X | |
| Os testes sao executados antes da entrega das funcionalidades? | X | | |
| Ha revisao de codigo ou validacao por outro integrante da equipe? | X | | |
| A equipe utiliza ferramentas para gerenciamento das atividades? | | X | |
| Os artefatos do projeto (requisitos, testes, codigo) sao organizados e versionados? | X | | |
| Existe rastreabilidade entre requisitos e funcionalidades implementadas? | | X | |
| A equipe realiza reunioes ou momentos de retrospectiva para identificar melhorias? | | | X |
| Existem indicadores ou metricas para acompanhar a qualidade do projeto? | | | X |

### Classificacao do processo

**Nivel: Gerenciado**, com alguns elementos de um processo Definido.

O processo da equipe ja apresenta caracteristicas de um nivel Gerenciado: o trabalho e versionado no
Git, ha atividades de teste definidas e executadas antes da entrega, e existe revisao por outro
integrante no Pull Request. Esses pontos mostram que o desenvolvimento nao acontece de forma
totalmente improvisada. Por outro lado, o processo ainda nao alcanca plenamente o nivel Definido:
os requisitos sao documentados apenas parcialmente, nao ha registro formal de defeitos nem
indicadores de qualidade, e a equipe nao realiza retrospectivas estruturadas. Por isso, a
classificacao mais honesta e Gerenciado em transicao para Definido, com boas praticas ja
incorporadas, mas ainda sem padronizacao e medicao formais em todas as etapas.

---

## 2. Lacunas identificadas

| Lacuna | Impacto |
|--------|---------|
| Ausencia de registro formal de defeitos | Bugs sao corrigidos de forma informal, sem historico nem rastreabilidade das correcoes |
| Falta de indicadores e metricas | Dificulta acompanhar a evolucao da qualidade e saber se o projeto esta melhorando |
| Testes executados manualmente | A verificacao depende de cada integrante lembrar de rodar a suite antes de entregar |
| Ausencia de retrospectivas | A equipe nao tem um momento estruturado para identificar e corrigir problemas do proprio processo |

---

## 3. Propostas de melhoria

| Melhoria | Beneficio |
|----------|-----------|
| Registrar defeitos e funcionalidades como issues no GitHub | Cria historico, rastreabilidade e visibilidade das correcoes e demandas |
| Configurar integracao continua para rodar os testes automaticamente | Garante que toda alteracao seja verificada, reduzindo o risco de regressao |
| Definir indicadores basicos (numero de testes, aprovados, falhos e cobertura) | Permite medir a qualidade e acompanhar a evolucao do projeto ao longo do tempo |
| Adotar uma retrospectiva curta ao fim de cada entrega | Estimula a melhoria continua e ajuda a amadurecer o processo |

As duas primeiras melhorias sao colocadas em pratica na atividade da PBL 12 (aula 17), com a criacao
de issues para gestao de defeitos e de um pipeline de integracao continua com indicadores de
qualidade.
