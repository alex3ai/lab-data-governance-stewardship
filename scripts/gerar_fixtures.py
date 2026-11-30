"""Gera fixtures do catalogo REAL DE-17 F2 (compat: mantem nome historico).

DERIVA de fixtures_reais_governados/ via scripts/gerar_catalogo_real.py:
le os 3 arquivos reais, nunca numero digitado.
Uso: python3 scripts/gerar_fixtures.py
"""
import importlib.util
from pathlib import Path

_MOD = Path(__file__).resolve().parent / "gerar_catalogo_real.py"
_spec = importlib.util.spec_from_file_location("gerar_catalogo_real", _MOD)
assert _spec is not None and _spec.loader is not None
gerar_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gerar_mod)
gerar = gerar_mod.gerar


if __name__ == "__main__":
    gerar()
