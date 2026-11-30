# SOURCES — DE-17 F1 Fundacao

Data de acesso: 2026-11-30. Organizacao ficticia, sem PII, sem producao.

## Fixtures locais (sha256 real, gerado por `scripts/gerar_fixtures.py` seed 42)

| arquivo | sha256 | versao |
|---------|--------|--------|
| fixtures/dominios.json | 8051bb86105dbfb1ee723d24952435db13c97254e1463fa00fed978153e948b5 | 1.0.0-f1 |
| fixtures/ativos.json | b0a4b4faf5d25190b921ea9e4f862bd34d6a98f9bf34bef9b58cf6469b362ac9 | 1.0.0-f1 |
| fixtures/excecoes_plantadas.json | c70c724b8c8db59d0fb06aa9e75a0e81389485a11f656d48d15abf2aac91de2c | 1.0.0-f1 |

Reproducao: `python3 scripts/gerar_fixtures.py && sha256sum fixtures/*.json` (no PC sem `python3` no PATH: `uv run --no-project python scripts/gerar_fixtures.py`; determinismo local 2x byte-identico).

## Referencias taxonomicas publicas

| ref | URL exata | acesso | licenca / nota |
|-----|-----------|--------|----------------|
| NIST CSF 2.0 PDF | https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf | 2026-11-30 | Documento publico NIST; uso como referencia conceitual de governanca. Hash local nao se aplica; declaracao `parcial` honesta: arquivo nao baixado neste ambiente offline, validacao de hash fica com o orquestrador no PC. |
| NIST CSF visao geral | https://www.nist.gov/cyberframework | 2026-11-30 (orquestrador: HTTP 200, pagina oficial .gov) | Pagina HTML publica; hash nao se aplica por natureza dinamica. Declaracao `parcial`: URL verificada viva, sem download local. |
| DAMA-DMBOK framework | https://www.damadmbok.org/dmbok-framework | 2026-11-30 (orquestrador: HTTP 200, 11 knowledge areas) | Pagina/framework proprietario DAMA; citada como taxonomia de governanca de dados. Declaracao `parcial`: sem download, sem hash; validacao fica com o orquestrador. |

Nota de honestidade: nenhuma URL acima foi baixada neste worker offline (guardrail: sem rede externa alem do gateway LLM). Downloads e validacoes de hash ficam com o orquestrador no PC.
