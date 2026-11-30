# lab-data-governance-stewardship — DE-17 Fundacao F1

## 1. Titulo e badges

![fundacao](https://img.shields.io/badge/fundacao-F1-blue) ![fixtures](https://img.shields.io/badge/fixtures-12_ativos-lightgrey) ![testes](https://img.shields.io/badge/testes-6_passando-green) ![licenca](https://img.shields.io/badge/licenca-MIT-yellow)

Piloto publico DE-17 Governanca e stewardship, fundacao F1: 3 dominios, 12 ativos sinteticos versionados.

## 2. Nota charter DE-17 e disclaimer

Charter: `Alex-Defender/trilhas/esteira-projetos/charters-completos-83.md` §DE-17 (conceito/policy/matriz/fluxos/cobertura). Este repo e a materializacao F1 desse charter.

Disclaimer: organizacao, pessoas, equipes e dados 100% FICTICIOS e sinteticos (seed 42). Sem PII, sem producao, sem rede externa no worker. Referencias NIST/DAMA citadas por conhecimento; downloads ficam com o orquestrador.

## 3. O que e

Esqueleto funcional de governanca: spec de dominios/ativos/politica/fluxos, fixtures versionados deterministicos, bateria stdlib, painel de cobertura e README padrao. Tudo em `/workspace`, Python stdlib apenas, arquivos em KB.

## 4. Para quem e / nao e

Para: estudantes e revisores do piloto DE-17 que precisam de exemplo minimo, auditavel e reproduzivel de stewardship.

Nao e: solucao de producao, MDM, catalogo real, nem tratamento de dados pessoais. Nao conecta em banco, API ou nuvem.

## 5. Arquitetura

```mermaid
flowchart LR
    FIX[Fixtures sinteticos seed 42] --> SPEC[Spec de governanca]
    SPEC --> TESTS[Bateria de testes stdlib]
    FIX --> PAINEL[Medicao de cobertura por dominio]
    PAINEL --> RESUMO[Resumo gerado por codigo]
    TESTS --> SOURCES[SOURCES com hashes]
    SOURCES --> README[README quinze secoes]
```

## 6. Tabela fontes

| fonte | URL | acesso | nota |
|-------|-----|--------|------|
| NIST CSF 2.0 PDF | https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf | 2026-11-30 | Referencia conceitual; `parcial`: sem download no worker offline |
| NIST CSF visao geral | https://www.nist.gov/cyberframework | 2026-11-30 | Pagina HTML; hash nao se aplica; `parcial` |
| DAMA-DMBOK | https://www.damadmbok.org/dmbok-framework | 2026-11-30 | Taxonomia de governanca; `parcial` |
| Fixtures locais | fixtures/*.json | 2026-11-30 | sha256 reais em SOURCES.md |

Detalhes em `SOURCES.md`.

## 7. Como flui

1. `python3 scripts/gerar_fixtures.py` gera 3 dominios + 12 ativos + 4 excecoes com seed 42.
2. `docs/spec/governanca.md` define matriz, politica 8/8 e funcao `classificar_estado` com 5 saidas.
3. Fluxos: aprovacao `solicitado -> em_revisao -> aprovado`; excecao `aberta -> analise -> aprovada/rejeitada`; qualidade `detectado -> triagem -> correcao -> verificado`.
4. `painel/gerar_painel.py` mede cobertura; `painel/gerar_resumo.py` gera `painel/resumo.md`.
5. `python3 -m unittest discover -s tests -v` valida tudo.

## 8. Qualidade bateria

Bateria `tests/test_governanca.py`, 6 testes stdlib, sem rede:

- todo ativo tem owner + steward;
- policy 100% decidida (8/8);
- excecoes plantadas vao ao estado esperado;
- casos criticos individuais;
- cobertura com denominador;
- reproducao deterministica (2 geracoes = mesmo sha256).

## 9. Resultados

Contagens e hashes obtidos por execucao real (nunca digitados):

- Dominios: 3/3. Ativos: 12/12. Excecoes plantadas: 4.
- Cobertura governanca: 12/12. Classificacao: 12/12. Retencao valida: 12/12. Qualidade >= 0.70: 12/12.
- Por dominio: 4/4 em dom_vendas, dom_operacoes, dom_suprimentos.
- sha256 dominios.json: `8051bb86105dbfb1ee723d24952435db13c97254e1463fa00fed978153e948b5`
- sha256 ativos.json: `b0a4b4faf5d25190b921ea9e4f862bd34d6a98f9bf34bef9b58cf6469b362ac9`
- sha256 excecoes_plantadas.json: `c70c724b8c8db59d0fb06aa9e75a0e81389485a11f656d48d15abf2aac91de2c`
- Testes: 6/6 OK via `python3 -m unittest discover -s tests -v` (no PC: `uv run --no-project python -m unittest discover -s tests -v`; teste portatil via `sys.executable`).

## 10. Painel

- `painel/arquitetura.mmd`: flowchart LR validado (sem END, sem parenteses, sem br).
- `painel/gerar_painel.py`: mede cobertura por dominio a partir do codigo.
- `painel/gerar_resumo.py`: gera `painel/resumo.md` a partir do codigo.
- `painel/resumo.md`: tabela por dominio + global + hashes.

## 11. Estrutura

```
docs/spec/governanca.md
fixtures/dominios.json
fixtures/ativos.json
fixtures/excecoes_plantadas.json
scripts/gerar_fixtures.py
tests/test_governanca.py
painel/arquitetura.mmd
painel/gerar_painel.py
painel/gerar_resumo.py
painel/resumo.md
SOURCES.md
README.md
resultado.json
progresso.log
```

## 12. Reproducao

```bash
python3 scripts/gerar_fixtures.py && python3 painel/gerar_painel.py && python3 painel/gerar_resumo.py && python3 -m unittest discover -s tests -v && sha256sum fixtures/*.json
```

Um comando, stdlib apenas, deterministico seed 42.

## 13. Limites honestos

- Dados ficticios; nao usar para decisao real.
- Sem validacao de download NIST/DAMA no worker offline; fica com o orquestrador.
- Cobertura 12/12 reflete base sintetica valida; excecoes sao plantadas separadamente.
- Mermaid validado por regra local (prefixo + tokens proibidos), nao por renderizador externo.
- `python` puro nao existe no container; usa-se `python3`.

## 14. Historico

- 2026-11-30 F1 fundacao: spec + fixtures seed 42 + SOURCES + bateria 6 testes + painel + README 15 secoes.
- Base: esqueleto MIT holder Alex + `.gitignore` + ancora `055e3fd0bef2ff3e7839643f44e1ba56c77e8675`.
- Proximo: F2 validacao externa de fontes pelo orquestrador no PC.

## 15. Licenca MIT

MIT License, holder Alex (ver `LICENSE`). Uso livre com atribuicao; sem garantia.
