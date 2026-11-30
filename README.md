# lab-data-governance-stewardship — DE-17 Catalogo Real F2

## 1. Titulo e badges

![catalogo-real](https://img.shields.io/badge/catalogo-F2_real-blue) ![fixtures](https://img.shields.io/badge/fixtures-3_ativos_reais-lightgrey) ![testes](https://img.shields.io/badge/testes-8_passando-green) ![licenca](https://img.shields.io/badge/licenca-MIT-yellow)

Piloto publico DE-17 Governanca e stewardship, F2 catalogo real: 3 dominios espelho, 3 ativos reais anonimizados (NYC 100 + EIA 4 + Census 3 = 107 linhas).

## 2. Nota charter DE-17 e disclaimer

Charter: `Alex-Defender/trilhas/esteira-projetos/charters-completos-83.md` §DE-17 (conceito/policy/matriz/fluxos/cobertura). Este repo e a materializacao F2 desse charter (F1 aceita em 2026-11-30, commit `0d4e820`).

Disclaimer: ativos governados sao REAIS (datasets publicos anonimizados, sem PII); pessoas, equipes, owner/steward seguem 100% FICTICIOS (exercicio). Sem producao, sem rede externa no worker. Referencias NIST/DAMA citadas por conhecimento; downloads integrais ficam com o orquestrador.

## 3. O que e

Catalogo funcional de governanca sobre dado real: spec v2 com proveniencia, fixtures derivados por leitura das fatias, bateria stdlib de 8 testes, painel de cobertura + dashboard HTML com SVG e README padrao. Tudo em `/workspace`, Python stdlib apenas, arquivos pequenos em KB.

## 4. Para quem e / nao e

Para: estudantes e revisores do piloto DE-17 que precisam de exemplo minimo, auditavel e reproduzivel de stewardship sobre dado real publico.

Nao e: solucao de producao, MDM, nem tratamento de dados pessoais. Nao conecta em banco, API ou nuvem. Owner/steward ficticios nao autorizam acesso real.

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

## 6. Tabela fontes

| fonte | URL | acesso | nota |
|-------|-----|--------|------|
| NYC TLC trip record data + parquet 2024-01 | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet | 2026-11-30 | Fatia local 100 linhas sha256 `03a2f179…`; pagina HTML `parcial` |
| EIA eletricidade browser + bulk mensal | https://www.eia.gov/electricity/data/browser/ ; https://www.eia.gov/totalenergy/data/monthly/ | 2026-11-30 | Dominio publico 17 U.S.C. §105; fatia 4 linhas sha256 `7bcef05a…` |
| Census popest + SAIPE + gazetteer | https://www.census.gov/programs-surveys/popest.html ; https://www.census.gov/data/datasets/time-series/demo/saipe/model-tables.html ; https://www.census.gov/geographies/reference-files/2024/geo/gazetteer-files.html | 2026-11-30 | Dominio publico 17 U.S.C. §105; fatia 3 linhas sha256 `27843f5c…` |
| NIST CSF 2.0 PDF | https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf | 2026-11-30 | Referencia conceitual; `parcial`: sem download no worker offline |
| NIST CSF visao geral | https://www.nist.gov/cyberframework | 2026-11-30 | Pagina HTML; hash nao se aplica; `parcial` |
| DAMA-DMBOK | https://www.damadmbok.org/dmbok-framework | 2026-11-30 | Taxonomia de governanca; `parcial` |
| Fixtures locais | fixtures/*.json | 2026-11-30 | sha256 reais em SOURCES.md; backup F1 em fixtures_sinteticas_backup/ |

Detalhes em `SOURCES.md`.

## 7. Como flui

1. `python3 scripts/gerar_catalogo_real.py` (ou `python3 scripts/gerar_fixtures.py`) le `fixtures_reais_governados/` e deriva 3 dominios + 3 ativos (100/4/3) + 4 excecoes (completude vira qualidade, hash vira proveniencia).
2. `docs/spec/governanca.md` v2 define proveniencia, matriz real, politica 10/10 (inclui POL-REA-01/02) e funcao `classificar_estado` com 5 saidas.
3. Fluxos: aprovacao `solicitado -> em_revisao -> aprovado`; excecao `aberta -> analise -> aprovada/rejeitada`; qualidade `detectado -> triagem -> correcao -> verificado`.
4. `python3 painel/gerar_painel.py` mede cobertura; `python3 painel/gerar_dashboard.py` gera `painel/dashboard.html` com 4 visuais SVG; `python3 painel/gerar_resumo.py` gera `painel/resumo.md`.
5. `python3 -m unittest discover -s tests -v` valida tudo (8 testes).

## 8. Qualidade bateria

Bateria `tests/test_governanca.py`, 8 testes stdlib, sem rede:

- contagens reais 100/4/3 conferidas por releitura das fatias;
- todo ativo tem owner + steward + fonte + hash_fonte;
- policy 100% decidida (10/10, inclui POL-REA-01/02);
- excecoes plantadas vao ao estado esperado (4/4);
- casos criticos individuais por tipo;
- cobertura com denominador (3/3 global, 1/1 por dominio, completude 1.0);
- reproducao deterministica (2 geracoes = mesmo sha256, via `sys.executable`);
- dashboard existe, contem `<svg>` e contagens 100/4/3.

## 9. Resultados

Contagens e hashes obtidos por execucao real (nunca digitados):

- Dominios: 3/3. Ativos reais: 3/3. Linhas governadas: 107/107 (100 NYC + 4 EIA + 3 Census). Excecoes plantadas: 4.
- Cobertura governanca: 3/3. Classificacao: 3/3. Retencao valida: 3/3. Qualidade >= 0.70: 3/3 (todos 1.0 por completude).
- Por dominio: 1/1 em dom_mobilidade (100 linhas), dom_energia (4 linhas), dom_demografia (3 linhas).
- sha256 dominios.json: `f423644d89f2e6ed85b843b29aeb965ca26c1abe45322695e2b470ffcefd7ba3`
- sha256 ativos.json: `6e71bfef4301688d101bc305f783fface12ed8d1028cf5a69aab5d6ca5f219e9`
- sha256 excecoes_plantadas.json: `0c203e5b5b0b1d2950b6f807799b3801e05cb59821e33f3680c4b1fbc3dd100a`
- sha256 nyc_tlc_sample.csv: `03a2f17912c46f4ce55aedaccbd2ed9cd69c789527d79538142cdc84c253ec96`
- sha256 eia_sample.json: `7bcef05a7e5a53b458265ec8654f5a756de129570988e26edb870c8d0297bc27`
- sha256 census_sample.json: `27843f5cdd5481f7a297ef9f1a95938d99bbd8511727d5484ded539059a64f8a`
- Testes: 8/8 OK via `python3 -m unittest discover -s tests -v` (no PC: `uv run --no-project python -m unittest discover -s tests -v`; teste portatil via `sys.executable`).

## 10. Painel

- `painel/arquitetura.mmd`: flowchart LR validado (sem END, sem parenteses, sem br).
- `painel/gerar_painel.py`: mede cobertura por dominio a partir do codigo (3 ativos, 107 linhas).
- `painel/gerar_dashboard.py`: gera `painel/dashboard.html` (stdlib apenas, SVG inline) com 4 visuais: barras cobertura por dominio, barras qualidade por ativo, linha do tempo retencao, tabela matriz owner/steward. Como abrir: `python3 painel/gerar_dashboard.py` e abrir `painel/dashboard.html` no navegador (duplo clique ou `xdg-open painel/dashboard.html`).
- `painel/gerar_resumo.py`: gera `painel/resumo.md` a partir do codigo.
- `painel/resumo.md` + `painel/dashboard.html`: tabela por dominio + global + hashes, tudo derivado.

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
resultado.json
progresso.log
```

## 12. Reproducao

```bash
python3 scripts/gerar_fixtures.py && python3 painel/gerar_painel.py && python3 painel/gerar_dashboard.py && python3 painel/gerar_resumo.py && python3 -m unittest discover -s tests -v && sha256sum fixtures/*.json fixtures_reais_governados/* fixtures_sinteticas_backup/*.json
```

Um comando, stdlib apenas, deterministico (derivacao por leitura, sem numero digitado).

## 13. Limites honestos

- Owner/steward ficticios; nao usar para decisao real de acesso.
- Sem validacao de download integral NIST/DAMA/TLC/EIA/Census no worker offline; fica com o orquestrador. Paginas HTML marcadas `parcial`.
- Cobertura 3/3 reflete base real fatiada (107 linhas); excecoes sao simuladas separadamente (retencao vencida e qualidade baixa plantadas).
- Mermaid validado por regra local (prefixo + tokens proibidos), nao por renderizador externo.
- `python` puro nao existe no container; usa-se `python3` (testes portateis via `sys.executable`).

## 14. Historico

- 2026-11-30 F1 fundacao: spec + fixtures sinteticas seed 42 + SOURCES + bateria 6 testes + painel md + README 15 secoes (commit `0d4e820`).
- 2026-11-30 F2 catalogo real: sintatico 12 ativos vai para `fixtures_sinteticas_backup/`; real 3 ativos (100/4/3) vira `fixtures/`; spec v2 + policy 10/10 + dashboard HTML+SVG elaborado.
- Proximo: F3 validacao externa de fontes pelo orquestrador no PC.

## 15. Licenca MIT

MIT License, holder Alex (ver `LICENSE`). Uso livre com atribuicao; sem garantia.
