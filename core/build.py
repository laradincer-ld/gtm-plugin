#!/usr/bin/env python3
"""Build the plugin family from the source folders.

  python3 core/build.py            check, sync and package every plugin in core/plugins.json
  python3 core/build.py --check    only check; change nothing

For each plugin in core/plugins.json it:
  1. copies each listed skill's SKILL.md, references/ and scripts/ from its source folder (never evals/),
  2. puts the canonical core/company-context.template.md into every skill's references/, and core/writing-voice.md
     (shared scripts in SHARED_SCRIPTS are copied the same way from the skill that owns them)
     into the references/ of every skill that writes for buyers (all but company-context-builder),
  3. checks the plugin description (at most 500 characters) and every skill description (at most 980, below the
     1,024 limit on purpose, no angle brackets), that each skill's name matches its folder, and that the shared block
     "How context lines are read" is present and worded the same in every skill that reads the context,
  4. searches the plugin for words listed in core/forbidden.txt (employer names, internal file names; that file is
     never packaged and can stay outside the repository) and for e-mail addresses and mobile numbers that are not
     fictional (.example domains and role mailboxes are allowed),
  5. runs each skill's evals/selftest.py if it has one,
  6. writes plugin.json with the version and description from plugins.json, runs `claude plugin validate` when the
     CLI is present, zips the plugin to out/<name>.plugin and each skill to out/skills/<skill>.skill (for accounts
     where single skills are installed instead of the plugin),
  7. writes .claude-plugin/marketplace.json at the repository root, so the repository itself is a plugin marketplace:
     claude plugin marketplace add <owner>/<repo>, then claude plugin install <plugin>@lara-gtm.
     The built plugin/<name>/skills/ folder is committed for this; --check fails if it is older than the sources.
It stops at the first failed check, so nothing is packaged with a problem.
"""
import json, os, re, shutil, subprocess, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE = os.path.join(ROOT, "core")
TEMPLATE = os.path.join(CORE, "company-context.template.md")
VOICE = os.path.join(CORE, "writing-voice.md")
MARKETPLACE = "lara-gtm"
DESC_LIMIT = 980
SHARED_HEAD = "**How context lines are read** (the same in every gtm skill):"
SHARED_EXEMPT = {"company-context-builder"}
# one script (or reference), several skills: the source lives in the first skill and the build copies it into the others
SHARED_SCRIPTS = {"qbr-ebr-builder/scripts/qbr_metrics.py": ["value-ledger", "renewal-negotiation"],
                  "proposal-builder/scripts/price_engine.py": ["deal-desk"],
                  "joint-business-plan/scripts/plan_check.py": ["campaign-builder", "abm-account-play", "reply-handler", "cold-call-kit", "outreach-analytics", "deliverability-guard", "capacity-math", "bdr-coaching", "enablement-kit", "event-playbook", "escalation-handler"],
                  "automation-spec/scripts/spec.py": ["event-playbook"],
                  "outreach-analytics/scripts/outreach.py": ["deliverability-guard"],
                  "roleplay-sparring/references/rubric.md": ["bdr-coaching"]}  # it writes the context rather than reading it for buyer-facing work


LENGTH_HEAD = "**Length** (the same in every gtm skill):"  # in every skill, no exemption


def shared_block(text, head=SHARED_HEAD):
    """A shared rule block: the heading line and the bullets that follow it."""
    i = text.find(head)
    if i < 0:
        return None
    out = []
    for line in text[i:].split("\n")[1:]:
        if not line.startswith("- "):
            break
        out.append(line)
    return "\n".join(out)


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def frontmatter(path):
    text = open(path, encoding="utf8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        fail(f"{path}: no frontmatter")
    fields = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        fields[k.strip()] = v.strip()
    return fields


def forbidden_words():
    p = os.path.join(CORE, "forbidden.txt")
    if not os.path.exists(p):
        return []
    return [w.strip() for w in open(p, encoding="utf8") if w.strip() and not w.startswith("#")]


def check_skill(skill_dir, name):
    fm = frontmatter(os.path.join(skill_dir, "SKILL.md"))
    if fm.get("name") != name:
        fail(f"{name}: frontmatter name is {fm.get('name')!r}")
    d = fm.get("description", "")
    if not d:
        fail(f"{name}: empty description")
    if len(d) > DESC_LIMIT:
        fail(f"{name}: description is {len(d)} characters (limit {DESC_LIMIT}, kept below 1,024 so one added word cannot break loading)")
    if "<" in d or ">" in d:
        fail(f"{name}: description contains an angle bracket")
    words = len(open(os.path.join(skill_dir, "SKILL.md"), encoding="utf8").read().split())
    note = "  (over 3,000 words: move detail to references/)" if words > 3000 else ""
    print(f"  {name}: description {len(d)} chars, SKILL.md {words} words{note}")


def scan(folder, words):
    hits = []
    pat = re.compile("|".join(re.escape(w) for w in words), re.I) if words else None
    for base, _, files in os.walk(folder):
        for f in files:
            p = os.path.join(base, f)
            if pat is None or f.endswith((".docx", ".pptx", ".pdf", ".png", ".zip")):
                continue
            try:
                text = open(p, encoding="utf8").read()
            except UnicodeDecodeError:
                continue
            for m in pat.finditer(text):
                hits.append(f"{os.path.relpath(p, folder)}: {m.group(0)}")
    return hits


ROLE = {"info", "sales", "satis", "destek", "support", "partner", "partners", "privacy", "kvkk", "dpo", "satis-destek"}
MAIL = re.compile(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)")
PHONE = re.compile(r"(?:\+90[\s-]?|\b0)5\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}\b")


def contact_data(folder):
    hits = []
    for base, dirs, files in os.walk(folder):
        dirs[:] = [d for d in dirs if d != "evals"]
        for f in files:
            p = os.path.join(base, f)
            try:
                text = open(p, encoding="utf8").read()
            except UnicodeDecodeError:
                continue
            for m in MAIL.finditer(text):
                local = m.group(0).split("@")[0].lower()
                if not m.group(1).endswith("example") and local not in ROLE:
                    hits.append(f"{os.path.relpath(p, folder)}: {m.group(0)}")
            for m in PHONE.finditer(text):
                hits.append(f"{os.path.relpath(p, folder)}: {m.group(0)}")
    return hits


def zip_dir(src, out, prefix=""):
    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for base, dirs, files in os.walk(src):
            dirs[:] = [d for d in dirs if d not in ("setup", "__pycache__", "evals")]
            for f in files:
                if f == ".DS_Store" or f.endswith(".pyc"):
                    continue
                p = os.path.join(base, f)
                z.write(p, os.path.join(prefix, os.path.relpath(p, src)))


def stale_copies(src, dst):
    """Files that differ between a skill's source (SKILL.md, references/, scripts/) and its built copy."""
    diffs = []
    def files(base):
        out = {}
        if not os.path.isdir(base):
            return out
        for b, dirs, fs in os.walk(base):
            dirs[:] = [d for d in dirs if d not in ("__pycache__",)]
            for f in fs:
                if f.endswith(".pyc") or f == ".DS_Store":
                    continue
                p = os.path.join(b, f)
                out[os.path.relpath(p, base)] = open(p, "rb").read()
        return out
    want = {}
    if os.path.exists(os.path.join(src, "SKILL.md")):
        want["SKILL.md"] = open(os.path.join(src, "SKILL.md"), "rb").read()
    for sub in ("references", "scripts"):
        for k, v in files(os.path.join(src, sub)).items():
            want[os.path.join(sub, k)] = v
    have = files(dst)
    for k in sorted(set(want) | set(have)):
        if want.get(k) != have.get(k):
            diffs.append(k)
    return diffs


def build(check_only):
    plugins = json.load(open(os.path.join(CORE, "plugins.json"), encoding="utf8"))
    words = forbidden_words()
    template = open(TEMPLATE, encoding="utf8").read()
    voice = open(VOICE, encoding="utf8").read()
    os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
    for pname, spec in plugins.items():
        print(f"{pname} {spec['version']}")
        if len(spec["description"]) > 500:
            fail(f"{pname}: plugin description is {len(spec['description'])} characters (limit 500)")
        pdir = os.path.join(ROOT, "plugin", pname)
        for skill in spec["skills"]:
            src = os.path.join(ROOT, skill)
            if not os.path.exists(os.path.join(src, "SKILL.md")):
                fail(f"{skill}: no source folder with SKILL.md")
            check_skill(src, skill)
            if skill not in SHARED_EXEMPT:
                blk = shared_block(open(os.path.join(src, "SKILL.md"), encoding="utf8").read())
                if blk is None:
                    fail(f"{skill}: the shared block \"How context lines are read\" is missing")
                first = next((x for x in spec["skills"] if x not in SHARED_EXEMPT), None)
                ref = shared_block(open(os.path.join(ROOT, first, "SKILL.md"), encoding="utf8").read())
                if blk != ref:
                    fail(f"{skill}: the shared block differs from {first}'s; keep one wording in every skill")
            lblk = shared_block(open(os.path.join(src, "SKILL.md"), encoding="utf8").read(), LENGTH_HEAD)
            lref = shared_block(open(os.path.join(ROOT, spec["skills"][0], "SKILL.md"), encoding="utf8").read(), LENGTH_HEAD)
            if lblk is None:
                fail(f"{skill}: the shared block \"Length\" is missing")
            if lblk != lref:
                fail(f"{skill}: the Length block differs from {spec['skills'][0]}'s; keep one wording in every skill")
            copy = os.path.join(src, "references", "company-context.template.md")
            if os.path.exists(copy) and open(copy, encoding="utf8").read() != template:
                if check_only:
                    fail(f"{skill}: template copy differs from core (run without --check to sync)")
                shutil.copy(TEMPLATE, copy)
                print(f"  {skill}: template copy synced")
            for script, users in SHARED_SCRIPTS.items():
                if skill in users:
                    master = os.path.join(ROOT, script)
                    scopy = os.path.join(src, *script.split("/")[1:])
                    if not os.path.exists(scopy) or open(scopy, encoding="utf8").read() != open(master, encoding="utf8").read():
                        if check_only:
                            fail(f"{skill}: {os.path.relpath(scopy, src)} missing or differs from {script} (run without --check to sync)")
                        os.makedirs(os.path.dirname(scopy), exist_ok=True)
                        shutil.copy(master, scopy)
                        print(f"  {skill}: {os.path.basename(script)} synced")
            if skill not in SHARED_EXEMPT:  # skills that write for buyers carry the shared writing-voice guide
                vcopy = os.path.join(src, "references", "writing-voice.md")
                if not os.path.exists(vcopy) or open(vcopy, encoding="utf8").read() != voice:
                    if check_only:
                        fail(f"{skill}: writing-voice.md missing or differs from core (run without --check to sync)")
                    os.makedirs(os.path.dirname(vcopy), exist_ok=True)
                    shutil.copy(VOICE, vcopy)
                    print(f"  {skill}: writing-voice.md synced")
        hits = [h for s in spec["skills"] for h in scan(os.path.join(ROOT, s), words)
                if not h.startswith("evals")]
        if hits:
            fail("forbidden words found:\n  " + "\n  ".join(hits))
        hits = [h for s in spec["skills"] for h in contact_data(os.path.join(ROOT, s))]
        if hits:
            fail("contact data found (use role addresses or .example domains):\n  " + "\n  ".join(hits))
        for skill in spec["skills"]:
            test = os.path.join(ROOT, skill, "evals", "selftest.py")
            if os.path.exists(test):
                r = subprocess.run([sys.executable, test], capture_output=True, text=True)
                if r.returncode != 0:
                    fail(f"{skill}: self-test failed\n{r.stdout}{r.stderr}")
                print(f"  {skill}: {r.stdout.strip()}")
        if check_only:
            for skill in spec["skills"]:
                d = stale_copies(os.path.join(ROOT, skill), os.path.join(pdir, "skills", skill))
                if d:
                    fail(f"{skill}: built copy in plugin/{pname}/skills is out of date ({', '.join(d[:3])}); run core/build.py")
            continue
        sdir = os.path.join(pdir, "skills")
        if os.path.exists(sdir):
            shutil.rmtree(sdir)
        for skill in spec["skills"]:
            src, dst = os.path.join(ROOT, skill), os.path.join(sdir, skill)
            os.makedirs(dst)
            shutil.copy(os.path.join(src, "SKILL.md"), dst)
            for sub in ("references", "scripts"):
                if os.path.isdir(os.path.join(src, sub)):
                    shutil.copytree(os.path.join(src, sub), os.path.join(dst, sub),
                                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
        manifest_dir = os.path.join(pdir, ".claude-plugin")
        os.makedirs(manifest_dir, exist_ok=True)
        mpath = os.path.join(manifest_dir, "plugin.json")
        manifest = json.load(open(mpath, encoding="utf8")) if os.path.exists(mpath) else {"name": pname}
        manifest.update({"name": pname, "version": spec["version"], "description": spec["description"]})
        manifest.setdefault("author", {"name": spec.get("author", "")})
        json.dump(manifest, open(mpath, "w", encoding="utf8"), ensure_ascii=False, indent=2)
        if shutil.which("claude"):
            r = subprocess.run(["claude", "plugin", "validate", mpath], capture_output=True, text=True)
            if r.returncode != 0:
                fail(f"{pname}: validation failed\n{r.stdout}{r.stderr}")
        out = os.path.join(ROOT, "out", f"{pname}.plugin")
        zip_dir(pdir, out)
        os.makedirs(os.path.join(ROOT, "out", "skills"), exist_ok=True)
        for skill in spec["skills"]:
            zip_dir(os.path.join(sdir, skill), os.path.join(ROOT, "out", "skills", f"{skill}.skill"), prefix=skill)
        print(f"  packaged {os.path.relpath(out, ROOT)} and {len(spec['skills'])} .skill files in out/skills/")
    if not check_only:
        first = next(iter(plugins.values()))
        market = {
            "name": MARKETPLACE,
            "owner": {"name": first.get("author", "")},
            "metadata": {"description": "Lara's portable go-to-market plugins."},
            "plugins": [{"name": n, "source": f"./plugin/{n}", "description": s["description"], "version": s["version"]}
                        for n, s in plugins.items()],
        }
        mdir = os.path.join(ROOT, ".claude-plugin")
        os.makedirs(mdir, exist_ok=True)
        json.dump(market, open(os.path.join(mdir, "marketplace.json"), "w", encoding="utf8"), ensure_ascii=False, indent=2)
        print(f"  wrote .claude-plugin/marketplace.json ({MARKETPLACE})")
    print("OK")


if __name__ == "__main__":
    build("--check" in sys.argv)
