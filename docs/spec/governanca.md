# Especificacao de Governanca e Stewardship — DE-17 F2 Catalogo Real v2

> Piloto publico DE-17 Governanca e stewardship (Fase A). Catalogo REAL governado (F2): 3 dominios espelho, 3 ativos reais anonimizados derivados de fatias publicas (NYC TLC 100 linhas, EIA 4 linhas, Census 3 linhas). Owner/steward/consumidores seguem FICTICIOS (exercicio); o que e real sao os ATIVOS governados, sem PII. Licenca MIT, holder Alex.

## 1. Dominios espelho (3)

| id | nome | owner | steward | descricao |
|----|------|-------|---------|-----------|
| dom_demografia | Demografia | Camila Freitas | Diego Almeida | Dominio espelho de demografia: populacao e renda mediana por condado, agregado Census anonimizado sem PII. |
| dom_energia | Energia Eletrica | Paula Nogueira | Tiago Mendes | Dominio espelho de energia eletrica: geracao mensal EIA por combustivel, agregado publico sem PII. |
| dom_mobilidade | Mobilidade Urbana | Marina Duarte | Rafael Teixeira | Dominio espelho de mobilidade urbana: viagens de taxi amarelo NYC TLC, fatia anonimizada sem PII. |

Todos os nomes de pessoas e equipes sao ficticios. Fonte geradora: `scripts/gerar_catalogo_real.py` (via `scripts/gerar_fixtures.py`), que LE `fixtures_reais_governados/` e deriva contagens/completude/hashes; saida em `fixtures/dominios.json` (versao `2.0.0-f2`, data-referencia `2026-11-30`).

## 2. Ativos reais governados (3)

1 ativo por dominio, todos versionados `2.0.0-f2`, classificacao `publica` (dado publico anonimizado), retencao valida, qualidade = completude medida da fatia.

| id | nome | dominio | linhas_fonte | classificacao | qualidade | retencao_ate | fonte |
|----|------|---------|--------------|---------------|-----------|--------------|-------|
| atv_nyc_tlc | viagens_taxi_nyc_2024_01 | dom_mobilidade | 100 | publica | 1.0 | 2028-12-31 | fixtures_reais_governados/nyc_tlc_sample.csv |
| atv_eia_eletricidade | geracao_eletricidade_mensal | dom_energia | 4 | publica | 1.0 | 2028-06-30 | fixtures_reais_governados/eia_sample.json |
| atv_census_populacao | populacao_renda_condados_ny | dom_demografia | 3 | publica | 1.0 | 2027-12-31 | fixtures_reais_governados/census_sample.json |

Detalhe completo (owner/steward/consumidores/fonte/hash) em `fixtures/ativos.json`. Contagens 100/4/3 medidas por leitura dos arquivos reais, nunca digitadas.

## 3. Proveniencia das fatias reais

| ativo | URL exata | acesso | licenca | sha256 da fatia local |
|-------|-----------|--------|---------|----------------------|
| atv_nyc_tlc | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; parquet https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet (espelho AWS ODR registry.opendata.aws) | 2026-11-30 | Dominio publico municipal NYC TLC (dados operacionais anonimizados de corridas; sem PII na fatia) | 03a2f17912c46f4ce55aedaccbd2ed9cd69c789527d79538142cdc84c253ec96 |
| atv_eia_eletricidade | https://www.eia.gov/electricity/data/browser/ ; bulk Table 1.1 https://www.eia.gov/totalenergy/data/monthly/ (arquivo table_1_01.xlsx, Jan/Fev 2024 COL/NG) | 2026-11-30 | Dominio publico federal 17 U.S.C. §105 (U.S. Energy Information Administration) | 7bcef05a7e5a53b458265ec8654f5a756de129570988e26edb870c8d0297bc27 |
| atv_census_populacao | https://www.census.gov/programs-surveys/popest.html (popest2023) ; https://www.census.gov/data/datasets/time-series/demo/saipe/model-tables.html (SAIPE2023) ; https://www.census.gov/geographies/reference-files/2024/geo/gazetteer-files.html (gazetteer2024) | 2026-11-30 | Dominio publico federal 17 U.S.C. §105 (U.S. Census Bureau) | 27843f5cdd5481f7a297ef9f1a95938d99bbd8511727d5484ded539059a64f8a |

Fatia local em `fixtures_reais_governados/` (somente leitura pelo gerador). Sintetico F1 preservado em `fixtures_sinteticas_backup/` (hashes `8051bb86…`, `b0a4b4fa…`, `c70c724b…`). Guardrail: sem rede externa no worker alem do gateway LLM; URLs declaradas por conhecimento + hashes medidos localmente; validacao de download fica com o orquestrador no PC.

## 4. Glossario

| termo | definicao |
|-------|-----------|
| owner | Responsavel de negocio pelo ativo; aprova acesso e retencao. Todo ativo deve ter exatamente 1 owner nao-nulo (ficticio neste exercicio). |
| steward | Responsavel tecnico/operacional pela qualidade e metadados. Todo ativo deve ter exatamente 1 steward nao-nulo (ficticio neste exercicio). |
| consumidor | Equipe que le/utiliza o ativo; nao decide governanca (ficticia). |
| classificacao | Nivel de sensibilidade: `publica`, `interna`, `restrita`, `confidencial`. Nunca nula. Ativos reais F2 sao todos `publica`. |
| qualidade_score | Nota 0..1 = completude da fatia (celulas preenchidas / total). Limiar 0.70. Abaixo disso e `problema_qualidade`. F2: 1.0 nos 3 ativos. |
| retencao_ate | Data ISO de expiracao; se `< 2026-11-30` e `retencao_vencida`. F2: todas validas. |
| cobertura | Fracao `numerador / denominador` onde denominador = total de ativos reais. Nunca percentual sem denominador. |
| excecao | Desvio temporario aprovado ou pendente, com estado rastreavel. F2: 4 casos adaptados ao real (1 simulado por tipo). |
| proveniencia | URL + acesso + licenca + sha256 da fatia que originou o ativo. Obrigatoria por POL-REA-01. |

## 5. Matriz owner / steward / consumidor (ativos reais)

| ativo | owner | steward | consumidores |
|-------|-------|---------|--------------|
| atv_nyc_tlc viagens_taxi_nyc_2024_01 | Marina Duarte | Rafael Teixeira | Equipe Mobilidade Ficticia |
| atv_eia_eletricidade geracao_eletricidade_mensal | Paula Nogueira | Tiago Mendes | Equipe Energia Ficticia |
| atv_census_populacao populacao_renda_condados_ny | Camila Freitas | Diego Almeida | Equipe Demografia Ficticia |

Regra: 3/3 ativos possuem owner e steward preenchidos (cobertura governanca 3/3).

## 6. Politica-modelo (decisoes registradas, 100% decidida)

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
| POL-REA-01 | proveniencia | Todo ativo real registra URL exata + data de acesso + licenca + sha256 da fatia em `fonte_arquivo`/`hash_fonte`; sem proveniencia nao ha `aprovado`. | Decidido |
| POL-REA-02 | sem-PII | Catalogo real so admite fatias anonimizadas/agregadas sem PII; owner/steward seguem ficticios; qualquer PII detectada abre `excecao_governanca` imediata. | Decidido |

Cobertura da politica: 10/10 decisoes com status Decidido (10/10 = 100%).

## 7. Fluxos e estados esperados

Funcao canonica `classificar_estado(ativo, data_ref="2026-11-30")`, prioridade nesta ordem:

1. se `owner` nulo/vazio OU `steward` nulo/vazio => `excecao_governanca`
2. senao se `classificacao` nula/vazia => `excecao_classificacao`
3. senao se `retencao_ate < data_ref` => `retencao_vencida`
4. senao se `qualidade_score < 0.70` => `problema_qualidade`
5. senao => `aprovado`

### 7.1 Fluxo aprovacao

`solicitado -> em_revisao -> aprovado | excecao_governanca | excecao_classificacao`

Os 3 ativos reais estao `aprovado` (3/3).

### 7.2 Fluxo excecao

`excecao_aberta -> em_analise -> aprovada | rejeitada`, com prazo 15 dias. Casos plantados em `fixtures/excecoes_plantadas.json` (adaptados ao real):

| excecao | tipo | estado_esperado | base real |
|---------|------|-----------------|-----------|
| exc_01 | sem-classificacao | excecao_classificacao | NYC sem classificacao (simulado) |
| exc_02 | sem-owner | excecao_governanca | EIA sem owner (simulado) |
| exc_03 | retencao-vencida | retencao_vencida | Census retencao 2025-06-30 (vencida simulada) |
| exc_04 | problema-qualidade | problema_qualidade | NYC qualidade 0.42 (baixa simulada) |

### 7.3 Fluxo problema de qualidade

`detectado -> triagem -> correcao -> verificado`, limiar 0.70, re-verificacao em 30 dias. Qualidade F2 = completude da fatia (100/100 NYC, 4/4 EIA, 3/3 Census => 1.0 nos 3).

## 8. Calendario de revisao

| periodo | atividade | responsavel |
|---------|-----------|-------------|
| trimestral (jan/abr/jul/out) | revisar qualidade por dominio (recalcular completude das fatias) | steward de cada dominio |
| semestral (jun/dez) | revisar matriz owner/steward/consumidor | owners + stewards |
| anual (nov) | revisar retencao e classificacao dos 3 ativos reais + revalidar hashes das fatias | owners |
| sob demanda | tratar excecao aberta em ate 15 dias | steward + owner |

## 9. Indicadores de cobertura (sempre com denominador)

| indicador | formula | valor F2 |
|-----------|---------|----------|
| cobertura governanca | ativos com owner+steward / total | 3/3 = 100% |
| cobertura classificacao | ativos com classificacao / total | 3/3 = 100% |
| cobertura retencao valida | ativos com retencao_ate >= 2026-11-30 / total | 3/3 = 100% |
| cobertura qualidade | ativos com score >= 0.70 / total | 3/3 = 100% |
| cobertura por dominio | ativos cobertos no dominio / total do dominio | 1/1 por dominio = 100% |
| decisoes de politica | decisoes Decidido / total | 10/10 = 100% |
| linhas governadas | NYC 100 + EIA 4 + Census 3 = 107 linhas em 3 ativos | 107/107 |

Medicao executada por `painel/gerar_painel.py` (le `fixtures/ativos.json`, nunca numero digitado); visuais em `painel/dashboard.html` via `painel/gerar_dashboard.py`.
