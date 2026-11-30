"""Gera painel/resumo.md a partir do codigo — nunca digitado.

Le fixtures + SOURCES e escreve contagens e hashes reais.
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
    gov = sum(1 for a in ativos if a.get("owner") and a.get("steward"))
    linhas = [
        "# Resumo gerado por codigo — DE-17 F1",
        "",
        f"Data-referencia: {DATA_REF}. Gerado por `painel/gerar_resumo.py`, nunca digitado.",
        "",
        f"Dominios: {len(dominios)}/3. Ativos: {total}/12. Excecoes plantadas: {len(excecoes)}.",
        "",
        "## Cobertura por dominio",
        "",
        "| dominio | ativos | governanca | classificacao | retencao valida | qualidade >= 0.70 |",
        "|---------|--------|------------|---------------|-----------------|-------------------|",
    ]
    for dom in sorted({a["dominio_id"] for a in ativos}):
        sub = [a for a in ativos if a["dominio_id"] == dom]
        n = len(sub)
        g = sum(1 for a in sub if a.get("owner") and a.get("steward"))
        c = sum(1 for a in sub if a.get("classificacao"))
        r = sum(1 for a in sub if (a.get("retencao_ate") or "") >= DATA_REF)
        q = sum(1 for a in sub if float(a.get("qualidade_score", 0)) >= LIMIAR)
        linhas.append(f"| {dom} | {n} | {g}/{n} | {c}/{n} | {r}/{n} | {q}/{n} |")
    linhas += [
        "",
        "## Global",
        "",
        f"Cobertura governanca: {gov}/{total}.",
        "",
        "## Hashes sha256",
        "",
        f"- dominios.json: {sha('dominios.json')}",
        f"- ativos.json: {sha('ativos.json')}",
        f"- excecoes_plantadas.json: {sha('excecoes_plantadas.json')}",
        "",
    ]
    OUT.write_text("\n".join(linhas), encoding="utf-8")
    print(f"resumo escrito: {OUT} ({total} ativos)")


if __name__ == "__main__":
    main()
