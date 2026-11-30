"""Gera catalogo real DE-17 F2 a partir das fatias governadas.

Deriva TUDO de fixtures_reais_governados/ (le os 3 arquivos, nunca numero digitado):
contagens, completude -> qualidade_score, hashes de proveniencia.
Sem PII: owner/steward/consumidores seguem FICTICIOS (exercicio);
o que e real sao os ATIVOS governados (datasets publicos anonimizados).
Uso: python3 scripts/gerar_catalogo_real.py
"""

import csv
import hashlib
import json
from pathlib import Path

DATA_REFERENCIA = "2026-11-30"
VERSAO = "2.0.0-f2"

BASE = Path(__file__).resolve().parent.parent
REAIS = BASE / "fixtures_reais_governados"
FIX_DIR = BASE / "fixtures"

DOMINIOS = [
    {
        "id": "dom_demografia",
        "nome": "Demografia",
        "descricao": "Dominio espelho de demografia: populacao e renda mediana por condado, agregado Census anonimizado sem PII.",
        "owner": "Camila Freitas",
        "steward": "Diego Almeida",
    },
    {
        "id": "dom_energia",
        "nome": "Energia Eletrica",
        "descricao": "Dominio espelho de energia eletrica: geracao mensal EIA por combustivel, agregado publico sem PII.",
        "owner": "Paula Nogueira",
        "steward": "Tiago Mendes",
    },
    {
        "id": "dom_mobilidade",
        "nome": "Mobilidade Urbana",
        "descricao": "Dominio espelho de mobilidade urbana: viagens de taxi amarelo NYC TLC, fatia anonimizada sem PII.",
        "owner": "Marina Duarte",
        "steward": "Rafael Teixeira",
    },
]


def sha256_arquivo(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ler_csv_completude(path: Path):
    with path.open(encoding="utf-8", newline="") as f:
        leitor = csv.DictReader(f)
        colunas = list(leitor.fieldnames or [])
        linhas = list(leitor)
    total_celulas = len(linhas) * len(colunas) if linhas and colunas else 0
    faltantes = sum(
        1 for row in linhas for c in colunas if row.get(c) is None or str(row.get(c)).strip() == ""
    )
    completude = (total_celulas - faltantes) / total_celulas if total_celulas else 0.0
    return linhas, colunas, completude


def ler_json_completude(path: Path):
    dados = json.loads(path.read_text(encoding="utf-8"))
    if not dados:
        return dados, [], 0.0
    colunas = sorted({k for row in dados for k in row.keys()})
    total_celulas = len(dados) * len(colunas)
    faltantes = sum(1 for row in dados for c in colunas if row.get(c) in (None, ""))
    completude = (total_celulas - faltantes) / total_celulas if total_celulas else 0.0
    return dados, colunas, completude


def dono_por_dominio(dom_id: str):
    for d in DOMINIOS:
        if d["id"] == dom_id:
            return d["owner"], d["steward"]
    raise KeyError(dom_id)


def gerar():
    nyc_path = REAIS / "nyc_tlc_sample.csv"
    eia_path = REAIS / "eia_sample.json"
    census_path = REAIS / "census_sample.json"
    for p in (nyc_path, eia_path, census_path):
        if not p.exists():
            raise FileNotFoundError(f"fatia real ausente: {p}")

    _, nyc_cols, nyc_comp = ler_csv_completude(nyc_path)
    _, eia_cols, eia_comp = ler_json_completude(eia_path)
    _, cen_cols, cen_comp = ler_json_completude(census_path)

    import json as _json

    n_nyc = sum(1 for _ in open(nyc_path, encoding="utf-8")) - 1
    n_eia = len(_json.loads(eia_path.read_text(encoding="utf-8")))
    n_census = len(_json.loads(census_path.read_text(encoding="utf-8")))

    h_nyc = sha256_arquivo(nyc_path)
    h_eia = sha256_arquivo(eia_path)
    h_census = sha256_arquivo(census_path)

    especs = [
        {
            "id": "atv_nyc_tlc",
            "nome": "viagens_taxi_nyc_2024_01",
            "dominio_id": "dom_mobilidade",
            "consumidor": "Equipe Mobilidade Ficticia",
            "classificacao": "publica",
            "completude": nyc_comp,
            "retencao_ate": "2028-12-31",
            "fonte_arquivo": "fixtures_reais_governados/nyc_tlc_sample.csv",
            "linhas": n_nyc,
            "colunas": nyc_cols,
            "hash_fonte": h_nyc,
        },
        {
            "id": "atv_eia_eletricidade",
            "nome": "geracao_eletricidade_mensal",
            "dominio_id": "dom_energia",
            "consumidor": "Equipe Energia Ficticia",
            "classificacao": "publica",
            "completude": eia_comp,
            "retencao_ate": "2028-06-30",
            "fonte_arquivo": "fixtures_reais_governados/eia_sample.json",
            "linhas": n_eia,
            "colunas": eia_cols,
            "hash_fonte": h_eia,
        },
        {
            "id": "atv_census_populacao",
            "nome": "populacao_renda_condados_ny",
            "dominio_id": "dom_demografia",
            "consumidor": "Equipe Demografia Ficticia",
            "classificacao": "publica",
            "completude": cen_comp,
            "retencao_ate": "2027-12-31",
            "fonte_arquivo": "fixtures_reais_governados/census_sample.json",
            "linhas": n_census,
            "colunas": cen_cols,
            "hash_fonte": h_census,
        },
    ]

    ativos = []
    for e in especs:
        owner, steward = dono_por_dominio(e["dominio_id"])
        ativos.append(
            {
                "id": e["id"],
                "nome": e["nome"],
                "dominio_id": e["dominio_id"],
                "owner": owner,
                "steward": steward,
                "consumidores": [e["consumidor"]],
                "classificacao": e["classificacao"],
                "qualidade_score": round(e["completude"], 3),
                "completude_fonte": round(e["completude"], 4),
                "linhas_fonte": e["linhas"],
                "colunas_fonte": e["colunas"],
                "fonte_arquivo": e["fonte_arquivo"],
                "hash_fonte": e["hash_fonte"],
                "retencao_ate": e["retencao_ate"],
                "versao": VERSAO,
            }
        )
    ativos.sort(key=lambda a: a["id"])
    dominios = sorted(DOMINIOS, key=lambda d: d["id"])

    def clonar_para_excecao(ativo_id, **overrides):
        base = next(a for a in ativos if a["id"] == ativo_id)
        clone = dict(base)
        clone.update(overrides)
        return clone

    excecoes = [
        {
            "id": "exc_01",
            "tipo": "sem-classificacao",
            "descricao": "Fatia real NYC sem classificacao (simulado) deve ir para excecao_classificacao.",
            "ativo": clonar_para_excecao(
                "atv_nyc_tlc",
                id="atv_exc_01",
                nome="viagens_taxi_nyc_sem_classificacao",
                classificacao=None,
            ),
            "estado_esperado": "excecao_classificacao",
        },
        {
            "id": "exc_02",
            "tipo": "sem-owner",
            "descricao": "Fatia real EIA sem owner (simulado) deve ir para excecao_governanca.",
            "ativo": clonar_para_excecao(
                "atv_eia_eletricidade",
                id="atv_exc_02",
                nome="geracao_eletricidade_sem_owner",
                owner=None,
            ),
            "estado_esperado": "excecao_governanca",
        },
        {
            "id": "exc_03",
            "tipo": "retencao-vencida",
            "descricao": "Fatia real Census com retencao vencida simulada deve ir para retencao_vencida.",
            "ativo": clonar_para_excecao(
                "atv_census_populacao",
                id="atv_exc_03",
                nome="populacao_renda_retencao_vencida",
                retencao_ate="2025-06-30",
            ),
            "estado_esperado": "retencao_vencida",
        },
        {
            "id": "exc_04",
            "tipo": "problema-qualidade",
            "descricao": "Fatia real NYC com qualidade baixa simulada deve ir para problema_qualidade.",
            "ativo": clonar_para_excecao(
                "atv_nyc_tlc",
                id="atv_exc_04",
                nome="viagens_taxi_nyc_qualidade_baixa",
                qualidade_score=0.42,
                completude_fonte=0.42,
            ),
            "estado_esperado": "problema_qualidade",
        },
    ]

    meta = {
        "versao": VERSAO,
        "data_referencia": DATA_REFERENCIA,
        "aviso": "Ativos reais governados (datasets publicos anonimizados, sem PII); owner/steward/consumidores seguem FICTICIOS (exercicio).",
        "derivacao": "Derivado por leitura de fixtures_reais_governados/ (contagens/completude/hashes medidos, nunca digitados).",
    }

    FIX_DIR.mkdir(parents=True, exist_ok=True)
    dom_path = FIX_DIR / "dominios.json"
    atv_path = FIX_DIR / "ativos.json"
    exc_path = FIX_DIR / "excecoes_plantadas.json"
    dom_path.write_text(
        json.dumps({"meta": meta, "dominios": dominios}, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    atv_path.write_text(
        json.dumps({"meta": meta, "ativos": ativos}, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    exc_path.write_text(
        json.dumps({"meta": meta, "excecoes": excecoes}, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    for p in (dom_path, atv_path, exc_path):
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        print(f"{h}  {p.name}")


if __name__ == "__main__":
    gerar()
