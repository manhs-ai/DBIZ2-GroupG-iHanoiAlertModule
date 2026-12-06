"""Build docs/architecture/parameter-register.md.

Section 1 is a curated lookup of every numeric or boolean value the flows rely on
(values are copied from design-baseline D-xx, assumptions A-xx and system-logic).
Sections 2 and 3 are extracted verbatim from design-baseline.md and assumptions.md,
so they cannot drift. Run: python3 tools/build_parameter_register.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "docs"
rd = lambda p: Path(p).read_text(encoding="utf-8")

PARAMS = [
 # (group, parameter, value, source, used in)
 ("Routing", "Auto-route threshold", "score > 0.90 AND agency match. Exactly 0.90 is manual", "D-09, ADR-001", "UC-08, UC-09 · FR-02-03"),
 ("Routing", "Valid AI score range", "0 to 1; anything else is an invalid result and goes to review", "D-09", "UC-07 · FR-02-02"),
 ("Routing", "AI classification call", "10 s, then one immediate retry, then reviewer queue", "D-09", "UC-07 · FR-02-02"),
 ("Routing", "Delivery attempts to agency, Hanoi Portal, police", "4 attempts: immediate, +1 min, +5 min, +15 min, one delivery ID", "D-12, D-13", "UC-08, UC-09, UC-10 · FR-02-03, FR-03-02"),
 ("Routing", "Hanoi Portal classification result", "24 h, then overdue item for HPC_OPERATOR", "D-31", "UC-08 · FR-02-03"),
 ("Routing", "LGSP snapshot maximum age", "26 h (daily snapshot)", "D-10", "UC-13 · FR-02-04"),
 ("Routing", "LGSP cross-check query limit", "5 s, then unconfirmed", "D-29", "UC-13 · FR-02-04"),
 ("Routing", "Reviewer attention timer", "2 h from flag creation, then reassign to HPC_OPERATOR, status stays Submitted", "D-30", "UC-17 · FR-02-05"),
 ("Routing", "Cannot verify reason length", "1 to 500 characters", "A-05", "UC-17 · FR-02-05"),
 ("Duplicates", "Duplicate radius", "100 m (inclusive)", "D-08", "UC-02 · FR-02-01"),
 ("Duplicates", "Duplicate time window", "24 h (inclusive)", "D-08", "UC-02 · FR-02-01"),
 ("Duplicates", "Description similarity", ">= 0.85 (inclusive)", "D-08", "UC-02 · FR-02-01"),
 ("Duplicates", "Matching call limit", "3 s, then undetermined and the submission is held", "A-01, D-08", "UC-02, UC-01"),
 ("Duplicates", "Several candidates", "return the oldest ID", "A-03", "UC-02"),
 ("Duplicates", "Idempotency key retention", "24 h", "A-04", "UC-01, UC-02, UC-05, UC-11"),
 ("Client", "Client request timeout", "10 s, then Retry banner", "A-02", "UC-01, UC-03, UC-05, UC-12, UC-14, UC-17"),
 ("Validation", "Incident description", "1 to 1,000 characters after trim; location pin required", "D-06", "UC-01 · FR-01-01"),
 ("Validation", "Additional details", "at most 500 characters", "D-06", "UC-01"),
 ("Validation", "Missing case", "kind (person, pet, asset), description 1 to 1,000, last-known pin", "D-06", "UC-05 · FR-01-03"),
 ("Validation", "Sighting", "description 1 to 500 characters, pin required", "D-06", "UC-11 · FR-01-05"),
 ("Validation", "Media", "up to 3 files; JPEG or PNG at most 10 MB each; MP4 at most 50 MB and 30 s", "D-06", "UC-01, UC-05"),
 ("Alerts", "Geofence radius", "1 km around the incident pin; zero recipients is a success", "D-15, D-25", "UC-04 · FR-03-01"),
 ("Alerts", "Public alert precondition", "status Routed AND public_alert_approved = true AND redacted payload", "D-14, D-15, OC-01", "UC-04 · FR-03-01"),
 ("Police", "Nearest station", "Haversine distance; tie goes to the lower station ID", "D-26", "UC-10 · FR-03-02"),
 ("Police", "police_required default", "false for ordinary incidents; true for every missing case", "D-14, D-26", "UC-10 · FR-03-02"),
 ("SLA", "Routing SLA", "2 h from creation to acknowledged route", "D-18", "UC-14 · FR-04-02"),
 ("SLA", "Resolution SLA", "24 h from creation to Resolved", "D-18", "UC-14 · FR-04-02"),
 ("SLA", "Breach rule", "elapsed time strictly greater than the threshold", "A-06", "UC-14"),
 ("Audit", "Audit page size", "50 events", "A-08", "UC-15 · FR-04-03"),
 ("Audit", "Roles allowed to view audit", "HPC_OPERATOR, HPC_AUDITOR", "D-19", "UC-15 · FR-04-03"),
 ("Retention", "Retention after resolution", "90 days (team test value; HPC data owner sets production value)", "D-20", "data jobs"),
 ("API", "Partner rate limit", "60 calls per minute per credential, then 429 with Retry-After", "D-22", "UC-16 · FR-05-01"),
 ("API", "Error codes", "401 authentication, 403 scope, 409 stale version, 422 invalid input, 429 rate limit, 503 upstream", "D-22", "all API use cases"),
 ("NFR", "Read latency", "p95 at most 2 s", "D-32", "AT-20"),
 ("NFR", "Submit acknowledgement", "p95 at most 3 s after media upload finishes", "D-32", "AT-20"),
 ("NFR", "Availability", "at least 99.5% per month", "D-32", "AT-20"),
 ("NFR", "Load profile", "100 concurrent readers plus 20 submissions per minute for 15 min", "D-32", "AT-20"),
 ("Reports (deferred)", "Default report period", "last calendar month, Asia/Ho_Chi_Minh", "D-28", "UC-12 · FR-04-01"),
 ("Capacity", "Team capacity", "4 builders x 12 weeks x 5 h = 240 person-hours", "project-brief, W4", "planning"),
 ("Capacity", "Release 1 plan", "206.8 person-hours before the OC-01/02 adapters; see W7 section 3 for the recalculated figure", "D-01, design-baseline section E, W7", "planning"),
]

out = ["# Parameter register\n",
 "> Generated by `tools/build_parameter_register.py` on 06/12/2026. One place to look up every value that flows depend on. "
 "Section 1 is a curated summary; sections 2 and 3 are copied verbatim from [design-baseline](design-baseline.md) and [assumptions](../project/assumptions.md), which stay the source of truth. "
 "If a value differs between this file and its source, the source wins: fix it there and run the script again.\n",
 "## 1. Values at a glance\n",
 "| Group | Parameter | Value | Source ID | Used in |", "|---|---|---|---|---|"]
for g, p, v, s, u in PARAMS:
    out.append(f"| {g} | {p} | {v} | {s} | {u} |")

# D-xx
base = rd(D / "architecture/design-baseline.md")
section = ""
drows = []
for line in base.splitlines():
    m = re.match(r"^## (.+)$", line)
    if m:
        section = m.group(1)
    if re.match(r"^\| D-\d\d \|", line):
        c = [x.strip() for x in line.strip().strip("|").split(" | ")]
        if len(c) < 3:
            c = [x.strip() for x in line.strip().strip("|").split("|")]
        drows.append((c[0], section, c[1], " | ".join(c[2:])))
out.append("\n## 2. Design decisions D-01 to D-%02d (verbatim)\n" % len(drows))
out.append("| ID | Section of design-baseline | Decision | Trace / reason |")
out.append("|---|---|---|---|")
for i, s, d, t in drows:
    out.append(f"| {i} | {s} | {d} | {t} |")

# A-xx
ass = rd(D / "project/assumptions.md")
arows = []
for line in ass.splitlines():
    if re.match(r"^\| A-\d\d \|", line):
        c = [x.strip() for x in line.strip().strip("|").split(" | ")]
        arows.append((c[0], c[1], c[2] if len(c) > 2 else ""))
out.append("\n## 3. Assumptions A-01 to A-%02d (verbatim, without the file list)\n" % len(arows))
out.append("| ID | Assumption | Reason |")
out.append("|---|---|---|")
for i, a, r in arows:
    out.append(f"| {i} | {a} | {r} |")
out.append("")
(D / "architecture/parameter-register.md").write_text("\n".join(out), encoding="utf-8")
print(len(PARAMS), "curated;", len(drows), "D;", len(arows), "A")
