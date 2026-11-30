"""Gera fixtures sinteticos versionados da fundacao DE-17 F1.

Deterministico: seed fixo 42, chaves ordenadas, indent 2.
Sem PII: todos os nomes sao ficticios.
Uso: python3 scripts/gerar_fixtures.py
"""
import hashlib
import json
import random
from datetime import date
from pathlib import Path

SEED = 42
DATA_REFERENCIA = "2026-11-30"
VERSAO = "1.0.0-f1"

BASE = Path(__file__).resolve().parent.parent
FIX_DIR = BASE / "fixtures"

DOMINIOS = [
    {
        "id": "dom_operacoes",
        "nome": "Operacoes Ficticias",
        "descricao": "Dominio ficticio de operacoes: pedidos, entregas e SLA logistico.",
        "owner": "Paula Nogueira",
        "steward": "Tiago Mendes",
    },
    {
        "id": "dom_suprimentos",
        "nome": "Suprimentos Ficticios",
        "descricao": "Dominio ficticio de suprimentos: fornecedores, contratos e estoque.",
        "owner": "Camila Freitas",
        "steward": "Diego Almeida",
    },
    {
        "id": "dom_vendas",
        "nome": "Vendas Ficticias",
        "descricao": "Dominio ficticio de vendas: funil, pedidos e metas por canal.",
        "owner": "Marina Duarte",
        "steward": "Rafael Teixeira",
    },
]

NOMES_ATIVOS = [
    ("atv_01", "funil_conversao_mensal", "dom_vendas", "Equipe Canais Ficticia"),
    ("atv_02", "pedidos_por_canal_2024", "dom_vendas", "Equipe Planejamento Ficticia"),
    ("atv_03", "metas_trimestrais_vendas", "dom_vendas", "Equipe Financas Ficticia"),
    ("atv_04", "devolucoes_por_motivo", "dom_vendas", "Equipe Suporte Ficticio"),
    ("atv_05", "pedidos_entrega_sla", "dom_operacoes", "Equipe Logistica Ficticia"),
    ("atv_06", "roteiros_distribuicao", "dom_operacoes", "Equipe Transporte Ficticia"),
    ("atv_07", "incidentes_operacionais", "dom_operacoes", "Equipe Qualidade Ficticia"),
    ("atv_08", "capacidade_armazens", "dom_operacoes", "Equipe Armazem Ficticio"),
    ("atv_09", "cadastro_fornecedores", "dom_suprimentos", "Equipe Compras Ficticia"),
    ("atv_10", "contratos_fornecimento", "dom_suprimentos", "Equipe Juridico Ficticio"),
    ("atv_11", "estoque_materiais", "dom_suprimentos", "Equipe Estoque Ficticia"),
    ("atv_12", "avaliacao_fornecedores", "dom_suprimentos", "Equipe Auditoria Ficticia"),
]

CLASSIFICACOES = ["publica", "interna", "restrita", "confidencial"]
RETENCOES = ["2027-06-30", "2027-12-31", "2028-06-30", "2028-12-31"]


def dono_por_dominio(dom_id):
    for d in DOMINIOS:
        if d["id"] == dom_id:
            return d["owner"], d["steward"]
    raise KeyError(dom_id)


def gerar():
    rng = random.Random(SEED)
    ativos = []
    for i, (aid, nome, dom_id, consumidor) in enumerate(NOMES_ATIVOS):
        owner, steward = dono_por_dominio(dom_id)
        classificacao = CLASSIFICACOES[(i + rng.randint(0, 3)) % len(CLASSIFICACOES)]
        qualidade = round(0.75 + rng.random() * 0.23, 3)
        if qualidade > 0.98:
            qualidade = 0.98
        ativos.append(
            {
                "id": aid,
                "nome": nome,
                "dominio_id": dom_id,
                "owner": owner,
                "steward": steward,
                "consumidores": [consumidor],
                "classificacao": classificacao,
                "qualidade_score": qualidade,
                "retencao_ate": RETENCOES[i % len(RETENCOES)],
                "versao": VERSAO,
            }
        )
    ativos.sort(key=lambda a: a["id"])
    dominios = sorted(DOMINIOS, key=lambda d: d["id"])

    excecoes = [
        {
            "id": "exc_01",
            "tipo": "sem-classificacao",
            "descricao": "Ativo ficticio sem classificacao deve ir para excecao_classificacao.",
            "ativo": {
                "id": "atv_exc_01",
                "nome": "ativo_sem_classificacao",
                "dominio_id": "dom_vendas",
                "owner": "Marina Duarte",
                "steward": "Rafael Teixeira",
                "consumidores": ["Equipe Canais Ficticia"],
                "classificacao": None,
                "qualidade_score": 0.85,
                "retencao_ate": "2027-12-31",
            },
            "estado_esperado": "excecao_classificacao",
        },
        {
            "id": "exc_02",
            "tipo": "sem-owner",
            "descricao": "Ativo ficticio sem owner deve ir para excecao_governanca.",
            "ativo": {
                "id": "atv_exc_02",
                "nome": "ativo_sem_owner",
                "dominio_id": "dom_operacoes",
                "owner": None,
                "steward": "Tiago Mendes",
                "consumidores": ["Equipe Logistica Ficticia"],
                "classificacao": "interna",
                "qualidade_score": 0.88,
                "retencao_ate": "2027-12-31",
            },
            "estado_esperado": "excecao_governanca",
        },
        {
            "id": "exc_03",
            "tipo": "retencao-vencida",
            "descricao": "Ativo ficticio com retencao vencida deve ir para retencao_vencida.",
            "ativo": {
                "id": "atv_exc_03",
                "nome": "ativo_retencao_vencida",
                "dominio_id": "dom_suprimentos",
                "owner": "Camila Freitas",
                "steward": "Diego Almeida",
                "consumidores": ["Equipe Compras Ficticia"],
                "classificacao": "restrita",
                "qualidade_score": 0.9,
                "retencao_ate": "2025-06-30",
            },
            "estado_esperado": "retencao_vencida",
        },
        {
            "id": "exc_04",
            "tipo": "problema-qualidade",
            "descricao": "Ativo ficticio com qualidade baixa deve ir para problema_qualidade.",
            "ativo": {
                "id": "atv_exc_04",
                "nome": "ativo_qualidade_baixa",
                "dominio_id": "dom_vendas",
                "owner": "Marina Duarte",
                "steward": "Rafael Teixeira",
                "consumidores": ["Equipe Canais Ficticia"],
                "classificacao": "interna",
                "qualidade_score": 0.42,
                "retencao_ate": "2027-12-31",
            },
            "estado_esperado": "problema_qualidade",
        },
    ]

    meta = {
        "seed": SEED,
        "versao": VERSAO,
        "data_referencia": DATA_REFERENCIA,
        "aviso": "Dados 100% sinteticos e ficticios, sem PII, sem producao.",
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
