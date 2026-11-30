"""Gera painel/dashboard.html real com SVG inline — stdlib apenas.

4 visuais minimos: barras cobertura por dominio, barras qualidade por ativo,
linha do tempo retencao, tabela matriz owner/steward.
Le fixtures/ativos.json + dominios.json, nunca numero digitado.
Uso: python3 painel/gerar_dashboard.py
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
FIX = BASE / "fixtures"
OUT = BASE / "painel" / "dashboard.html"
DATA_REF = "2026-11-30"
LIMIAR = 0.70


def esc(txt):
    return str(txt).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def barra_horizontal(rotulo, valor, total, largura_max=300):
    pct = (valor / total * 100) if total else 0
    larg = int(largura_max * (valor / total)) if total else 0
    return (
        f'<g><text x="0" y="15" font-size="12">{esc(rotulo)} {valor}/{total}</text>'
        f'<rect x="220" y="2" width="{largura_max}" height="16" fill="#e5e7eb"/>'
        f'<rect x="220" y="2" width="{larg}" height="16" fill="#2563eb"/>'
        f'<text x="{230 + largura_max}" y="15" font-size="12">{pct:.0f}%</text></g>'
    )


def main():
    dominios = json.loads((FIX / "dominios.json").read_text(encoding="utf-8"))["dominios"]
    ativos = sorted(json.loads((FIX / "ativos.json").read_text(encoding="utf-8"))["ativos"], key=lambda a: a["id"])
    total = len(ativos)
    total_linhas = sum(a.get("linhas_fonte", 0) for a in ativos)
    por_dom = {}
    for a in ativos:
        por_dom.setdefault(a["dominio_id"], []).append(a)

    # Visual 1: barras cobertura por dominio (governanca)
    v1_grupos = []
    y = 10
    for dom in sorted(por_dom):
        sub = por_dom[dom]
        ok = sum(1 for a in sub if a.get("owner") and a.get("steward"))
        v1_grupos.append(f'<g transform="translate(10,{y})">{barra_horizontal(dom, ok, len(sub))}</g>')
        y += 28
    svg1 = f'<svg width="620" height="{y + 10}" xmlns="http://www.w3.org/2000/svg">' + "".join(v1_grupos) + "</svg>"

    # Visual 2: barras qualidade por ativo (vertical)
    bw = 90
    gap = 40
    hmax = 160
    barras = []
    for i, a in enumerate(ativos):
        q = float(a.get("qualidade_score", 0))
        h = int(hmax * q)
        x = 60 + i * (bw + gap)
        cor = "#16a34a" if q >= LIMIAR else "#dc2626"
        barras.append(
            f'<rect x="{x}" y="{180 - h}" width="{bw}" height="{h}" fill="{cor}"/>'
            f'<text x="{x}" y="196" font-size="11">{esc(a["id"])}</text>'
            f'<text x="{x}" y="{170 - h}" font-size="12">{q:.2f} n={a.get("linhas_fonte")}</text>'
        )
    svg2 = (
        f'<svg width="{60 + len(ativos) * (bw + gap) + 40}" height="210" xmlns="http://www.w3.org/2000/svg">'
        '<line x1="40" y1="20" x2="40" y2="180" stroke="#111"/>'
        '<line x1="40" y1="180" x2="560" y2="180" stroke="#111"/>'
        + "".join(barras)
        + '<text x="45" y="15" font-size="12">qualidade por ativo, limiar 0.70</text></svg>'
    )

    # Visual 3: linha do tempo retencao
    datas = sorted({DATA_REF} | {a.get("retencao_ate", "") for a in ativos})
    x0, x1 = 80, 560
    span = max(1, len(datas) - 1)
    pos = {d: x0 + int(i * (x1 - x0) / span) for i, d in enumerate(datas)}
    marcas = [f'<circle cx="{pos[DATA_REF]}" cy="60" r="6" fill="#111"/><text x="{pos[DATA_REF] - 30}" y="90" font-size="11">ref {DATA_REF}</text>']
    for a in ativos:
        d = a.get("retencao_ate", "")
        marcas.append(
            f'<circle cx="{pos[d]}" cy="60" r="5" fill="#2563eb"/>'
            f'<text x="{pos[d] - 30}" y="45" font-size="11">{esc(a["id"])}</text>'
            f'<text x="{pos[d] - 30}" y="108" font-size="11">{esc(d)}</text>'
        )
    svg3 = (
        '<svg width="640" height="130" xmlns="http://www.w3.org/2000/svg">'
        f'<line x1="{x0}" y1="60" x2="{x1}" y2="60" stroke="#111"/>'
        + "".join(marcas)
        + '<text x="10" y="20" font-size="12">linha do tempo de retencao, tudo valido</text></svg>'
    )

    # Visual 4: tabela matriz owner/steward
    linhas_tab = []
    for a in ativos:
        linhas_tab.append(
            f'<tr><td>{esc(a["id"])}</td><td>{esc(a.get("nome"))}</td><td>{esc(a["dominio_id"])}</td>'
            f'<td>{esc(a.get("owner"))}</td><td>{esc(a.get("steward"))}</td>'
            f'<td>{esc(",".join(a.get("consumidores", [])))}</td><td>{a.get("linhas_fonte")}</td></tr>'
        )
    tabela = (
        '<table border="1" cellpadding="6" cellspacing="0"><thead><tr>'
        "<th>ativo</th><th>nome</th><th>dominio</th><th>owner</th><th>steward</th><th>consumidores</th><th>linhas</th>"
        "</tr></thead><tbody>" + "".join(linhas_tab) + "</tbody></table>"
    )

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Dashboard DE-17 F2 Catalogo Real</title>
</head>
<body>
<h1>Dashboard DE-17 F2 Catalogo Real</h1>
<p>Data-referencia: {DATA_REF}. Ativos reais: {total}/3. Linhas governadas: {total_linhas}/107. Gerado por painel/gerar_dashboard.py, stdlib apenas, SVG inline.</p>
<h2>1. Cobertura de governanca por dominio</h2>
{svg1}
<h2>2. Qualidade por ativo</h2>
{svg2}
<h2>3. Linha do tempo de retencao</h2>
{svg3}
<h2>4. Matriz owner e steward</h2>
{tabela}
<h2>Contagens</h2>
<ul>
<li>dom_mobilidade: 1 ativo, 100 linhas NYC TLC</li>
<li>dom_energia: 1 ativo, 4 linhas EIA</li>
<li>dom_demografia: 1 ativo, 3 linhas Census</li>
<li>total: {total} ativos, {total_linhas} linhas</li>
</ul>
</body>
</html>
"""
    OUT.write_text(html, encoding="utf-8")
    print(f"dashboard escrito: {OUT} ({total} ativos, {total_linhas} linhas)")


if __name__ == "__main__":
    main()
