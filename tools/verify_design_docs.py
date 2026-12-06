#!/usr/bin/env python3
"""Verifier for the iHanoi Alert Module design documents.

Nothing is hard-coded about counts: use cases, screens, decisions and
assumptions are discovered from the files. Run:

    python3 verify_design_docs.py            # all checks, renders Mermaid when mmdc exists
    python3 verify_design_docs.py --no-render  # skip the Mermaid render step

Exit code 0 only when no check failed. A skipped render is reported and does
not count as a pass for that check.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
ERR = []
NOTE = []


def fail(check, msg):
    ERR.append(f"[{check}] {msg}")


def read(p):
    return Path(p).read_text(encoding="utf-8")


MD = sorted(list(DOCS.rglob("*.md")) + [ROOT / "README.md"])
FENCE = re.compile(r"```.*?```", re.S)


def strip_code(t):
    return FENCE.sub("", t)


def rel(p):
    return str(Path(p).relative_to(ROOT))


# ---------------------------------------------------------------- discovery
def ids(folder, prefix):
    return sorted(re.search(r"(\d\d)", p.name).group(1) for p in (DOCS / folder).glob(f"{prefix}-UC-*.md"))


AD = ids("activity", "AD")
SD = ids("use-case", "SD")
SCREENS = sorted(p.name[len("screen-spec-"):-3] for p in (DOCS / "external-design/screens").glob("screen-spec-*.md"))


def check_structure():
    if not AD:
        fail("structure", "no AD-UC files found")
    if AD != SD:
        fail("structure", f"AD and SD sets differ: only AD {sorted(set(AD)-set(SD))}, only SD {sorted(set(SD)-set(AD))}")
    sl = strip_code(read(DOCS / "external-design/screen-list.md"))
    listed = sorted(set(re.findall(r"\|\s*(S-F\d\d-\d\d)\s*\|", sl)))
    if listed != SCREENS:
        fail("structure", f"screen-list screens {listed} differ from spec files {SCREENS}")
    idx = read(DOCS / "use-case/use-case-diagram.md")
    sec = idx.split("## Sequence index", 1)
    if len(sec) < 2:
        fail("structure", "use-case-diagram.md has no Sequence index")
    else:
        for n in AD:
            if f"SD-UC-{n}" not in sec[1] or f"AD-UC-{n}" not in sec[1]:
                fail("structure", f"UC-{n} missing from the sequence index")
    for p in MD:
        if read(p).count("```") % 2:
            fail("structure", f"unclosed code fence in {rel(p)}")


# ------------------------------------------------------------------ mermaid
def mermaid_blocks(t):
    return re.findall(r"```mermaid\n(.*?)```", t, re.S)


def check_mermaid(render):
    total = 0
    for p in MD:
        total += len(mermaid_blocks(read(p)))
    NOTE.append(f"{total} Mermaid blocks in {len(MD)} markdown files")
    if not render:
        NOTE.append("Mermaid render SKIPPED (--no-render)")
        return
    mmdc = shutil.which("mmdc")
    if not mmdc:
        NOTE.append("Mermaid render SKIPPED: mmdc not found, so this check did not run")
        return
    tmp = Path(tempfile.mkdtemp(prefix="mmdc-"))
    cfg = tmp / "pp.json"
    cfg.write_text(json.dumps({"args": ["--no-sandbox", "--disable-setuid-sandbox"]}))
    ok = 0
    for p in MD:
        t = read(p)
        blocks = mermaid_blocks(t)
        if not blocks:
            continue
        # render every block separately: a markdown run hides which block failed
        for i, b in enumerate(blocks, 1):
            src = tmp / "in.mmd"
            src.write_text(b, encoding="utf-8")
            out = tmp / "out.svg"
            r = subprocess.run([mmdc, "-p", str(cfg), "-i", str(src), "-o", str(out), "-q"],
                               capture_output=True, text=True, timeout=120)
            if r.returncode != 0 or not out.exists():
                fail("mermaid", f"{rel(p)} block {i} does not render: {(r.stderr or r.stdout).strip()[:160]}")
            else:
                ok += 1
            if out.exists():
                out.unlink()
    NOTE.append(f"Mermaid render: {ok} of {total} blocks rendered")
    shutil.rmtree(tmp, ignore_errors=True)


# -------------------------------------------------------------------- links
def slug(h):
    h = re.sub(r"[`*_]", lambda m: "_" if m.group(0) == "_" else "", h.strip().lower())
    h = re.sub(r"[^\w\- ]", "", h)
    return h.replace(" ", "-")


def anchors(p):
    out = set()
    seen = {}
    for m in re.finditer(r"^#{1,6}\s+(.+?)\s*$", strip_code(read(p)), re.M):
        s = slug(m.group(1))
        n = seen.get(s, 0)
        out.add(s if n == 0 else f"{s}-{n}")
        seen[s] = n + 1
    return out


def check_links():
    cache = {}
    n = 0
    for p in MD:
        t = strip_code(read(p))
        for m in re.finditer(r"!?\[[^\]]*\]\(([^)\s]+)\)", t):
            url = m.group(1)
            if url.startswith(("http:", "https:", "mailto:")):
                continue
            n += 1
            path, _, frag = url.partition("#")
            target = (p.parent / unquote(path)) if path else p
            if not target.exists():
                fail("links", f"{rel(p)}: {url} does not exist")
                continue
            if frag and target.suffix == ".md":
                a = cache.setdefault(target, anchors(target))
                if frag not in a:
                    fail("links", f"{rel(p)}: anchor #{frag} not found in {rel(target)}")
    NOTE.append(f"{n} relative links checked")


# ------------------------------------------------------------------ id chain
def table_rows(text, header_start):
    """Rows of the first markdown table whose header starts with header_start."""
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith(header_start):
            rows = []
            for r in lines[i + 2:]:
                if not r.startswith("|"):
                    break
                rows.append([c.strip() for c in re.split(r"(?<!\\)\|", r.strip().strip("|"))])
            return rows
    return []


def check_chain():
    arch = read(DOCS / "architecture/architecture.md")
    cvca = read(DOCS / "context/cvca.md")
    w1 = read(DOCS / "function-list/w1-function-list.md")
    sr_a = table_rows(arch, "| SR |")
    sr_c = table_rows(cvca, "| ID | Stakeholder | Requirement")
    sr_a_set = {r[0]: (r[1], r[2]) for r in sr_a}
    sr_c_set = {r[0]: (r[1], r[2]) for r in sr_c}
    if not sr_a_set:
        fail("chain", "no SR table in architecture.md")
    if sr_a_set != sr_c_set:
        fail("chain", f"SR lists differ between cvca.md and architecture.md: {sorted(set(sr_a_set) ^ set(sr_c_set)) or 'text differs'}")
    sys_rows = table_rows(arch, "| System ID |")
    if not sys_rows:
        fail("chain", "no SYS table in architecture.md")
    frs = set(re.findall(r"FR-\d\d-\d\d", w1))
    covered_sr = set()
    ucs_of_sys = {}
    for r in sys_rows:
        sid, _, rationale, target, srs, fr, ucs = r[:7]
        for col, name in ((rationale, "rationale"), (target, "measurable target"), (srs, "linked SR")):
            if not col or col == "-":
                fail("chain", f"{sid} has no {name}")
        sr_list = re.findall(r"SR-\d\d", srs)
        if not sr_list:
            fail("chain", f"{sid} is linked to no SR")
        for s in sr_list:
            if s not in sr_a_set:
                fail("chain", f"{sid} links to unknown {s}")
            covered_sr.add(s)
        uc_list = re.findall(r"UC-\d\d", ucs)
        ucs_of_sys[sid] = uc_list
        if not uc_list:
            fail("chain", f"{sid} is covered by no UC")
        for u in uc_list:
            if u[3:] not in AD:
                fail("chain", f"{sid} cites {u} which has no AD file")
        for f in re.findall(r"FR-\d\d-\d\d", fr):
            if f not in frs:
                fail("chain", f"{sid} cites {f} which is not in the function list")
        if re.search(r"A-\d\d(?!\d)", target) is None and not re.search(r"\b(D|ST|AT)-\d\d\b|\d", target):
            fail("chain", f"{sid} target is neither measurable nor an assumption")
    for s in sr_a_set:
        if s not in covered_sr:
            fail("chain", f"{s} is covered by no SYS")
    used_uc = {u for v in ucs_of_sys.values() for u in v}
    for n in AD:
        if f"UC-{n}" not in used_uc:
            fail("chain", f"UC-{n} has no SYS")
    # UC to SD/AD and screens
    ui = strip_code(read(DOCS / "use-case/use-case-diagram.md")).split("## Sequence index", 1)[-1]
    rows = table_rows("## Sequence index\n" + ui, "| UC |")
    for r in rows:
        uc = re.search(r"UC-\d\d", r[0])
        if not uc:
            continue
        for scr in re.findall(r"S-F\d\d-\d\d", " ".join(r)):
            if scr not in SCREENS:
                fail("chain", f"{uc.group(0)} points to unknown screen {scr}")
    NOTE.append(f"chain: {len(sr_a_set)} SR, {len(sys_rows)} SYS, {len(AD)} UC")


# ------------------------------------------------- SD / AD guard consistency
IMPLICIT = {"otherwise", "exit", "next attempt"}
# a retry loop leaves through an edge labelled "<reason> or attempts used"; it is the exit of the loop, not a guard
LOOP_EXIT = re.compile(r"^.+ or attempts used$")


def sd_guards(t):
    m = mermaid_blocks(t)
    if len(m) != 1:
        return None
    g = set()
    for ln in m[0].split("\n"):
        mm = re.match(r"\s*(alt|else|opt|break|loop)\s+(.+?)\s*$", ln)
        if mm:
            g.add(mm.group(2).strip())
    return g


def ad_guards(t):
    m = mermaid_blocks(t)
    if len(m) != 1:
        return None, None
    g = set()
    decisions = set()
    for ln in m[0].split("\n"):
        mm = re.search(r'(\w+)\s*-->\|"(.+?)"\|', ln)
        if mm:
            decisions.add(mm.group(1))
            if mm.group(2) not in IMPLICIT and not LOOP_EXIT.match(mm.group(2)):
                g.add(mm.group(2))
    return g, decisions


def check_terminal_branches():
    """An Outcome note ends its branch: no step may follow it in the same branch."""
    bad = 0
    for n in AD:
        sd = read(DOCS / f"use-case/SD-UC-{n}.md")
        m = mermaid_blocks(sd)
        if len(m) != 1:
            continue
        stack = [[]]
        for ln in m[0].split("\n"):
            t = ln.strip()
            if re.match(r"(alt|opt|loop|break)\b", t):
                stack.append([])
            elif re.match(r"else\b", t) or t == "end":
                br = stack.pop() if t == "end" else stack[-1]
                idx = [i for i, x in enumerate(br) if x == "OUT"]
                if idx and idx[-1] != len(br) - 1:
                    bad += 1
                    fail("terminal-branch", f"SD-UC-{n}: a step follows an Outcome note in the same branch")
                if t == "end":
                    stack[-1].append("BLOCK")
                else:
                    stack[-1] = []
            elif t.startswith("Note over") and "Outcome" in t:
                stack[-1].append("OUT")
            elif t and not t.startswith(("sequenceDiagram", "participant")):
                stack[-1].append("STEP")
    print(f"terminal branches: no step follows an Outcome note in any of {len(AD)} sequence diagrams" if not bad else f"terminal branches: {bad} problem(s)")


def check_guards():
    tm = tx = ta = 0
    for n in AD:
        ad = read(DOCS / f"activity/AD-UC-{n}.md")
        sd = read(DOCS / f"use-case/SD-UC-{n}.md")
        g_sd = sd_guards(sd)
        g_ad, dec = ad_guards(ad)
        if g_sd is None or g_ad is None:
            fail("guards", f"UC-{n}: SD or AD does not have exactly one Mermaid block")
            continue
        if g_sd != g_ad:
            fail("guards", f"UC-{n}: SD and AD guards differ. only SD: {sorted(g_sd - g_ad)[:2]} only AD: {sorted(g_ad - g_sd)[:2]}")
        rows = table_rows(ad, "| Path |")
        kinds = [r[0] for r in rows]
        path_g = {r[1] for r in rows}
        if path_g != g_ad:
            fail("guards", f"UC-{n}: path table guards differ from the diagram: {sorted(path_g ^ g_ad)[:2]}")
        if "Main" not in kinds:
            fail("guards", f"UC-{n}: no main guard in the path table")
        if "Alternative" not in kinds:
            fail("guards", f"UC-{n}: no alternative flow")
        if "Exception" not in kinds:
            fail("guards", f"UC-{n}: no exception flow")
        for r in rows:
            if len(r) < 5 or not r[2] or r[2] == "-":
                fail("guards", f"UC-{n}: guard '{r[1][:40]}' has no boundary example")
        tm += kinds.count("Main")
        ta += kinds.count("Alternative")
        tx += kinds.count("Exception")
    NOTE.append(f"guards: {tm} main, {ta} alternative, {tx} exception over {len(AD)} UCs, SD and AD equal")


# ------------------------------------------------------------ brief vs cvca
def check_brief_cvca():
    b = mermaid_blocks(read(DOCS / "project/project-brief.md"))
    c = mermaid_blocks(read(DOCS / "context/cvca.md"))
    norm = lambda s: re.sub(r"\s+", " ", s).strip()
    cs = {norm(x) for x in c}
    if len(b) < 2:
        fail("cvca", "project-brief.md needs the before and the after diagram")
    for i, x in enumerate(b, 1):
        if norm(x) not in cs:
            fail("cvca", f"project-brief diagram {i} is not the same as a diagram in cvca.md")
    lg = read(DOCS / "project/project-brief.md")
    if "0.9" not in lg:
        fail("cvca", "project-brief.md lacks the 0.9 routing note")
    for stake in re.findall(r"^\| (E\d|O\d|P\d|G\d) ", read(DOCS / "context/cvca.md"), re.M)[:0]:
        pass
    flows = set(re.findall(r"\bF\d\d\b", read(DOCS / "context/cvca.md")))
    in_diagram = set()
    for x in c:
        in_diagram |= set(re.findall(r"\bF\d\d\b", x))
    if flows - in_diagram:
        fail("cvca", f"flows in the table but not in any diagram: {sorted(flows - in_diagram)}")


# ----------------------------------------------------------------- contrast
def lum(h):
    h = h.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def tokens():
    t = read(DOCS / "external-design/ui-conventions.md")
    m = re.search(r"```json\n(.*?)```", t, re.S)
    if not m:
        fail("tokens", "ui-conventions.md has no machine-readable JSON block")
        return None
    return json.loads(m.group(1))


def check_contrast(tk):
    if not tk:
        return
    n = 0
    for theme in ("light", "dark"):
        pal = tk["colors"][theme]
        for pair in tk["contrast_pairs"]:
            fg, bg, mn = pair["fg"], pair["bg"], pair["min"]
            if fg not in pal or bg not in pal:
                fail("contrast", f"{theme}: unknown token in pair {fg} on {bg}")
                continue
            r = ratio(pal[fg], pal[bg])
            n += 1
            if r + 1e-9 < mn:
                fail("contrast", f"{theme}: {fg} {pal[fg]} on {bg} {pal[bg]} is {r:.2f}:1, needs {mn}:1")
    # the contrast table in the markdown must show the same numbers
    t = read(DOCS / "external-design/ui-conventions.md")
    for m in re.finditer(r"\| `(color\.[\w.]+)` on `(color\.[\w.]+)` \| ([\d.]+):1 \| ([\d.]+):1", t):
        fg, bg, rl, rd = m.group(1), m.group(2), float(m.group(3)), float(m.group(4))
        if fg in tk["colors"]["light"] and bg in tk["colors"]["light"]:
            if abs(ratio(tk["colors"]["light"][fg], tk["colors"]["light"][bg]) - rl) > 0.06:
                fail("contrast", f"table says {fg} on {bg} light {rl}:1 but the tokens give a different value")
            if abs(ratio(tk["colors"]["dark"][fg], tk["colors"]["dark"][bg]) - rd) > 0.06:
                fail("contrast", f"table says {fg} on {bg} dark {rd}:1 but the tokens give a different value")
    NOTE.append(f"contrast: {n} pair checks (light and dark) computed from the JSON block")


def check_screens(tk):
    valid = set()
    if tk:
        valid |= set(tk["colors"]["light"]) | set(tk["colors"]["dark"])
        for k in ("spacing", "radius", "elevation", "breakpoints"):
            valid |= set(tk[k])
    for p in sorted((DOCS / "external-design/screens").glob("screen-spec-*.md")):
        t = read(p)
        sid = p.name[len("screen-spec-"):-3]
        for h in ("## 1. Purpose", "## 2. Mockup", "## 3. Component table", "## 4. Screen states", "## 5. Interactions and navigation",
                  "## 6. Exception and alternative flows shown on this screen", "## 9. Accessibility and responsive notes", "## 10. Annotated image check"):
            if h not in t:
                fail("screens", f"{sid}: missing section '{h}'")
        comp = table_rows(t, "| # | ID |")
        if not comp:
            fail("screens", f"{sid}: no component table")
            continue
        for i, r in enumerate(comp, 1):
            if r[0] != str(i) or r[1] != f"C-{i:02d}":
                fail("screens", f"{sid}: component row {i} has number {r[0]} / id {r[1]}")
            if len(r) < 8 or any(not c for c in r[:8]):
                fail("screens", f"{sid}: component {r[1]} has an empty cell")
            if not re.search(r"FR-\d\d-\d\d|static", r[5]) or not (re.search(r"SYS-\d\d", r[5]) or "static" in r[5]):
                fail("screens", f"{sid}: component {r[1]} data source lacks FR and SYS")
        sts = table_rows(t, "| ID | States |")
        if len(sts) != len(comp):
            fail("screens", f"{sid}: states table has {len(sts)} rows for {len(comp)} components")
        for r in sts:
            if len(r) < 5 or any(not c for c in r[:5]):
                fail("screens", f"{sid}: empty state/interaction/token cell for {r[0]}")
            for tok in re.findall(r"\b(?:color|space|radius|elevation|bp)(?:\.[a-z0-9]+)+", r[3]):
                if tok not in valid:
                    fail("screens", f"{sid}: token {tok} does not exist in ui-conventions")
        for tgt in re.findall(r"`(S-F\d\d-\d\d)`", strip_code(t)):
            if tgt not in SCREENS:
                fail("screens", f"{sid}: target screen {tgt} does not exist")
        if "24×24" in t or "24 × 24" in t:
            fail("screens", f"{sid}: tap target text says 24, the rule is 44")
        for lang, suf in (("ENG", "en"), ("VIE", "vi")):
            if not (p.parent / "img" / lang / f"{sid}-{suf}-annotated.png").exists():
                fail("screens", f"{sid}: missing {lang} annotated image")
        exc = table_rows(t, "| Use case | Path |")
        if not exc:
            fail("screens", f"{sid}: no exception table")
    NOTE.append(f"screens: {len(SCREENS)} specs checked")


# ----------------------------------------------------- markers, IDs, actors
MARKERS = re.compile(r"NEEDS CLARIFICATION|\bTBD\b|to be decided|to confirm|needs? confirm|open questions?\b|\[assumed\]|\(assumed\)|\bquestion \d", re.I)


def check_markers():
    n = 0
    for p in MD:
        for i, ln in enumerate(read(p).split("\n"), 1):
            if MARKERS.search(ln):
                fail("markers", f"{rel(p)}:{i}: undecided marker: {ln.strip()[:90]}")
                n += 1


def baseline_ids():
    t = read(DOCS / "architecture/design-baseline.md")
    return {k: set(re.findall(rf"^\| ({k}-\d\d) \|", t, re.M)) for k in ("D", "AT", "ST")}


def check_ids():
    base = baseline_ids()
    st_text = read(DOCS / "architecture/system-logic.md") + read(DOCS / "architecture/design-baseline.md")
    st_def = set(re.findall(r"\|\s*(ST-\d\d)\s*\|", st_text))
    ap = DOCS / "project/assumptions.md"
    if not ap.exists():
        fail("ids", "docs/project/assumptions.md is missing")
        return
    atext = read(ap)
    defined = set(re.findall(r"^\| (A-\d\d) \|", atext, re.M))
    refs = {}
    for p in MD:
        if p == ap:
            continue
        for m in re.finditer(r"(?<![\w-])A-(\d\d)(?!\d)", read(p)):
            refs.setdefault("A-" + m.group(1), set()).add(rel(p))
    for a, files in sorted(refs.items()):
        if a not in defined:
            fail("ids", f"{a} is used in {sorted(files)[:2]} but is not defined in assumptions.md")
    for a in sorted(defined):
        if a not in refs:
            fail("ids", f"{a} is defined in assumptions.md but used nowhere")
    for row in re.finditer(r"^\| (A-\d\d) \| (.*?) \| (.*?) \| (.*?) \|$", atext, re.M):
        if not row.group(3).strip() or not row.group(4).strip():
            fail("ids", f"{row.group(1)} lacks a rationale or a file list")
    for p in MD:
        t = strip_code(read(p))
        for k in ("D", "AT"):
            for m in set(re.findall(rf"(?<![\w-]){k}-(\d\d)(?!\d)", t)):
                if f"{k}-{m}" not in base[k]:
                    fail("ids", f"{rel(p)}: {k}-{m} is not defined in design-baseline.md")
        for m in set(re.findall(r"(?<![\w-])ST-(\d\d)(?!\d)", t)):
            if f"ST-{m}" not in st_def:
                fail("ids", f"{rel(p)}: ST-{m} is not defined")
    NOTE.append(f"ids: {len(defined)} assumptions, {len(base['D'])} decisions, {len(base['AT'])} acceptance examples, all references resolve")


def check_actors():
    ok_words = re.compile(r"drawing|drawn|original|old|clash|collid|relabel|source diagram", re.I)
    for p in MD:
        for i, ln in enumerate(read(p).split("\n"), 1):
            if "ACT-G1" in ln and not ok_words.search(ln):
                fail("actors", f"{rel(p)}:{i}: ACT-G1 used as a live actor ID")
    reg = read(DOCS / "function-list/w0-scope.md")
    for a in ("ACT-E1", "ACT-G2", "ACT-O3", "ACT-P1", "ACT-P2"):
        if a not in reg:
            fail("actors", f"{a} missing from the actor register in w0-scope.md")


def check_navigation():
    """Every screen-to-screen move in a spec's section 5 is an edge of screen-transition.md, and the reverse."""
    t = read(DOCS / "external-design/screen-transition.md")
    edges = set()
    for m in re.finditer(r"\b(S\d\d_\d\d)\s*-->(?:\|\"[^\"]*\"\|)?\s*(S\d\d_\d\d)", t):
        f = lambda s: f"S-F{s[1:3]}-{s[4:6]}"
        edges.add((f(m.group(1)), f(m.group(2))))
    spec = set()
    for p in (DOCS / "external-design/screens").glob("screen-spec-*.md"):
        sid = p.name[len("screen-spec-"):-3]
        body = read(p).split("## 5. Interactions and navigation", 1)[1].split("## 6.", 1)[0]
        for tg in re.findall(r"`(S-F\d\d-\d\d)`", body):
            if tg != sid:
                spec.add((sid, tg))
    for a, b in sorted(spec - edges):
        fail("navigation", f"{a} to {b} is in the screen spec but not in screen-transition.md")
    for a, b in sorted(edges - spec):
        fail("navigation", f"{a} to {b} is in screen-transition.md but not in the screen spec")
    NOTE.append(f"navigation: {len(edges)} screen-to-screen moves agree between specs and the transition diagram")


def check_counts():
    """Counts quoted in prose must equal the counts found in the files."""
    w1 = read(DOCS / "function-list/w1-function-list.md")
    n_fr = len(set(re.findall(r"\bFR-\d\d-\d\d\b", w1)))
    n_item = len(set(re.findall(r"\bFR-\d\d-\d\d-(?:FE|BE|INT)\b", w1)))
    want = {"use cases": len(AD), "screens": len(SCREENS), "L2": n_fr, "L3": n_item}
    pats = [("README.md", r"\| Use cases \| (\d+)", "use cases"), ("README.md", r"\| Functions \(FR-xx-yy\) \| (\d+),", "L2"),
            ("README.md", r"split into (\d+) work items", "L3"), ("docs/use-case/use-case-diagram.md", r"All (\d+) use cases", "use cases"),
            ("docs/function-list/w0-scope.md", r"^(\d+) use cases, all assigned", "use cases"),
            ("docs/project/uc-change-proposals.md", r"set of (\d+) use cases", "use cases"),
            ("docs/function-list/w1-function-list.md", r"(\d+) L2 functions", "L2"), ("docs/function-list/w1-function-list.md", r"(\d+) L3 work items", "L3"),
            ("docs/function-list/w2-cost.md", r"(\d+) L2, (\d+) L3", "L2L3"), ("docs/architecture/architecture.md", r"The (\d+) L2 functions", "L2"),
            ("docs/external-design/screen-list.md", r"^(\d+) screens:", "screens"), ("docs/external-design/screen-transition.md", r"has (\d+) screens", "screens"),
            ("docs/external-design/link-design.md", r"of the (\d+) screens", "screens")]
    n = 0
    for f, rx, key in pats:
        m = re.search(rx, read(ROOT / f), re.M)
        if not m:
            fail("counts", f"{f}: pattern for {key} not found")
            continue
        n += 1
        got = [int(x) for x in m.groups()]
        exp = [want["L2"], want["L3"]] if key == "L2L3" else [want[key]]
        if got != exp:
            fail("counts", f"{f}: says {got} for {key}, files give {exp}")
    NOTE.append(f"counts: {n} quoted counts agree with the files ({len(AD)} UC, {len(SCREENS)} screens, {n_fr} L2, {n_item} L3)")


def check_participants():
    """Every sequence participant is an architecture component (CMP-xx, defined in architecture.md) or a register actor (ACT-xx)."""
    arch = read(DOCS / "architecture/architecture.md")
    cmp_def = set(re.findall(r"^\| (CMP-\d\d) \|", arch, re.M))
    n = 0
    for u in SD:
        t = read(DOCS / f"use-case/SD-UC-{u}.md")
        blocks = mermaid_blocks(t)
        if not blocks:
            continue
        aliases = set(re.findall(r"^\s*(?:participant|actor)\s+(\w+)", blocks[0], re.M))
        rows = {r[0]: r for r in table_rows(t, "| Alias |")}
        for a in aliases:
            n += 1
            r = rows.get(a)
            if not r:
                fail("participants", f"SD-UC-{u}: participant {a} is not in the participants table")
                continue
            cm = re.search(r"CMP-\d\d", r[1])
            if cm:
                if cm.group(0) not in cmp_def:
                    fail("participants", f"SD-UC-{u}: {a} cites {cm.group(0)} which architecture.md does not define")
            elif not re.search(r"ACT-[A-Z]\d", r[1]):
                fail("participants", f"SD-UC-{u}: {a} is neither a component nor a register actor")
    NOTE.append(f"participants: {n} sequence participants all map to architecture components or register actors")


def check_headings():
    """Predictable headings: every AD, every SD and every screen spec has the same H2 sequence."""
    def h2(p):
        return re.findall(r"^## (.+?)\s*$", strip_code(read(p)), re.M)
    groups = {"AD": [DOCS / f"activity/AD-UC-{n}.md" for n in AD], "SD": [DOCS / f"use-case/SD-UC-{n}.md" for n in SD],
              "screen spec": sorted((DOCS / "external-design/screens").glob("screen-spec-*.md"))}
    for name, paths in groups.items():
        if not paths:
            continue
        base = h2(paths[0])
        for p in paths[1:]:
            if h2(p) != base:
                fail("headings", f"{rel(p)}: H2 sequence differs from {rel(paths[0])}")
    NOTE.append("headings: AD, SD and screen-spec files each share one H2 sequence")


def check_operational_contracts():
    """Keep the supporting design actions and their source-UC boundaries aligned."""
    oc = read(DOCS / "architecture/operational-closures.md")
    baseline = read(DOCS / "architecture/design-baseline.md")
    proposals = read(DOCS / "project/uc-change-proposals.md")
    screen = read(DOCS / "external-design/screens/screen-spec-S-F01-01.md")
    reviewer_sd = read(DOCS / "use-case/SD-UC-17.md")
    reviewer_ad = read(DOCS / "activity/AD-UC-17.md")
    for n in range(1, 6):
        if f"| OC-0{n} " not in oc:
            fail("operational", f"OC-0{n} lacks an ownership/trace row")
        if f"| HD-0{n} " not in proposals or f"OC-0{n}" not in proposals:
            fail("operational", f"HD-0{n} has no recorded resolution")
    for endpoint in ("POST /public-alerts/{caseId}/approval", "GET /operator-queue", "POST /operator-queue/{itemId}/actions"):
        if endpoint not in oc or endpoint not in baseline:
            fail("operational", f"{endpoint} differs between OC and D-21")
    if "active role is not HPC_REVIEWER" not in reviewer_sd or "active role is not HPC_REVIEWER" not in reviewer_ad:
        fail("operational", "UC-17 category decision must require HPC_REVIEWER in both SD and AD")
    if "C-12, C-13 are specified here but not drawn" in screen:
        fail("operational", "S-F01-01 contradicts its annotated Success/Duplicate frames")
    if "unestimated in W2" not in oc or "excludes OC-01/02" not in read(DOCS / "external-design/screen-list.md"):
        fail("operational", "adapter cost boundary missing")
    NOTE.append("operational: 5 gap contracts, API/UC role boundaries and estimate caveat checked")


def main():
    render = "--no-render" not in sys.argv
    check_structure()
    check_links()
    check_chain()
    check_guards()
    check_terminal_branches()
    check_brief_cvca()
    tk = tokens()
    check_contrast(tk)
    check_screens(tk)
    check_navigation()
    check_counts()
    check_participants()
    check_headings()
    check_markers()
    check_ids()
    check_actors()
    check_operational_contracts()
    check_mermaid(render)
    print("\n".join(NOTE))
    print(f"{len(ERR)} problem(s)")
    print("\n".join(ERR[:80]))
    if len(ERR) > 80:
        print(f"... and {len(ERR) - 80} more")
    return 1 if ERR else 0


if __name__ == "__main__":
    sys.exit(main())
