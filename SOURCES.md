# SOURCES — DE-17 F2 Catalogo Real

Data de acesso: 2026-11-30. Ativos reais anonimizados sem PII; owner/steward/consumidores seguem FICTICIOS (exercicio).

## Fatias reais governadas (sha256 medido localmente)

| arquivo | sha256 | linhas | versao |
|---------|--------|--------|--------|
| fixtures_reais_governados/nyc_tlc_sample.csv | 03a2f17912c46f4ce55aedaccbd2ed9cd69c789527d79538142cdc84c253ec96 | 100 + cabecalho | 2.0.0-f2 |
| fixtures_reais_governados/eia_sample.json | 7bcef05a7e5a53b458265ec8654f5a756de129570988e26edb870c8d0297bc27 | 4 | 2.0.0-f2 |
| fixtures_reais_governados/census_sample.json | 27843f5cdd5481f7a297ef9f1a95938d99bbd8511727d5484ded539059a64f8a | 3 | 2.0.0-f2 |

Reproducao: `sha256sum fixtures_reais_governados/*` (byte-identico aos hashes acima, copiados do orquestrador DE-06).

## Catalogo real derivado (sha256 gerado por codigo)

| arquivo | sha256 | versao |
|---------|--------|--------|
| fixtures/dominios.json | f423644d89f2e6ed85b843b29aeb965ca26c1abe45322695e2b470ffcefd7ba3 | 2.0.0-f2 |
| fixtures/ativos.json | 6e71bfef4301688d101bc305f783fface12ed8d1028cf5a69aab5d6ca5f219e9 | 2.0.0-f2 |
| fixtures/excecoes_plantadas.json | 0c203e5b5b0b1d2950b6f807799b3801e05cb59821e33f3680c4b1fbc3dd100a | 2.0.0-f2 |

Reproducao: `python3 scripts/gerar_fixtures.py && sha256sum fixtures/*.json` (deterministico: 2 geracoes = mesmo sha256; teste portatil via `sys.executable`).

## Backup sintetico F1 (preservado, somente leitura historica)

| arquivo | sha256 | versao |
|---------|--------|--------|
| fixtures_sinteticas_backup/dominios.json | 8051bb86105dbfb1ee723d24952435db13c97254e1463fa00fed978153e948b5 | 1.0.0-f1 |
| fixtures_sinteticas_backup/ativos.json | b0a4b4faf5d25190b921ea9e4f862bd34d6a98f9bf34bef9b58cf6469b362ac9 | 1.0.0-f1 |
| fixtures_sinteticas_backup/excecoes_plantadas.json | c70c724b8c8db59d0fb06aa9e75a0e81389485a11f656d48d15abf2aac91de2c | 1.0.0-f1 |

## Proveniencia completa (URLs + licenca)

| fonte | URL exata | acesso | licenca / nota |
|-------|-----------|--------|----------------|
| NYC TLC trip record data (origem da fatia 100 linhas yellow_tripdata_2024-01) | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page ; parquet https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet (espelho AWS ODR registry.opendata.aws) | 2026-11-30 | Dados operacionais anonimizados NYC TLC, dominio publico municipal; fatia sem PII. Pagina HTML de indice: declaracao `parcial` honesta (conteudo dinamico, hash nao se aplica); parquet integral nao baixado neste worker offline. |
| EIA eletricidade (origem das 4 linhas COL/NG Jan/Fev 2024, Table 1.1) | https://www.eia.gov/electricity/data/browser/ ; bulk https://www.eia.gov/totalenergy/data/monthly/ (table_1_01.xlsx) | 2026-11-30 | Dominio publico federal 17 U.S.C. §105 (U.S. Energy Information Administration). Sem chave (bulk estatico). |
| Census populacao/renda (origem das 3 linhas de condados NY) | https://www.census.gov/programs-surveys/popest.html (popest2023) ; https://www.census.gov/data/datasets/time-series/demo/saipe/model-tables.html (SAIPE2023) ; https://www.census.gov/geographies/reference-files/2024/geo/gazetteer-files.html (gazetteer2024) | 2026-11-30 | Dominio publico federal 17 U.S.C. §105 (U.S. Census Bureau). Agregados sem PII. |
| NIST CSF 2.0 PDF (referencia taxonomica) | https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf | 2026-11-30 | Documento publico NIST; uso conceitual. Declaracao `parcial` honesta: arquivo nao baixado neste worker offline, validacao de hash fica com o orquestrador no PC. |
| NIST CSF visao geral | https://www.nist.gov/cyberframework | 2026-11-30 (orquestrador: HTTP 200, pagina oficial .gov) | Pagina HTML publica; hash nao se aplica por natureza dinamica. Declaracao `parcial`: URL viva, sem download local. |
| DAMA-DMBOK framework | https://www.damadmbok.org/dmbok-framework | 2026-11-30 (orquestrador: HTTP 200, 11 knowledge areas) | Framework proprietario DAMA; citada como taxonomia. Declaracao `parcial`: sem download, sem hash. |

Nota de honestidade: nenhuma URL acima foi baixada neste worker offline (guardrail: sem rede externa alem do gateway LLM). Fatias reais ja estavam em `/workspace` (copiadas pelo orquestrador do DE-06, byte-identicas). Downloads e validacoes de hash integral ficam com o orquestrador no PC. Portfolio `lab-lakehouse-medallion/SOURCES.md` contem a proveniencia primaria DE-06 das mesmas fatias.
