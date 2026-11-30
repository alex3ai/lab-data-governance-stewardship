"""Gera painel/resumo.md real a partir do codigo — nunca digitado.

Le fixtures + calcula contagens e hashes reais.
Uso: python3 painel/gerar_resumo.py
"""
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
FIX = BASE / "fixtures"
OUT = BASE / "painel" / "resumo.md"
DATA_REF = "2026-11-30"
LIMIAR = 0.70


def sha(nome):
    return hashlib.sha256((FIX / nome).read_bytes()).hexdigest()


def main():
    dominios = json.loads((FIX / "dominios.json").read_text(encoding="utf-8"))["dominios"]
    ativos = json.loads((FIX / "ativos.json").read_text(encoding="utf-8"))["ativos"]
    excecoes = json.loads((FIX / "excecoes_plantadas.json").read_text(encoding="utf-8"))["excecoes"]
    total = len(ativos)
    total_linhas = sum(a.get("linhas_fonte", 0) for a in ativos)
    gov = sum(1 for a in ativos if a.get("owner") and a.get("steward"))
    linhas = [
        "# Resumo gerado por codigo — DE-17 F2 Catalogo Real",
        "",
        f"Data-referencia: {DATA_REF}. Gerado por `painel/gerar_resumo.py`, nunca digitado.",
        "",
        f"Dominios: {len(dominios)}/3. Ativos reais: {total}/3. Linhas governadas: {total_linhas}/107. Excecoes plantadas: {len(excecoes)}.",
        "",
        "## Cobertura por dominio",
        "",
        "| dominio | ativos | linhas | governanca | classificacao | retencao valida | qualidade >= 0.70 |",
        "|---------|--------|-------|------------|---------------|-----------------|-------------------|",
    ]
    for dom in sorted({a["dominio_id"] for a in ativos}):
        sub = [a for a in ativos if a["dominio_id"] == dom]
        n = len(sub)
        ln = sum(a.get("linhas_fonte", 0) for a in sub)
        g = sum(1 for a in sub if a.get("owner") and a.get("steward"))
        c = sum(1 for a in sub if a.get("classificacao"))
        r = sum(1 for a in sub if (a.get("retencao_ate") or "") >= DATA_REF)
        q = sum(1 for a in sub if float(a.get("qualidade_score", 0)) >= LIMIAR)
        linhas.append(f"| {dom} | {n} | {ln} | {g}/{n} | {c}/{n} | {r}/{n} | {q}/{n} |")
    linhas += [
        "",
        "## Ativos reais",
        "",
        "| ativo | dominio | linhas_fonte | qualidade | retencao_ate | fonte |",
        "|-------|---------|---------------|-----------|--------------|-------|",
    ]
    for a in sorted(ativos, key=lambda x: x["id"]):
        linhas.append(
            f"| {a['id']} | {a['dominio_id']} | {a.get('linhas_fonte')} | {a.get('qualidade_score')} | {a.get('retencao_ate')} | {a.get('fonte_arquivo')} |"
        )
    linhas += [
        "",
        "## Global",
        "",
        f"Cobertura governanca: {gov}/{total}. Linhas governadas: {total_linhas}/107.",
        "",
        "## Hashes sha256",
        "",
        f"- dominios.json: {sha('dominios.json')}",
        f"- ativos.json: {sha('ativos.json')}",
        f"- excecoes_plantadas.json: {sha('excecoes_plantadas.json')}",
        "",
    ]
    OUT.write_text("\n".join(linhas), encoding="utf-8")
    print(f"resumo escrito: {OUT} ({total} ativos, {total_linhas} linhas)")


if __name__ == "__main__":
    main()
