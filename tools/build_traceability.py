"""Build docs/architecture/traceability-matrix.md from the design files.

Run from anywhere:  python3 tools/build_traceability.py
Sources (read only): W0 Table 1, W1, W4, AD headers, screen-list, screen specs,
design-baseline section F (AT-xx) and operational-closures (OC-AT-xx).
The only hand-written mapping is TESTS below: the source acceptance tables have
no FR column, so the FR/UC of every test is recorded here once.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "docs"
rd = lambda p: Path(p).read_text(encoding="utf-8")

# test id -> (use cases, FRs, what it locks)
TESTS = {
    "AT-01": ("UC-02, UC-01", "FR-02-01", "duplicate inside 100 m / 24 h"),
    "AT-02": ("UC-02", "FR-02-01", "duplicate boundary is inclusive"),
    "AT-03": ("UC-08, UC-13, UC-17", "FR-02-03, FR-02-04, FR-02-05", "score 0.90 and LGSP absent goes to review"),
    "AT-04": ("UC-08, UC-17", "FR-02-03, FR-02-05", "score above 0.90 without agency match"),
    "AT-05": ("UC-17", "FR-02-05", "Cannot verify keeps Submitted"),
    "AT-06": ("UC-08, UC-09", "FR-02-03", "delivery fails four times"),
    "AT-07": ("UC-08, UC-09", "FR-02-03", "late acknowledgement applied once"),
    "AT-08": ("UC-06, UC-15", "FR-01-04, FR-04-03", "audit failure rolls the status back"),
    "AT-09": ("UC-05, UC-10", "FR-01-03, FR-03-02", "missing case saved, police push fails"),
    "AT-10": ("UC-03", "FR-01-02", "another citizen's ID looks unknown"),
    "AT-11": ("UC-04", "FR-03-01", "no push without approval"),
    "AT-12": ("UC-04", "FR-03-01", "recipient outside 1 km"),
    "AT-13": ("UC-16", "FR-05-01, FR-05-02", "partner scope denied"),
    "AT-14": ("UC-14", "FR-04-02", "SLA threshold missing"),
    "AT-15": ("UC-10", "FR-03-02", "equal-distance stations"),
    "AT-16": ("UC-11", "FR-01-05", "sighting on a resolved case"),
    "AT-17": ("UC-13", "FR-02-04", "LGSP snapshot older than 26 h"),
    "AT-18": ("UC-17", "FR-02-05", "reviewer silent for 2 h"),
    "AT-19": ("UC-08", "FR-02-03", "Portal gives no classification in 24 h"),
    "AT-20": ("UC-01, UC-03", "FR-01-01, FR-01-02", "load and latency targets"),
    "OC-AT-01": ("UC-04", "FR-03-01", "no approval, no public push"),
    "OC-AT-02": ("UC-04", "FR-03-01, FR-04-03", "approve then revoke before dispatch"),
    "OC-AT-03": ("UC-08, UC-09, UC-10", "FR-02-03, FR-03-02", "operator retry keeps one delivery ID"),
    "OC-AT-04": ("UC-08, UC-09, UC-10, UC-17", "FR-02-03, FR-03-02, FR-02-05", "stale queue item gives 409"),
    "OC-AT-05": ("UC-06, UC-14, UC-15", "FR-05-02", "no active-role claim, staff action denied"),
    "OC-AT-06": ("UC-04", "FR-03-01", "alerts off, link still readable"),
    "OC-AT-07": ("UC-08, UC-09", "FR-02-03", "directory version missing"),
    "OC-AT-08": ("UC-17", "FR-02-05, FR-05-02", "operator cannot save a category decision"),
}
# FRs that no UC covers or that are not in Release 1: status text
STATUS = {
    "FR-03-03": "Won't (W4). No UC, no AD, no SD, no screen. See [W7 section 1](../function-list/w7-deferred-scope-and-adapter-estimate.md#1-deferred-functions).",
    "FR-04-01": "Won't (W4). UC-12 has SD and AD but no screen. See [W7 section 1](../function-list/w7-deferred-scope-and-adapter-estimate.md#1-deferred-functions).",
    "FR-05-03": "Non-functional (CI/CD). No UC, AD, SD or screen by design; verified by the pipeline, not by a UC test.",
}


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def table_rows(text, prefix):
    return [cells(l) for l in text.splitlines() if l.startswith(prefix)]


# ---- sources ------------------------------------------------------------
w1 = rd(D / "function-list/w1-function-list.md")
w0 = rd(D / "function-list/w0-scope.md")
w4 = rd(D / "function-list/w4-priorities.md")

fr = {}
for c in table_rows(w1, "| FR-"):
    if len(c) >= 8 and re.fullmatch(r"FR-\d\d-\d\d", c[0]):
        ucs = re.findall(r"UC:(UC-\d\d)", c[4])
        fr[c[0]] = dict(feat=c[1], name=c[2], trace_uc=ucs, init=c[5], eff=c[5])
for c in table_rows(w4, "| F-0"):
    if len(c) >= 8 and c[1] in fr:
        fr[c[1]]["eff"] = c[7]

uc = {}
for c in table_rows(w0, "| UC-"):
    uc[c[0]] = c[1]

ad_frs = {}
for u in uc:
    t = rd(D / f"activity/AD-{u}.md")
    m = re.search(r"\| FRs covered \| (.*?) \|", t)
    ad_frs[u] = sorted(set(re.findall(r"FR-\d\d-\d\d", m.group(1)))) if m else []

screens = {}
for f in sorted((D / "external-design/screens").glob("screen-spec-S-*.md")):
    sid = f.stem.replace("screen-spec-", "")
    t = rd(f)
    name = re.search(r"^# Screen Spec: \S+ (.*)$", t, re.M).group(1)
    m = re.search(r"\| Use cases and requirements \| (.*?) \|", t)
    parts = m.group(1).split("·")
    screens[sid] = dict(
        name=name,
        ucs=re.findall(r"UC-\d\d", parts[0]),
        frs=re.findall(r"FR-\d\d-\d\d", parts[1] if len(parts) > 1 else ""),
        file=f"../external-design/screens/{f.name}",
    )
# screen-list priority column
sl = rd(D / "external-design/screen-list.md")
for c in table_rows(sl, "| S-F"):
    if c[0] in screens:
        screens[c[0]]["prio"] = c[7]

# ---- derive relations ------------------------------------------------------
fr_uc_ad = {f: [u for u in uc if f in ad_frs[u]] for f in fr}
fr_screens = {f: sorted(s for s, v in screens.items() if f in v["frs"]) for f in fr}
uc_screens = {u: sorted(s for s, v in screens.items() if u in v["ucs"]) for u in uc}
fr_tests = {f: [] for f in fr}
uc_tests = {u: [] for u in uc}
for t, (us, fs, _) in TESTS.items():
    for f in re.findall(r"FR-\d\d-\d\d", fs):
        fr_tests[f].append(t)
    for u in re.findall(r"UC-\d\d", us):
        uc_tests[u].append(t)

sd = lambda u: f"[SD-{u}](../use-case/SD-{u}.md)"
ad = lambda u: f"[AD-{u}](../activity/AD-{u}.md)"
scr = lambda s: f"[{s}]({screens[s]['file']})"
ucs_s = lambda L: ", ".join(L) if L else "-"

out = []
out.append("# Traceability matrix: FR to UC to SD to AD to Screen to Test\n")
out.append(
    "> Generated by `tools/build_traceability.py` on 06/12/2026 from W0, W1, W4, the AD headers, the screen specs and the acceptance tables. "
    "Do not edit by hand: change the source file and run the script again. IDs only; no behaviour is restated here.\n"
)
out.append("## How to read this file\n")
out.append(
    "- **Primary UC** comes from the `UC:` entry of the W1 source trace. **Other UC (AD cites FR)** lists use cases whose activity diagram header names the FR as covered or called.\n"
    "- **Priority** is W1 initial → W4 effective. Only Must, Should and Could are built in Release 1 ([design-baseline D-01](design-baseline.md)); Won't is deferred.\n"
    "- **Tests**: AT-xx are in [design-baseline section F](design-baseline.md#f-acceptance-examples-for-the-decision-boundary), OC-AT-xx in [operational-closures](operational-closures.md#acceptance-examples). "
    "The source tables have no FR column, so the FR and UC of each test are recorded in the `TESTS` table of the script. Every UC also has main, alternative and exception paths in its AD path table, which are the functional test cases; AT rows lock the boundaries only.\n"
)

out.append("## 1. FR master matrix\n")
out.append("| FR | Feature | Function | Priority (W1 → W4) | Primary UC | Other UC (AD cites FR) | SD | AD | Screens | Tests | Status / note |")
out.append("|---|---|---|---|---|---|---|---|---|---|---|")
for f, v in fr.items():
    prim = v["trace_uc"]
    other = [u for u in fr_uc_ad[f] if u not in prim]
    if len(other) > 6:
        other_s = f"{len(other)} UCs (status shown in every flow; see section 2)"
    else:
        other_s = ucs_s(other)
    ad_set = sorted(set(prim) | set(fr_uc_ad[f]))
    sd_s = ", ".join(sd(u) for u in prim) if prim else "-"
    ad_s = ", ".join(ad(u) for u in prim) if prim else "-"
    if not prim and ad_set:
        sd_s = ", ".join(sd(u) for u in ad_set[:3])
        ad_s = ", ".join(ad(u) for u in ad_set[:3])
    sc = ", ".join(scr(s) for s in fr_screens[f]) if fr_screens[f] else "-"
    ts = ", ".join(fr_tests[f]) if fr_tests[f] else "none (see note)"
    note = STATUS.get(f, "")
    if not note and not fr_tests[f]:
        note = "No AT row; covered by the path table of its AD."
    out.append(f"| {f} | {v['feat']} | {v['name']} | {v['init']} → {v['eff']} | {ucs_s(prim)} | {other_s} | {sd_s} | {ad_s} | {sc} | {ts} | {note} |")

out.append("\n## 2. UC matrix\n")
out.append("| UC | Use case | FRs covered (AD header) | SD | AD | Screens | Tests |")
out.append("|---|---|---|---|---|---|---|")
for u, n in uc.items():
    sc = ", ".join(scr(s) for s in uc_screens[u]) if uc_screens[u] else "none (see screen-list)"
    out.append(f"| {u} | {n} | {ucs_s(ad_frs[u])} | {sd(u)} | {ad(u)} | {sc} | {ucs_s(uc_tests[u]) if uc_tests[u] else 'path table only'} |")

out.append("\n## 3. Screen matrix\n")
out.append("| Screen | Name | Priority | UCs | FRs | Spec |")
out.append("|---|---|---|---|---|---|")
for s, v in screens.items():
    out.append(f"| {s} | {v['name']} | {v.get('prio', '-')} | {ucs_s(v['ucs'])} | {ucs_s(v['frs'])} | {scr(s)} |")
out.append("\nS-F00-01 (Alert home) is shared: it lists every action the active role may take and holds no FR of its own except FR-05-02.\n")

out.append("## 4. Test matrix\n")
out.append("| Test | UCs | FRs | What it locks |")
out.append("|---|---|---|---|")
for t, (us, fs, w) in TESTS.items():
    out.append(f"| {t} | {us} | {fs} | {w} |")

out.append("\n## 5. Gaps found by this matrix\n")
gaps = []
for f, v in fr.items():
    if not v["trace_uc"]:
        gaps.append(f"- **{f}** has no use case in the W1 source trace. {STATUS.get(f, '')}")
for f in fr:
    if fr[f]["trace_uc"] and not fr_screens[f]:
        gaps.append(f"- **{f}** ({fr[f]['eff']}) has a use case but no screen: " + (STATUS.get(f) or "the function is served through an API or a system flow only (see [screen-list](../external-design/screen-list.md))."))
for u in uc:
    if not uc_tests[u]:
        gaps.append(f"- **{u}** has no AT row; its path table in {ad(u)} is the test basis.")
out += gaps
out.append("")
(D / "architecture/traceability-matrix.md").write_text("\n".join(out), encoding="utf-8")
print("written", len(out), "lines;", len(fr), "FR,", len(uc), "UC,", len(screens), "screens,", len(TESTS), "tests")
