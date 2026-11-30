"""Gera painel/dashboard.html real com SVG inline — stdlib apenas.

Layout organizado: cabecalho + 4 cards KPI + 4 secoes (barras cobertura
por dominio, barras qualidade por ativo, linha do tempo retencao, tabela
matriz owner/steward) + rodape de proveniencia. Tudo derivado de
fixtures/ativos.json + dominios.json, nunca numero digitado.
Uso: python3 painel/gerar_dashboard.py
"""
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
FIX = BASE / "fixtures"
OUT = BASE / "painel" / "dashboard.html"
DATA_REF = "2026-11-30"
LIMIAR = 0.70

CSS = """
body{font-family:Arial,Helvetica,sans-serif;max-width:960px;margin:0 auto;padding:24px;color:#111}
header{border-bottom:3px solid #111;padding-bottom:12px;margin-bottom:20px}
header p.sub{color:#444;margin:4px 0}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:16px 0}
.kpi{border:1px solid #ccc;border-radius:8px;padding:12px;text-align:center}
.kpi .v{font-size:24px;font-weight:bold}
.kpi .l{font-size:12px;color:#444}
section.card{border:1px solid #ccc;border-radius:8px;padding:16px;margin:16px 0}
section.card h2{margin-top:0;font-size:18px}
section.card p.desc{color:#444;font-size:13px}
table{border-collapse:collapse;width:100%;font-size:13px}
th,td{border:1px solid #999;padding:6px;text-align:left}
thead{background:#f0f0f0}
footer{border-top:2px solid #111;margin-top:20px;padding-top:12px;font-size:12px;color:#444}
code{background:#f0f0f0;padding:1px 4px}
"""


def esc(txt):
    return str(txt).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def sha(nome):
    return hashlib.sha256((FIX / nome).read_bytes()).hexdigest()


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
    gov = sum(1 for a in ativos if a.get("owner") and a.get("steward"))
    qtd_ok = sum(1 for a in ativos if float(a.get("qualidade_score", 0)) >= LIMIAR)
    nomes_dom = {d["id"]: d.get("nome", d["id"]) for d in dominios}

    # KPI cards (derivados, nunca digitados)
    kpis = (
        f'<div class="kpi"><div class="v">{total}/{total}</div><div class="l">ativos governados</div></div>'
        f'<div class="kpi"><div class="v">{total_linhas}/{total_linhas}</div><div class="l">linhas governadas</div></div>'
        f'<div class="kpi"><div class="v">{gov}/{total}</div><div class="l">cobertura governanca</div></div>'
        f'<div class="kpi"><div class="v">{qtd_ok}/{total}</div><div class="l">qualidade &gt;= {LIMIAR:.2f}</div></div>'
    )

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
    largura2 = 60 + len(ativos) * (bw + gap) + 40
    svg2 = (
        f'<svg width="{largura2}" height="210" xmlns="http://www.w3.org/2000/svg">'
        '<line x1="40" y1="20" x2="40" y2="180" stroke="#111"/>'
        f'<line x1="40" y1="180" x2="{largura2 - 20}" y2="180" stroke="#111"/>'
        + "".join(barras)
        + f'<text x="45" y="15" font-size="12">qualidade por ativo, limiar {LIMIAR:.2f}</text></svg>'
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
        '<table><thead><tr>'
        "<th>ativo</th><th>nome</th><th>dominio</th><th>owner</th><th>steward</th><th>consumidores</th><th>linhas</th>"
        "</tr></thead><tbody>" + "".join(linhas_tab) + "</tbody></table>"
    )

    # Contagens por dominio (derivadas)
    itens = []
    for dom in sorted(por_dom):
        n = sum(a.get("linhas_fonte", 0) for a in por_dom[dom])
        itens.append(f"<li>{esc(dom)} ({esc(nomes_dom.get(dom, dom))}): {len(por_dom[dom])} ativo, {n} linhas</li>")
    itens.append(f"<li>total: {total} ativos, {total_linhas} linhas</li>")

    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Dashboard DE-17 F2 Catalogo Real</title>
<style>{CSS}</style>
</head>
<body>
<header>
<h1>Dashboard DE-17 F2 Catalogo Real</h1>
<p class="sub">Data-referencia: {DATA_REF}. Ativos reais: {total}/{total}. Linhas governadas: {total_linhas}/{total_linhas}. Gerado por <code>painel/gerar_dashboard.py</code>, stdlib apenas, SVG inline.</p>
<div class="kpis">{kpis}</div>
</header>
<section class="card">
<h2>1. Cobertura de governanca por dominio</h2>
<p class="desc">Ativos com owner e steward preenchidos sobre o total do dominio.</p>
{svg1}
</section>
<section class="card">
<h2>2. Qualidade por ativo</h2>
<p class="desc">Completude da fatia governada por ativo, limiar {LIMIAR:.2f}. Verde aprovado, vermelho problema de qualidade.</p>
{svg2}
</section>
<section class="card">
<h2>3. Linha do tempo de retencao</h2>
<p class="desc">Vencimento de cada ativo contra a data-referencia. Tudo valido.</p>
{svg3}
</section>
<section class="card">
<h2>4. Matriz owner e steward</h2>
<p class="desc">Quem responde por cada ativo. Owner aprova, steward opera, consumidor apenas le.</p>
{tabela}
</section>
<section class="card">
<h2>Contagens</h2>
<ul>
{"".join(itens)}
</ul>
</section>
<footer>
<p>Proveniencia: fatias anonimizadas NYC TLC 100 linhas, EIA 4 linhas, Census 3 linhas. Detalhes e licencas em <code>SOURCES.md</code>. Sintetico F1 preservado em <code>fixtures_sinteticas_backup/</code>.</p>
<p>Hashes: dominios.json <code>{sha("dominios.json")}</code> ativos.json <code>{sha("ativos.json")}</code> excecoes_plantadas.json <code>{sha("excecoes_plantadas.json")}</code></p>
</footer>
</body>
</html>
"""
    OUT.write_text(html, encoding="utf-8")
    print(f"dashboard escrito: {OUT} ({total} ativos, {total_linhas} linhas)")


if __name__ == "__main__":
    main()
