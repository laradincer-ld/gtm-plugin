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
assert "0500 000 00 19" in d["personal_data_suspects"]
assert d["summary"]["kapsam dışı"] == 2 and d["unknown_sections"] == []
# English context: English table, phones of any kind, role addresses apart, no false hits on prices or dates
r = subprocess.run([sys.executable, SCRIPT, os.path.join(HERE, "files", "test-en-phones.md"), "--today", "2026-09-27", "--json"],
                   capture_output=True, text=True, check=True)
e = json.loads(r.stdout)
assert e["lang"] == "en", e["lang"]
assert set(e["personal_data_suspects"]) == {"jane.doe@example.com", "+44 20 7946 0958", "+44 7700 900123", "0212 555 01 23"}, e["personal_data_suspects"]
assert e["role_addresses"] == ["bid@example.com", "sales-uk@example.com"], e["role_addresses"]
assert any(x["section"] == "Discounts and approvals" and x["status"] == "yok" for x in e["sections"])
t = subprocess.run([sys.executable, SCRIPT, os.path.join(HERE, "files", "test-en-phones.md"), "--today", "2026-09-27"],
                   capture_output=True, text=True, check=True).stdout
assert t.startswith("| Section | Status") and "| missing |" in t and "Role addresses" in t and "Bölüm" not in t
print("context_check self-test OK")

# one question ID given to two different questions is caught; a bare reference is not
r = subprocess.run([sys.executable, SCRIPT, os.path.join(HERE, "files", "test-question-ids.md"),
                    "--today", "2026-09-27", "--json"], capture_output=True, text=True, check=True)
q = json.loads(r.stdout)
assert [x["id"] for x in q["duplicate_question_ids"]] == ["S14"], q["duplicate_question_ids"]
assert len(q["duplicate_question_ids"][0]["questions"]) == 2
r = subprocess.run([sys.executable, SCRIPT, os.path.join(HERE, "files", "test-question-ids.md"),
                    "--today", "2026-09-27"], capture_output=True, text=True, check=True)
assert "Aynı soru kimliği farklı sorularda" in r.stdout and "S14:" in r.stdout, r.stdout
# a section where only some rows are new is as old as its oldest rows
import tempfile
with tempfile.TemporaryDirectory() as td:
    for text, want, partly in (("_Son güncelleme: 2027-10-04 (yalnızca yaz satırı; diğer satırlar 2027-01-04) · Kaynak: notlar_", "2027-01-04", "2027-10-04"),
                               ("_Son güncelleme: 2027-10-04 · Kaynak: notlar_", "2027-10-04", None)):
        fp = os.path.join(td, "c.md")
        open(fp, "w", encoding="utf-8").write("# company-context.md · Deneme\n\n## Rakipler\n" + text + "\n- Rakip: Örnek. (kaynak: notlar)\n")
        r = subprocess.run([sys.executable, SCRIPT, fp, "--today", "2027-10-04", "--json"], capture_output=True, text=True, check=True)
        row = next(x for x in json.loads(r.stdout)["sections"] if x["section"] == "Rakipler")
        assert (row["updated"], row["partly_updated"]) == (want, partly), row
