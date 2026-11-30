# lab-data-governance-stewardship — DE-17 Catálogo Real F2

## 1. Título e badges

![catalogo-real](https://img.shields.io/badge/catalogo-F2_real-blue) ![fixtures](https://img.shields.io/badge/fixtures-3_ativos_reais-lightgrey) ![testes](https://img.shields.io/badge/testes-8_passando-green) ![licenca](https://img.shields.io/badge/licenca-MIT-yellow)

Piloto público DE-17 Governança e stewardship, F2 catálogo real: 3 domínios espelho, 3 ativos reais anonimizados e sem PII (NYC 100 linhas + EIA 4 linhas + Census 3 linhas = 107 linhas governadas).

## 2. Nota charter DE-17 e disclaimer

Charter: `Alex-Defender/trilhas/esteira-projetos/charters-completos-83.md` §DE-17 (conceito, policy, matriz, fluxos e cobertura). Este repositório é a materialização F2 desse charter. A F1 (organização fictícia, 12 ativos sintéticos seed 42) foi aceita em 2026-11-30 e está preservada em `fixtures_sinteticas_backup/` apenas como referência histórica.

Disclaimer: os ATIVOS governados são REAIS (datasets públicos anonimizados, sem PII). Pessoas, equipes, owners e stewards seguem 100% FICTÍCIOS, pois o exercício simula os papéis sem deter os dados. Sem produção, sem rede externa no worker e sem segredos no repositório. Referências NIST/DAMA são citadas por conhecimento; downloads integrais ficam com o orquestrador no PC.

## 3. O que é

Catálogo funcional de governança sobre dado real. Cada ativo tem dono e responsável técnico definidos, classificação registrada, nota de qualidade medida e prazo de retenção explícito. O catálogo é DERIVADO POR LEITURA das fatias públicas: o gerador conta as linhas, mede a completude (células preenchidas sobre o total, que vira o `qualidade_score`) e registra o sha256 de cada fonte como proveniência. Nenhum número é digitado à mão.

Entregas: spec v2 com proveniência, fixtures versionadas, bateria stdlib de 8 testes, painel de cobertura, dashboard HTML com SVG e este README. Tudo com Python stdlib apenas, arquivos pequenos em KB, reprodução por um comando.

## 4. Para quem é / não é

Para: estudantes e revisores do piloto DE-17 que precisam de um exemplo mínimo, auditável e reproduzível de stewardship aplicado sobre dado real público. Serve para responder "quem responde por este dataset, ele está íntegro e pode ser usado?".

Não é: solução de produção, MDM, catálogo corporativo ou tratamento de dados pessoais. Não conecta em banco, API ou nuvem. Owners e stewards fictícios não autorizam nenhum acesso real.

## 5. Arquitetura

```mermaid
flowchart LR
    REAL[Fontes reais TLC EIA Census] --> GERADOR[Gerador deriva catalogo real]
    GERADOR --> SPEC[Spec de governanca v2]
    SPEC --> TESTS[Bateria de testes stdlib]
    GERADOR --> PAINEL[Medicao de cobertura por dominio]
    PAINEL --> DASH[Dashboard HTML com SVG]
    DASH --> RESUMO[Resumo gerado por codigo]
    TESTS --> SOURCES[SOURCES com hashes]
    SOURCES --> README[README quinze secoes]
```

Leitura do diagrama: as fatias reais alimentam o gerador, que deriva o catálogo. A spec documenta as regras. Os testes validam tudo. O painel mede cobertura, o dashboard ilustra e o resumo consolida. SOURCES prova a origem com hashes. Este README explica o conjunto.

## 6. Tabela fontes

| fonte | URL | acesso | nota |
|-------|-----|--------|------|
| NYC TLC trip record data, parquet yellow 2024-01 | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; parquet https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet | 2026-11-30 | Fatia local de 100 linhas, sha256 `03a2f179…`; página HTML de índice marcada `parcial`. |
| EIA eletricidade, Table 1.1 Net Generation | https://www.eia.gov/electricity/data/browser/ ; bulk https://www.eia.gov/electricity/monthly/xls/table_1_01.xlsx | 2026-11-30 | Domínio público federal 17 U.S.C. §105; fatia de 4 linhas, sha256 `7bcef05a…`; sem chave, via bulk estático. |
| Census popest2023 + SAIPE2023 + gazetteer 2024 | https://www2.census.gov/programs-surveys/popest/datasets/2020-2023/counties/totals/co-est2023-alldata.csv ; https://www2.census.gov/programs-surveys/saipe/datasets/2023/2023-state-and-county/est23all.xls ; https://www2.census.gov/geo/docs/maps-data/data/gazetteer/2024_Gazetteer/2024_gaz_counties_36.txt | 2026-11-30 | Domínio público federal 17 U.S.C. §105; fatia de 3 condados NY, sha256 `27843f5c…`. |
| NIST CSF 2.0 PDF | https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf | 2026-11-30 | Referência conceitual; `parcial`, sem download no worker offline. |
| NIST CSF visão geral | https://www.nist.gov/cyberframework | 2026-11-30 | Página HTML; hash não se aplica; `parcial`. |
| DAMA-DMBOK | https://www.damadmbok.org/dmbok-framework | 2026-11-30 | Taxonomia de governança; `parcial`. |
| Fixtures locais | fixtures/*.json | 2026-11-30 | sha256 do catálogo derivado em SOURCES.md; backup F1 em fixtures_sinteticas_backup/. |

Detalhes, hashes completos e notas de honestidade em `SOURCES.md`.

## 7. Como flui

1. `python3 scripts/gerar_fixtures.py` lê `fixtures_reais_governados/` e deriva 3 domínios + 3 ativos (100/4/3) + 4 exceções plantadas. A completude medida vira qualidade e o hash medido vira proveniência.
2. `docs/spec/governanca.md` v2 define proveniência, matriz owner/steward sobre ativos reais, política 10/10 (inclui `POL-REA-01` de proveniência e `POL-REA-02` de ausência de PII) e a função `classificar_estado` com 5 saídas.
3. Fluxos: aprovação (`solicitado -> em_revisao -> aprovado`); exceção (`aberta -> analise -> aprovada/rejeitada`, prazo de 15 dias); qualidade (`detectado -> triagem -> correcao -> verificado`, limiar 0.70).
4. `python3 painel/gerar_painel.py` mede cobertura por domínio. `python3 painel/gerar_dashboard.py` gera `painel/dashboard.html` com 4 visuais SVG. `python3 painel/gerar_resumo.py` gera `painel/resumo.md`.
5. `python3 -m unittest discover -s tests -v` valida tudo: 8 testes verdes.

## 8. Qualidade bateria

Bateria `tests/test_governanca.py`, 8 testes stdlib, sem rede:

- contagens reais 100/4/3 conferidas por releitura das fatias (o teste lê os arquivos de novo, então número digitado não passa);
- todo ativo tem owner, steward, arquivo-fonte e hash_fonte;
- policy 100% decidida (10/10, inclui `POL-REA-01/02`);
- exceções plantadas vão ao estado esperado (4/4);
- casos críticos individuais por tipo (sem classificação, sem owner, retenção vencida, qualidade baixa);
- cobertura com denominador (3/3 global, 1/1 por domínio, completude 1.0);
- reprodução determinística (2 gerações seguidas produzem o mesmo sha256, via `sys.executable` para rodar em qualquer máquina);
- dashboard existe, contém `<svg>` e as contagens 100/4/3.

## 9. Resultados

Contagens e hashes obtidos por execução real, nunca digitados:

- Domínios: 3/3. Ativos reais: 3/3. Linhas governadas: 107/107 (100 NYC + 4 EIA + 3 Census). Exceções plantadas: 4.
- Cobertura governança: 3/3. Classificação: 3/3 (`publica` nos três ativos). Retenção válida: 3/3 (vencimentos em 2027–2028, referência 2026-11-30). Qualidade >= 0.70: 3/3 (todos 1.0, pois as fatias vieram 100% completas).
- Por domínio: 1/1 em dom_mobilidade (100 linhas), dom_energia (4 linhas) e dom_demografia (3 linhas).
- sha256 dominios.json: `f423644d89f2e6ed85b843b29aeb965ca26c1abe45322695e2b470ffcefd7ba3`
- sha256 ativos.json: `6e71bfef4301688d101bc305f783fface12ed8d1028cf5a69aab5d6ca5f219e9`
- sha256 excecoes_plantadas.json: `0c203e5b5b0b1d2950b6f807799b3801e05cb59821e33f3680c4b1fbc3dd100a`
- sha256 nyc_tlc_sample.csv: `03a2f17912c46f4ce55aedaccbd2ed9cd69c789527d79538142cdc84c253ec96`
- sha256 eia_sample.json: `7bcef05a7e5a53b458265ec8654f5a756de129570988e26edb870c8d0297bc27`
- sha256 census_sample.json: `27843f5cdd5481f7a297ef9f1a95938d99bbd8511727d5484ded539059a64f8a`
- Testes: 8/8 OK via `python3 -m unittest discover -s tests -v` (no PC sem `python3` no PATH: `uv run --no-project python -m unittest discover -s tests -v`; regeneração portátil via `sys.executable`).

## 10. Painel

- `painel/arquitetura.mmd`: diagrama flowchart LR validado (sem `END`, sem parênteses nos rótulos, sem `<br/>`).
- `painel/gerar_painel.py`: mede cobertura por domínio a partir do código (3 ativos, 107 linhas) e imprime `1/1` por domínio.
- `painel/gerar_dashboard.py`: gera `painel/dashboard.html` (stdlib apenas, SVG inline, sem dependências) com cabeçalho, 4 cards de KPI, 4 seções visuais (barras de cobertura por domínio, barras de qualidade por ativo, linha do tempo de retenção e tabela matriz owner/steward) e rodapé de proveniência com hashes. Para ver: rode o gerador e abra `painel/dashboard.html` no navegador com duplo clique.
- `painel/gerar_resumo.py`: gera `painel/resumo.md` a partir do código, nunca digitado.
- `painel/resumo.md` + `painel/dashboard.html`: tabelas por domínio, totais globais e hashes, tudo derivado dos fixtures.

## 11. Estrutura

```
docs/spec/governanca.md
fixtures/dominios.json
fixtures/ativos.json
fixtures/excecoes_plantadas.json
fixtures_sinteticas_backup/dominios.json
fixtures_sinteticas_backup/ativos.json
fixtures_sinteticas_backup/excecoes_plantadas.json
fixtures_reais_governados/nyc_tlc_sample.csv
fixtures_reais_governados/eia_sample.json
fixtures_reais_governados/census_sample.json
scripts/gerar_fixtures.py
scripts/gerar_catalogo_real.py
tests/test_governanca.py
painel/arquitetura.mmd
painel/gerar_painel.py
painel/gerar_dashboard.py
painel/gerar_resumo.py
painel/resumo.md
painel/dashboard.html
SOURCES.md
README.md
```

`resultado.json` e `progresso.log` são gerados a cada execução em `.prime/` (fora do versionamento) e não fazem parte do pacote publicado.

## 12. Reprodução

```bash
python3 scripts/gerar_fixtures.py && python3 painel/gerar_painel.py && python3 painel/gerar_dashboard.py && python3 painel/gerar_resumo.py && python3 -m unittest discover -s tests -v && sha256sum fixtures/*.json fixtures_reais_governados/* fixtures_sinteticas_backup/*.json
```

Um comando, stdlib apenas, determinístico (derivação por leitura, sem número digitado). No Windows sem `python3` no PATH, troque `python3` por `uv run --no-project python` a partir da pasta do repositório.

## 13. Limites honestos

- Owners e stewards são fictícios; nada aqui autoriza acesso real a nenhum dado.
- Sem validação de download integral NIST/DAMA/TLC/EIA/Census no worker offline; fica com o orquestrador no PC. Páginas HTML estão marcadas `parcial` porque conteúdo dinâmico não admite hash estável.
- Cobertura 3/3 reflete a base real fatiada (107 linhas); as exceções de retenção vencida e qualidade baixa são simuladas à parte para exercitar os fluxos.
- Mermaid validado por regra local (prefixo `flowchart LR` + ausência de tokens proibidos), não por renderizador externo.
- `python` puro não existe no container do worker (usa-se `python3`); os testes de regeneração usam `sys.executable` para rodar em qualquer máquina.

## 14. Histórico

- 2026-11-30 F1 fundação: spec + fixtures sintéticas seed 42 + SOURCES + bateria de 6 testes + painel em markdown + README de 15 seções (commit `0d4e820`).
- 2026-11-30 F2 catálogo real: sintético de 12 ativos vai para `fixtures_sinteticas_backup/`; catálogo real de 3 ativos (100/4/3) vira `fixtures/`; spec v2 com política 10/10 e dashboard HTML com SVG (commit `421a829`, publicado).
- 2026-11-30 polish: dashboard reorganizado com KPIs, CSS e rodapé de proveniência (commit `37ef069`).
- Estado atual: aceito, repositório público em sync. Trilha seguinte do charter: DE-18 (MDM e dados de referência).

## 15. Licença MIT

MIT License, holder Alex (ver `LICENSE`). Uso livre com atribuição; sem garantia.
