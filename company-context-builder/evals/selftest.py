#!/usr/bin/env python3
"""Self-test for scripts/context_check.py; core/build.py runs it before packaging."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "context_check.py")
r = subprocess.run([sys.executable, SCRIPT, os.path.join(HERE, "files", "test-optional-sections.md"),
                    "--today", "2026-09-27", "--json"], capture_output=True, text=True, check=True)
d = json.loads(r.stdout)
st = {x["section"]: x for x in d["sections"]}
assert d["limits_days"]["price_list"] == 30, d["limits_days"]
assert st["Ticari şartlar ve madde kütüphanesi"]["status"] == "kapsam dışı"
assert not st["Ticari şartlar ve madde kütüphanesi"]["stale"]
assert st["Firma bilgileri"]["status"] == "kapsam dışı"
assert st["Fiyat listesi"]["stale"] and st["Fiyat listesi"]["status"] == "dolu"
assert st["Gönderim altyapısı"]["optional"] and "Veri sağlayıcılar" not in st
assert d["personal_data_explained"] == ["ayse.demir@deneme.example"]
assert "0532 123 45 67" in d["personal_data_suspects"]
assert d["summary"]["kapsam dışı"] == 2 and d["unknown_sections"] == []
print("context_check self-test OK")
