"""Mede cobertura de governanca real por dominio — stdlib apenas.

Le fixtures/ativos.json derivado das fatias reais (100/4/3 linhas).
Uso: python3 painel/gerar_painel.py
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
ATIVOS_PATH = BASE / "fixtures" / "ativos.json"
DATA_REF = "2026-11-30"
LIMIAR = 0.70


def cobertura(ativos, predicado):
    total = len(ativos)
    ok = sum(1 for a in ativos if predicado(a))
    return ok, total


def main():
    dados = json.loads(ATIVOS_PATH.read_text(encoding="utf-8"))
    ativos = dados["ativos"]
    dominios = sorted({a["dominio_id"] for a in ativos})
    total_linhas = sum(a.get("linhas_fonte", 0) for a in ativos)
    print(f"total_ativos={len(ativos)} total_linhas={total_linhas}")
    for dom in dominios:
        sub = [a for a in ativos if a["dominio_id"] == dom]
        gov_ok, gov_tot = cobertura(sub, lambda a: bool(a.get("owner")) and bool(a.get("steward")))
        cls_ok, _ = cobertura(sub, lambda a: bool(a.get("classificacao")))
        ret_ok, _ = cobertura(sub, lambda a: (a.get("retencao_ate") or "") >= DATA_REF)
        qld_ok, _ = cobertura(sub, lambda a: float(a.get("qualidade_score", 0)) >= LIMIAR)
        linhas = sum(a.get("linhas_fonte", 0) for a in sub)
        print(f"{dom}: ativos={gov_tot} linhas={linhas} governanca={gov_ok}/{gov_tot} classificacao={cls_ok}/{gov_tot} retencao={ret_ok}/{gov_tot} qualidade={qld_ok}/{gov_tot}")
    tot_ok, tot = cobertura(ativos, lambda a: bool(a.get("owner")) and bool(a.get("steward")))
    print(f"cobertura_global_governanca={tot_ok}/{tot}")


if __name__ == "__main__":
    main()
