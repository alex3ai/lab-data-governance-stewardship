# Especificacao de Governanca e Stewardship — DE-17 F1 Fundacao

> Piloto publico DE-17 Governanca e stewardship (Fase A, proposto). Organizacao FICTICIA, 3 dominios, 12 ativos sinteticos versionados (seed 42 + sha256). Sem PII, sem producao. Licenca MIT, holder Alex.

## 1. Dominios (3)

| id | nome | owner | steward | descricao |
|----|------|-------|---------|-----------|
| dom_operacoes | Operacoes Ficticias | Paula Nogueira | Tiago Mendes | Dominio ficticio de operacoes: pedidos, entregas e SLA logistico. |
| dom_suprimentos | Suprimentos Ficticios | Camila Freitas | Diego Almeida | Dominio ficticio de suprimentos: fornecedores, contratos e estoque. |
| dom_vendas | Vendas Ficticias | Marina Duarte | Rafael Teixeira | Dominio ficticio de vendas: funil, pedidos e metas por canal. |

Todos os nomes de pessoas e equipes sao ficticios. Fonte geradora: `scripts/gerar_fixtures.py` (seed 42), saida em `fixtures/dominios.json` (versao `1.0.0-f1`, data-referencia `2026-11-30`).

## 2. Ativos (12)

4 ativos por dominio, todos versionados `1.0.0-f1`.

| id | nome | dominio | classificacao | qualidade | retencao_ate |
|----|------|---------|---------------|-----------|--------------|
| atv_01 | funil_conversao_mensal | dom_vendas | publica | 0.756 | 2027-06-30 |
| atv_02 | pedidos_por_canal_2024 | dom_vendas | confidencial | 0.806 | 2027-12-31 |
| atv_03 | metas_trimestrais_vendas | dom_vendas | confidencial | 0.919 | 2028-06-30 |
| atv_04 | devolucoes_por_motivo | dom_vendas | confidencial | 0.886 | 2028-12-31 |
| atv_05 | pedidos_entrega_sla | dom_operacoes | publica | 0.757 | 2027-06-30 |
| atv_06 | roteiros_distribuicao | dom_operacoes | restrita | 0.804 | 2027-12-31 |
| atv_07 | incidentes_operacionais | dom_operacoes | restrita | 0.879 | 2028-06-30 |
| atv_08 | capacidade_armazens | dom_operacoes | restrita | 0.801 | 2028-12-31 |
| atv_09 | cadastro_fornecedores | dom_suprimentos | restrita | 0.936 | 2027-06-30 |
| atv_10 | contratos_fornecimento | dom_suprimentos | interna | 0.925 | 2027-12-31 |
| atv_11 | estoque_materiais | dom_suprimentos | confidencial | 0.911 | 2028-06-30 |
| atv_12 | avaliacao_fornecedores | dom_suprimentos | interna | 0.814 | 2028-12-31 |

Detalhe completo (owner/steward/consumidores) em `fixtures/ativos.json`.

## 3. Glossario

| termo | definicao |
|-------|-----------|
| owner | Responsavel de negocio pelo ativo; aprova acesso e retencao. Todo ativo deve ter exatamente 1 owner nao-nulo. |
| steward | Responsavel tecnico/operacional pela qualidade e metadados. Todo ativo deve ter exatamente 1 steward nao-nulo. |
| consumidor | Equipe que le/utiliza o ativo; nao decide governanca. |
| classificacao | Nivel de sensibilidade: `publica`, `interna`, `restrita`, `confidencial`. Nunca nula. |
| qualidade_score | Nota 0..1 de qualidade; limiar 0.70. Abaixo disso e `problema_qualidade`. |
| retencao_ate | Data ISO de expiracao; se `< 2026-11-30` e `retencao_vencida`. |
| cobertura | Fracao `numerador / denominador` onde denominador = total de ativos. Nunca percentual sem denominador. |
| excecao | Desvio temporario aprovado ou pendente, com estado rastreavel. |

## 4. Matriz owner / steward / consumidor

| ativo | owner | steward | consumidores |
|-------|-------|---------|--------------|
| atv_01 funil_conversao_mensal | Marina Duarte | Rafael Teixeira | Equipe Canais Ficticia |
| atv_02 pedidos_por_canal_2024 | Marina Duarte | Rafael Teixeira | Equipe Planejamento Ficticia |
| atv_03 metas_trimestrais_vendas | Marina Duarte | Rafael Teixeira | Equipe Financas Ficticia |
| atv_04 devolucoes_por_motivo | Marina Duarte | Rafael Teixeira | Equipe Suporte Ficticio |
| atv_05 pedidos_entrega_sla | Paula Nogueira | Tiago Mendes | Equipe Logistica Ficticia |
| atv_06 roteiros_distribuicao | Paula Nogueira | Tiago Mendes | Equipe Transporte Ficticia |
| atv_07 incidentes_operacionais | Paula Nogueira | Tiago Mendes | Equipe Qualidade Ficticia |
| atv_08 capacidade_armazens | Paula Nogueira | Tiago Mendes | Equipe Armazem Ficticio |
| atv_09 cadastro_fornecedores | Camila Freitas | Diego Almeida | Equipe Compras Ficticia |
| atv_10 contratos_fornecimento | Camila Freitas | Diego Almeida | Equipe Juridico Ficticio |
| atv_11 estoque_materiais | Camila Freitas | Diego Almeida | Equipe Estoque Ficticia |
| atv_12 avaliacao_fornecedores | Camila Freitas | Diego Almeida | Equipe Auditoria Ficticia |

Regra: 12/12 ativos possuem owner e steward preenchidos (cobertura governanca 12/12).

## 5. Politica-modelo (decisoes registradas, 100% decidida)

| id | tema | decisao | status |
|----|------|---------|--------|
| POL-CLS-01 | classificacao | Todo ativo recebe exatamente 1 de publica/interna/restrita/confidencial; nulo e proibido. | Decidido |
| POL-CLS-02 | classificacao | `confidencial` exige owner + steward + retencao explicita; sem excecao implicita. | Decidido |
| POL-QLD-01 | qualidade | Limiar 0.70; abaixo disso abre `problema_qualidade`, nunca `aprovado`. | Decidido |
| POL-QLD-02 | qualidade | Re-verificacao em ate 30 dias apos correcao. | Decidido |
| POL-ACE-01 | acesso | Owner aprova; steward implementa; consumidor apenas le. | Decidido |
| POL-ACE-02 | acesso | Ativo sem owner/steward cai em `excecao_governanca` e bloqueia novo acesso. | Decidido |
| POL-RET-01 | retencao | `retencao_ate` obrigatoria ISO; vencida (`< 2026-11-30`) vira `retencao_vencida`. | Decidido |
| POL-RET-02 | retencao | Revisao anual de retencao por dominio (ver calendario). | Decidido |

Cobertura da politica: 8/8 decisoes com status Decidido (8/8 = 100%).

## 6. Fluxos e estados esperados

Funcao canonica `classificar_estado(ativo, data_ref="2026-11-30")`, prioridade nesta ordem:

1. se `owner` nulo/vazio OU `steward` nulo/vazio => `excecao_governanca`
2. senao se `classificacao` nula/vazia => `excecao_classificacao`
3. senao se `retencao_ate < data_ref` => `retencao_vencida`
4. senao se `qualidade_score < 0.70` => `problema_qualidade`
5. senao => `aprovado`

### 6.1 Fluxo aprovacao

`solicitado -> em_revisao -> aprovado | excecao_governanca | excecao_classificacao`

### 6.2 Fluxo excecao

`excecao_aberta -> em_analise -> aprovada | rejeitada`, com prazo 15 dias. Casos plantados em `fixtures/excecoes_plantadas.json`:

| excecao | tipo | estado_esperado |
|---------|------|-----------------|
| exc_01 | sem-classificacao | excecao_classificacao |
| exc_02 | sem-owner | excecao_governanca |
| exc_03 | retencao-vencida | retencao_vencida |
| exc_04 | problema-qualidade | problema_qualidade |

### 6.3 Fluxo problema de qualidade

`detectado -> triagem -> correcao -> verificado`, limiar 0.70, re-verificacao em 30 dias.

## 7. Calendario de revisao

| periodo | atividade | responsavel |
|---------|-----------|-------------|
| trimestral (jan/abr/jul/out) | revisar qualidade por dominio | steward de cada dominio |
| semestral (jun/dez) | revisar matriz owner/steward/consumidor | owners + stewards |
| anual (nov) | revisar retencao e classificacao dos 12 ativos | owners |
| sob demanda | tratar excecao aberta em ate 15 dias | steward + owner |

## 8. Indicadores de cobertura (sempre com denominador)

| indicador | formula | valor F1 |
|-----------|---------|----------|
| cobertura governanca | ativos com owner+steward / total | 12/12 = 100% |
| cobertura classificacao | ativos com classificacao / total | 12/12 = 100% |
| cobertura retencao valida | ativos com retencao_ate >= 2026-11-30 / total | 12/12 = 100% |
| cobertura qualidade | ativos com score >= 0.70 / total | 12/12 = 100% |
| cobertura por dominio | ativos cobertos no dominio / total do dominio | 4/4 por dominio = 100% |
| decisoes de politica | decisoes Decidido / total | 8/8 = 100% |

Medicao executada por `painel/gerar_painel.py` (le `fixtures/ativos.json`, nunca numero digitado).
