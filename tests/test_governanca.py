"""Bateria de governanca DE-17 F2 catalogo real — stdlib apenas."""
import csv
import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
FIX = BASE / "fixtures"
REAIS = BASE / "fixtures_reais_governados"
SPEC = BASE / "docs" / "spec" / "governanca.md"
DASH = BASE / "painel" / "dashboard.html"
DATA_REF = "2026-11-30"
LIMIAR_QUALIDADE = 0.70
CONTAGENS_ESPERADAS = {"atv_nyc_tlc": 100, "atv_eia_eletricidade": 4, "atv_census_populacao": 3}


def classificar_estado(ativo, data_ref=DATA_REF):
    if not ativo.get("owner") or not ativo.get("steward"):
        return "excecao_governanca"
    if not ativo.get("classificacao"):
        return "excecao_classificacao"
    if (ativo.get("retencao_ate") or "") < data_ref:
        return "retencao_vencida"
    try:
        q = float(ativo.get("qualidade_score", 0))
    except (TypeError, ValueError):
        q = 0.0
    if q < LIMIAR_QUALIDADE:
        return "problema_qualidade"
    return "aprovado"


def carregar(nome):
    return json.loads((FIX / nome).read_text(encoding="utf-8"))


class TestGovernancaReal(unittest.TestCase):
    def test_01_contagens_reais_100_4_3(self):
        dominios = carregar("dominios.json")["dominios"]
        ativos = carregar("ativos.json")["ativos"]
        self.assertEqual(len(dominios), 3)
        self.assertEqual(len(ativos), 3)
        por_id = {a["id"]: a for a in ativos}
        self.assertEqual(set(por_id), set(CONTAGENS_ESPERADAS))
        for aid, esperado in CONTAGENS_ESPERADAS.items():
            self.assertEqual(por_id[aid]["linhas_fonte"], esperado, f"contagem {aid}")
        # confere contra os arquivos reais (nunca numero digitado sozinho)
        with open(REAIS / "nyc_tlc_sample.csv", encoding="utf-8", newline="") as f:
            n_nyc = sum(1 for _ in f) - 1
        n_eia = len(json.loads((REAIS / "eia_sample.json").read_text(encoding="utf-8")))
        n_cen = len(json.loads((REAIS / "census_sample.json").read_text(encoding="utf-8")))
        self.assertEqual(por_id["atv_nyc_tlc"]["linhas_fonte"], n_nyc)
        self.assertEqual(por_id["atv_eia_eletricidade"]["linhas_fonte"], n_eia)
        self.assertEqual(por_id["atv_census_populacao"]["linhas_fonte"], n_cen)
        self.assertEqual((n_nyc, n_eia, n_cen), (100, 4, 3))

    def test_02_todo_ativo_tem_owner_e_steward(self):
        ativos = carregar("ativos.json")["ativos"]
        self.assertEqual(len(ativos), 3)
        for a in ativos:
            self.assertTrue(a.get("owner"), f"sem owner: {a['id']}")
            self.assertTrue(a.get("steward"), f"sem steward: {a['id']}")
            self.assertTrue(a.get("fonte_arquivo"), f"sem fonte: {a['id']}")
            self.assertTrue(a.get("hash_fonte"), f"sem hash_fonte: {a['id']}")

    def test_03_policy_10_10_decidida(self):
        texto = SPEC.read_text(encoding="utf-8")
        linhas = [l for l in texto.splitlines() if l.strip().startswith("| POL-")]
        self.assertGreaterEqual(len(linhas), 10)
        for l in linhas:
            self.assertIn("Decidido", l, f"politica nao decidida: {l}")
        decididas = sum(1 for l in linhas if "Decidido" in l)
        self.assertEqual(decididas, len(linhas))
        self.assertIn("POL-REA-01", texto)
        self.assertIn("POL-REA-02", texto)

    def test_04_excecoes_plantadas_van_ao_estado_esperado(self):
        dados = carregar("excecoes_plantadas.json")
        self.assertEqual(len(dados["excecoes"]), 4)
        for exc in dados["excecoes"]:
            obtido = classificar_estado(exc["ativo"], DATA_REF)
            self.assertEqual(obtido, exc["estado_esperado"], f"falha em {exc['id']}")

    def test_05_casos_criticos_individuais(self):
        dados = carregar("excecoes_plantadas.json")
        por_tipo = {e["tipo"]: e for e in dados["excecoes"]}
        self.assertEqual(set(por_tipo), {"sem-classificacao", "sem-owner", "retencao-vencida", "problema-qualidade"})
        self.assertEqual(classificar_estado(por_tipo["sem-classificacao"]["ativo"]), "excecao_classificacao")
        self.assertEqual(classificar_estado(por_tipo["sem-owner"]["ativo"]), "excecao_governanca")
        self.assertEqual(classificar_estado(por_tipo["retencao-vencida"]["ativo"]), "retencao_vencida")
        self.assertEqual(classificar_estado(por_tipo["problema-qualidade"]["ativo"]), "problema_qualidade")

    def test_06_cobertura_com_denominador(self):
        ativos = carregar("ativos.json")["ativos"]
        total = len(ativos)
        self.assertEqual(total, 3)
        gov = sum(1 for a in ativos if a.get("owner") and a.get("steward"))
        cls = sum(1 for a in ativos if a.get("classificacao"))
        ret = sum(1 for a in ativos if (a.get("retencao_ate") or "") >= DATA_REF)
        qld = sum(1 for a in ativos if float(a.get("qualidade_score", 0)) >= LIMIAR_QUALIDADE)
        for num, nome in ((gov, "governanca"), (cls, "classificacao"), (ret, "retencao"), (qld, "qualidade")):
            self.assertEqual(num, total, f"cobertura {nome}: {num}/{total}")
        for dom in ("dom_mobilidade", "dom_energia", "dom_demografia"):
            sub = [a for a in ativos if a["dominio_id"] == dom]
            self.assertEqual(len(sub), 1, f"dominio {dom}")
        # qualidade = completude medida: confere 1.0 via releitura
        with open(REAIS / "nyc_tlc_sample.csv", encoding="utf-8", newline="") as f:
            r = list(csv.DictReader(f))
            comp = sum(1 for row in r for c in r[0].keys() if str(row[c]).strip() != "") / (len(r) * len(r[0]))
        self.assertAlmostEqual(comp, 1.0, places=3)

    def test_07_reproducao_deterministica_mesmo_sha256(self):
        antes = {}
        for nome in ("dominios.json", "ativos.json", "excecoes_plantadas.json"):
            antes[nome] = hashlib.sha256((FIX / nome).read_bytes()).hexdigest()
        r = subprocess.run(
            [sys.executable, "scripts/gerar_fixtures.py"],
            cwd=str(BASE),
            capture_output=True,
            text=True,
            timeout=60,
        )
        self.assertEqual(r.returncode, 0, msg=r.stderr)
        for nome, h0 in antes.items():
            h1 = hashlib.sha256((FIX / nome).read_bytes()).hexdigest()
            self.assertEqual(h1, h0, f"sha mudou: {nome}")

    def test_08_dashboard_existe_com_svg_e_contagens(self):
        self.assertTrue(DASH.exists(), "painel/dashboard.html ausente")
        html = DASH.read_text(encoding="utf-8")
        self.assertIn("<svg", html)
        for token in ("100", "4", "3", "dom_mobilidade", "dom_energia", "dom_demografia"):
            self.assertIn(token, html, f"dashboard sem {token}")


if __name__ == "__main__":
    unittest.main()
