"""Bateria de governanca DE-17 F1 — stdlib apenas."""
import hashlib
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
FIX = BASE / "fixtures"
SPEC = BASE / "docs" / "spec" / "governanca.md"
DATA_REF = "2026-11-30"
LIMIAR_QUALIDADE = 0.70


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


class TestGovernanca(unittest.TestCase):
    def test_01_todo_ativo_tem_owner_e_steward(self):
        dados = carregar("ativos.json")
        ativos = dados["ativos"]
        self.assertEqual(len(ativos), 12)
        for a in ativos:
            self.assertTrue(a.get("owner"), f"sem owner: {a['id']}")
            self.assertTrue(a.get("steward"), f"sem steward: {a['id']}")

    def test_02_policy_100_porcento_decidida(self):
        texto = SPEC.read_text(encoding="utf-8")
        linhas = [l for l in texto.splitlines() if l.strip().startswith("| POL-")]
        self.assertGreaterEqual(len(linhas), 8)
        for l in linhas:
            self.assertIn("Decidido", l, f"politica nao decidida: {l}")
        decididas = sum(1 for l in linhas if "Decidido" in l)
        self.assertEqual(decididas, len(linhas))

    def test_03_excecoes_plantadas_van_ao_estado_esperado(self):
        dados = carregar("excecoes_plantadas.json")
        self.assertGreaterEqual(len(dados["excecoes"]), 3)
        for exc in dados["excecoes"]:
            obtido = classificar_estado(exc["ativo"], DATA_REF)
            self.assertEqual(obtido, exc["estado_esperado"], f"falha em {exc['id']}")

    def test_04_casos_criticos_individuais(self):
        dados = carregar("excecoes_plantadas.json")
        por_tipo = {e["tipo"]: e for e in dados["excecoes"]}
        self.assertEqual(classificar_estado(por_tipo["sem-classificacao"]["ativo"]), "excecao_classificacao")
        self.assertEqual(classificar_estado(por_tipo["sem-owner"]["ativo"]), "excecao_governanca")
        self.assertEqual(classificar_estado(por_tipo["retencao-vencida"]["ativo"]), "retencao_vencida")

    def test_05_cobertura_com_denominador(self):
        ativos = carregar("ativos.json")["ativos"]
        total = len(ativos)
        self.assertEqual(total, 12)
        gov = sum(1 for a in ativos if a.get("owner") and a.get("steward"))
        cls = sum(1 for a in ativos if a.get("classificacao"))
        ret = sum(1 for a in ativos if (a.get("retencao_ate") or "") >= DATA_REF)
        qld = sum(1 for a in ativos if float(a.get("qualidade_score", 0)) >= LIMIAR_QUALIDADE)
        for num, nome in ((gov, "governanca"), (cls, "classificacao"), (ret, "retencao"), (qld, "qualidade")):
            self.assertEqual(num, total, f"cobertura {nome}: {num}/{total}")
        # por dominio: 4/4
        for dom in ("dom_vendas", "dom_operacoes", "dom_suprimentos"):
            sub = [a for a in ativos if a["dominio_id"] == dom]
            self.assertEqual(len(sub), 4, f"dominio {dom}")

    def test_06_reproducao_deterministica_mesmo_sha256(self):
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


if __name__ == "__main__":
    unittest.main()
