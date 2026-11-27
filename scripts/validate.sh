#!/usr/bin/env bash
# Structural validation: manifests agree, SKILL.md frontmatter parses and obeys
# the Agent Skills limits, links resolve, shipped text is English only.
# Needs bash and python3 (standard library only). Run: bash scripts/validate.sh
set -uo pipefail
cd "$(dirname "$0")/.."

python3 - <<'PYEOF'
import json, pathlib, re, sys

fail = 0
def ok(m):  print(f"  PASS  {m}")
def bad(m):
    global fail
    fail = 1
    print(f"  FAIL  {m}")
def check(cond, m):
    ok(m) if cond else bad(m)

root = pathlib.Path(".")
SKILL_NAME = "spacing-ladder"
skill_dir = root / "skills" / SKILL_NAME

print("== manifests ==")
manifests = [".claude-plugin/plugin.json", ".claude-plugin/marketplace.json",
             ".codex-plugin/plugin.json", ".cursor-plugin/plugin.json", "gemini-extension.json"]
data = {}
for m in manifests:
    p = root / m
    if not p.is_file():
        bad(f"{m} exists"); continue
    try:
        data[m] = json.loads(p.read_text(encoding="utf-8")); ok(f"{m} is valid JSON")
    except Exception as e:
        bad(f"{m} is valid JSON ({e})")

versions = {}
for m, d in data.items():
    v = d.get("version") or d.get("metadata", {}).get("version")
    if v: versions[m] = v
check(len(set(versions.values())) == 1 and len(versions) == len(manifests),
      f"all manifest versions identical {sorted(set(versions.values()))}")
names = {m: d.get("name") for m, d in data.items()}
check(set(names.values()) == {SKILL_NAME}, "all manifest names equal the skill name")
mk = data.get(".claude-plugin/marketplace.json", {})
check(all(pl.get("name") == SKILL_NAME and pl.get("source") == "./" for pl in mk.get("plugins", [])) and mk.get("plugins"),
      "marketplace plugin entry has matching name and source ./")
check(bool(mk.get("owner", {}).get("name")), "marketplace has owner.name")
descs = {d.get("description") for m, d in data.items() if m != ".claude-plugin/marketplace.json"}
check(len(descs) == 1, "plugin descriptions identical across manifests")

print("== skill ==")
skill = skill_dir / "SKILL.md"
check(skill.is_file(), f"{skill} exists")
text = skill.read_text(encoding="utf-8")
m = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
check(bool(m), "SKILL.md has frontmatter")
fm = {}
if m:
    cur = None
    for line in m.group(1).split("\n"):
        k = re.match(r"^([a-z-]+):\s*(.*)$", line)
        if k and not line.startswith(" "):
            fm[k.group(1)] = k.group(2).strip(); cur = k.group(1)
name, desc = fm.get("name", ""), fm.get("description", "")
check(name == SKILL_NAME == skill_dir.name, "name matches directory and plugin name")
check(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) is not None and len(name) <= 64, "name format (a-z, 0-9, single hyphens, <= 64)")
check("claude" not in name and "anthropic" not in name, "name has no reserved words")
check(1 <= len(desc) <= 1024, f"description is {len(desc)} chars (limit 1024)")
check(len(desc.encode("utf-8")) <= 1024, f"description is {len(desc.encode('utf-8'))} UTF-8 bytes (limit 1024)")
check(not re.search(r"[<>]", desc), "description has no angle brackets")
check(": " not in desc and " #" not in desc, "description is a valid plain YAML scalar (no colon-space, no space-hash)")
check(not desc.startswith(('"', "'")) or desc.endswith(desc[0]), "description quoting balanced")
lines = text.count("\n") + 1
check(lines < 500, f"SKILL.md is {lines} lines (< 500)")
sv = re.search(r'^\s+version:\s*"?([\w.\-]+)"?\s*$', m.group(1), re.M) if m else None
check(bool(sv) and sv.group(1) in set(versions.values()), "SKILL.md metadata.version equals manifest version")

print("== links ==")
for target in re.findall(r"`((?:assets|references)/[^`\s]+)`", text):
    check((skill_dir / target).exists(), f"SKILL.md references {target}")
for img in ["01-product-card", "02-icon-list-card", "03-form", "04-typography", "05-header", "06-page-rhythm"]:
    check((skill_dir / "assets/examples" / f"{img}.png").is_file(), f"example image {img}.png")
    check(f"{img}.png" in (skill_dir / "references/examples.md").read_text(encoding="utf-8"), f"{img}.png is walked through in examples.md")

print("== text hygiene ==")
CYR = re.compile("[" + chr(0x400) + "-" + chr(0x4FF) + "]")
cyr = []
for p in list(root.rglob("*")):
    if ".git" in p.parts or not p.is_file(): continue
    if p.suffix.lower() in {".png", ".jpg", ".gif"}: continue
    try: t = p.read_text(encoding="utf-8")
    except Exception: continue
    if CYR.search(t): cyr.append(str(p))
check(not cyr, "no Cyrillic text in the repository" + (f" ({cyr})" if cyr else ""))
LOCAL = re.compile(r"/Users/|/private/tmp|scratchpad|@gmail\.com")
loc = []
for p in list(root.rglob("*")):
    if ".git" in p.parts or not p.is_file() or p.suffix.lower() in {".png", ".jpg", ".gif"}: continue
    if p.name == "validate.sh": continue
    try:
        if LOCAL.search(p.read_text(encoding="utf-8")): loc.append(str(p))
    except Exception: pass
check(not loc, "no local paths or personal emails in the repository" + (f" ({loc})" if loc else ""))
ph = []
for p in [skill, root / "README.md"]:
    if p.is_file() and re.search(r"\b(TBD|TODO|FIXME)\b", p.read_text(encoding="utf-8")): ph.append(str(p))
check(not ph, "no placeholder markers in shipped text")

print("== docs and evals ==")
md_files = ["README.md", "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md", "evals/README.md", "examples/README.md"]
for f in md_files:
    p = root / f
    if not p.is_file():
        bad(f"{f} exists"); continue
    body = p.read_text(encoding="utf-8")
    broken = []
    for m in re.finditer(r'(?:\]\(|src="|href=")([^)"#\s]+)', body):
        link = m.group(1)
        if re.match(r"[a-z]+:", link) or link.startswith("#"):
            continue
        if not (p.parent / link).exists():
            broken.append(link)
    check(not broken, f"{f}: relative links and images resolve" + (f" (broken: {broken})" if broken else ""))
for f in ["docs/media/spacing-ladder-explainer.gif", "docs/media/spacing-ladder-explainer.mp4"]:
    check((root / f).is_file(), f"{f} exists")
    if (root / f).is_file():
        check((root / f).stat().st_size < 15 * 1024 * 1024, f"{f} is under 15 MB")
for case in sorted((root / "evals").iterdir()):
    if not case.is_dir():
        continue
    ok_case = all((case / n).is_file() for n in ["case.yaml", "prompt.md", "place-files.sh"]) \
        and any((case / "graders").glob("*.md")) and any((case / "files").glob("*.png"))
    check(ok_case, f"eval case {case.name} has case.yaml, prompt.md, place-files.sh, graders and files")
    if (case / "case.yaml").is_file():
        check(f"name: {case.name}" in (case / "case.yaml").read_text(encoding="utf-8"), f"eval case {case.name}: name matches folder")
    if (case / "prompt.md").is_file():
        names = re.search(r"Input files: (.+)", (case / "prompt.md").read_text(encoding="utf-8"))
        have = {q.name for q in (case / "files").glob("*")}
        check(bool(names) and all(n.strip() in have for n in names.group(1).split(",")), f"eval case {case.name}: prompt lists existing input files")
for ex in sorted((root / "examples").iterdir()):
    if ex.is_dir():
        check((ex / "report.md").is_file() and any(ex.glob("*.png")), f"example {ex.name} has a report and a screenshot")

print()
print("ALL CHECKS PASSED" if not fail else "SOME CHECKS FAILED")
sys.exit(fail)
PYEOF
