#!/usr/bin/env python3
"""Generate editable diagrams.net files from the submitted Markdown diagrams.

The Markdown Mermaid blocks and tables remain the canonical design. These are
reconstructed draw.io views, not copies of any unavailable historical source.
"""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"


def cell(parent, cid, label, x, y, w, h, style, *, vertex=True):
    attrs = {"id": str(cid), "value": label, "style": style, "parent": "1"}
    attrs["vertex" if vertex else "edge"] = "1"
    node = ET.SubElement(parent, "mxCell", attrs)
    ET.SubElement(node, "mxGeometry", {"x": str(x), "y": str(y), "width": str(w), "height": str(h), "as": "geometry"})
    return node


def edge(parent, cid, source, target, label="", color="#1769AA", dashed=False):
    style = f"edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;endFill=1;strokeColor={color};fontColor={color};"
    if dashed:
        style += "dashed=1;dashPattern=6 4;"
    node = ET.SubElement(parent, "mxCell", {"id": str(cid), "value": label, "style": style, "edge": "1", "parent": "1", "source": str(source), "target": str(target)})
    ET.SubElement(node, "mxGeometry", {"relative": "1", "as": "geometry"})


def graph(mxfile, name, width=1800, height=1200):
    diagram = ET.SubElement(mxfile, "diagram", {"name": name, "id": re.sub(r"\W+", "-", name).strip("-")})
    model = ET.SubElement(diagram, "mxGraphModel", {"dx": "1600", "dy": "900", "grid": "1", "gridSize": "10", "guides": "1", "tooltips": "1", "connect": "1", "arrows": "1", "fold": "1", "page": "1", "pageScale": "1", "pageWidth": str(width), "pageHeight": str(height), "math": "0", "shadow": "0"})
    root = ET.SubElement(model, "root")
    ET.SubElement(root, "mxCell", {"id": "0"})
    ET.SubElement(root, "mxCell", {"id": "1", "parent": "0"})
    return root


def save(path, pages):
    mxfile = ET.Element("mxfile", {"host": "app.diagrams.net", "type": "device", "version": "24.7.17"})
    for fn, name, width, height in pages:
        fn(graph(mxfile, name, width, height))
    path.parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(mxfile).write(path, encoding="utf-8", xml_declaration=True)


def blocks(path):
    return re.findall(r"```mermaid\s*\n(.*?)```", path.read_text(encoding="utf-8"), re.S)


NODE_RE = re.compile(r'^\s*(\w+)\[(?:"([^"]+)"|([^\]]+))\]\s*$')
EDGE_RE = re.compile(r'^\s*(\w+)\s*(<-->|-\.->|-->)\s*(?:\|"([^"]+)"\|)?\s*(\w+)\s*$')
CONTEXT_EDGE_RE = re.compile(r'^\s*(\w+)\s*--\s*"([^"]+)"\s*-->\s*(\w+)\s*$')


def cvca_page(source, index):
    mermaid = blocks(source)[index]
    nodes = {}
    flows = []
    for line in mermaid.splitlines():
        m = NODE_RE.match(line)
        if m:
            nodes[m.group(1)] = m.group(2) or m.group(3)
        m = EDGE_RE.match(line)
        if m:
            flows.append((m.group(1), m.group(4), m.group(3) or "", m.group(2)))
    pos = {"G1": (100, 100), "G2": (460, 100), "O1": (860, 160), "O2": (1240, 100), "O3": (1240, 430), "O4": (460, 470), "P1": (100, 750), "E1": (860, 760)}

    def build(root):
        for key, label in nodes.items():
            x, y = pos[key]
            zone = "#E8F3FB" if key.startswith("G") else "#EDF4EA" if key.startswith("O") else "#FFF4DA" if key == "P1" else "#F4E9F8"
            cell(root, key, label, x, y, 270, 76, f"rounded=1;whiteSpace=wrap;html=1;fillColor={zone};strokeColor=#1769AA;fontSize=15;align=center;verticalAlign=middle;")
        for i, (src, dst, label, arrow) in enumerate(flows):
            money = "MONEY" in label
            edge(root, f"e{i}", src, dst, label, "#B42318" if money else "#1769AA", money)
            if arrow == "<-->":
                edge(root, f"er{i}", dst, src, "", "#1769AA")
        cell(root, "legend", "Blue: information flow   |   Dashed red: money flow   |   Reconstructed from docs/context/cvca.md", 90, 1000, 1470, 50, "text;html=1;whiteSpace=wrap;align=left;fontSize=14;fontColor=#475A6E;")
    return build


def context_page(source):
    mermaid = blocks(source)[0]
    nodes = {}
    flows = []
    for line in mermaid.splitlines():
        m = NODE_RE.match(line)
        if m:
            nodes[m.group(1)] = m.group(2) or m.group(3)
        m = re.match(r'^\s*(\w+)\(\((.+)\)\)\s*$', line)
        if m:
            nodes[m.group(1)] = m.group(2)
        m = CONTEXT_EDGE_RE.match(line)
        if m:
            flows.append((m.group(1), m.group(3), m.group(2)))
    pos = {"CIT": (100, 120), "HPC": (100, 410), "PTR": (100, 700), "M": (790, 400), "LGSP": (1460, 120), "POL": (1460, 410), "HP": (1460, 700)}

    def build(root):
        for key, label in nodes.items():
            x, y = pos[key]
            style = "ellipse" if key == "M" else "rounded=1"
            fill = "#DDEBFA" if key == "M" else "#F7F9FC"
            cell(root, key, label, x, y, 300 if key == "M" else 260, 95, f"{style};whiteSpace=wrap;html=1;fillColor={fill};strokeColor=#1769AA;fontSize=15;align=center;verticalAlign=middle;")
        for i, (src, dst, label) in enumerate(flows):
            edge(root, f"flow{i}", src, dst, label)
        cell(root, "note", "Black-box boundary: iHanoi Alert Module. Flow-11 and Hanoi Portal are submission additions. Reconstructed from context-diagram.md.", 300, 980, 1280, 55, "text;html=1;whiteSpace=wrap;fontSize=14;fontColor=#475A6E;")
    return build


def use_case_page(source):
    text = source.read_text(encoding="utf-8")
    section = text.split("## Use cases → features → functions", 1)[1].split("## Sequence index", 1)[0]
    names = {}
    for num, name in re.findall(r"^\| UC-(\d\d) ([^|]+) \|", text, re.M):
        names[num] = name.strip()
    for num in range(1, 18):
        names.setdefault(f"{num:02}", f"UC-{num:02}")
    actors = {"ACT-E1": "Citizens", "ACT-P2": "Police", "ACT-G2": "HPC & Government Agencies", "ACT-O3": "LGSP", "ACT-P1": "Technology Partners"}
    actor_map = {"ACT-E1": [1, 3, 4, 5, 11], "ACT-P2": [6, 10], "ACT-G2": [6, 12, 14, 15, 17], "ACT-O3": [13], "ACT-P1": [16]}
    relations = [(1, 7), (1, 2), (8, 7), (8, 9), (8, 13), (13, 17), (17, 8), (9, 4), (5, 10), (5, 11)]

    def build(root):
        cell(root, "boundary", "iHanoi Alert Module (17 use cases)", 360, 30, 1500, 1500, "rounded=1;whiteSpace=wrap;html=1;fillColor=#F8FBFF;strokeColor=#1769AA;dashed=1;align=left;verticalAlign=top;spacingTop=14;fontSize=17;")
        for i, (actor, label) in enumerate(actors.items()):
            cell(root, actor, label, 30, 160 + i * 260, 240, 80, "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;fontSize=15;")
        for i in range(1, 18):
            col = (i - 1) % 4
            row = (i - 1) // 4
            cell(root, f"UC{i:02}", f"UC-{i:02} {names[f'{i:02}']}", 410 + col * 350, 120 + row * 270, 280, 100, "ellipse;whiteSpace=wrap;html=1;fillColor=#E8F3FB;strokeColor=#1769AA;fontSize=14;")
        n = 0
        for actor, ids in actor_map.items():
            for uc in ids:
                edge(root, f"actor{n}", actor, f"UC{uc:02}", "", "#6B7D93")
                n += 1
        for i, (src, dst) in enumerate(relations):
            edge(root, f"rel{i}", f"UC{src:02}", f"UC{dst:02}", "uses / follows", "#B47716", True)
        cell(root, "legend", "Blue ellipses: UCs; grey: actor association; dashed amber: cross-UC relation. Exact guards remain in use-case-diagram.md and SD/AD files.", 380, 1420, 1420, 55, "text;html=1;whiteSpace=wrap;fontSize=14;fontColor=#475A6E;")
    return build


def sequence_page(mermaid, title):
    participants = []
    for kind, alias, label in re.findall(r"^\s*(actor|participant)\s+(\w+)\s+as\s+(.+)$", mermaid, re.M):
        participants.append((alias, label))
    ncols = max(1, len(participants))
    left, step = 100, 245
    lines = mermaid.splitlines()
    actions = [ln.strip() for ln in lines if ln.strip() and not ln.strip().startswith(("sequenceDiagram", "actor ", "participant ", "```"))]
    height = max(650, 250 + len(actions) * 65)
    width = max(1000, left * 2 + ncols * step)

    def build(root):
        xs = {alias: left + i * step for i, (alias, _) in enumerate(participants)}
        for i, (alias, label) in enumerate(participants):
            x = xs[alias]
            cell(root, f"head-{alias}", label, x - 80, 70, 160, 60, "rounded=1;whiteSpace=wrap;html=1;fillColor=#E8F3FB;strokeColor=#1769AA;fontSize=13;align=center;")
            cell(root, f"life-{alias}", "", x - 1, 135, 2, height - 220, "shape=line;strokeColor=#9DB0C2;dashed=1;dashPattern=4 4;")
        y = 170
        for idx, raw in enumerate(actions):
            line = raw.strip()
            fragment = re.match(r"(alt|else|opt|loop|break|par|and|end)\b\s*(.*)", line)
            if fragment:
                kind, label = fragment.groups()
                cell(root, f"frag-{idx}", f"{kind.upper()} {label}".strip(), 35, y, width - 70, 34, "rounded=0;whiteSpace=wrap;html=1;fillColor=#FFF4DA;strokeColor=#D6A446;fontSize=12;align=left;spacingLeft=8;")
                y += 48
                continue
            message = re.match(r"(\w+)\s*(-->>|->>)\s*(\w+)\s*:\s*(.*)", line)
            if message and message.group(1) in xs and message.group(3) in xs:
                src, typ, dst, label = message.groups()
                if src == dst:
                    cell(root, f"self-{idx}", label, xs[src] + 12, y, step - 22, 48, "rounded=1;whiteSpace=wrap;html=1;fillColor=#F5F8FC;strokeColor=#6B7D93;fontSize=12;")
                else:
                    ax = xs[src]
                    bx = xs[dst]
                    for prefix, x in (("a", ax), ("b", bx)):
                        cell(root, f"{prefix}{idx}", "", x - 1, y + 22, 2, 2, "opacity=0;strokeColor=none;fillColor=none;")
                    edge(root, f"msg-{idx}", f"a{idx}", f"b{idx}", label, "#1769AA", typ == "-->>")
                y += 60
                continue
            note = re.match(r"Note\s+over\s+[^:]+:\s*(.*)", line)
            if note:
                cell(root, f"note-{idx}", note.group(1), 60, y, width - 120, 40, "rounded=1;whiteSpace=wrap;html=1;fillColor=#F2F4F8;strokeColor=#B9C7D5;fontSize=12;align=left;spacingLeft=8;")
                y += 52
    return build, width, max(height, 250 + len(actions) * 70)


def main():
    cvca = DOCS / "context/cvca.md"
    save(DOCS / "context/iHanoi_Alert_CVCA_reconstructed.drawio", [(cvca_page(cvca, 1), "CVCA BEFORE", 1700, 1100), (cvca_page(cvca, 0), "CVCA AFTER", 1700, 1100)])
    save(DOCS / "context/iHanoi_Alert_Context_reconstructed.drawio", [(context_page(DOCS / "context/context-diagram.md"), "Context", 1900, 1100)])
    save(DOCS / "use-case/iHanoi_Alert_Use_Case_reconstructed.drawio", [(use_case_page(DOCS / "use-case/use-case-diagram.md"), "Use Cases", 1900, 1550)])
    for num in range(1, 18):
        path = DOCS / f"use-case/SD-UC-{num:02}.md"
        mermaid = blocks(path)[0]
        title = path.read_text(encoding="utf-8").splitlines()[0].lstrip("# ")
        fn, width, height = sequence_page(mermaid, title)
        save(DOCS / f"use-case/drawio/SD-UC-{num:02}.drawio", [(fn, title, width, height)])
    legacy = blocks(DOCS / "use-case/legacy-orchestration-SQ-01-19.md")
    pages = []
    for mermaid, title in zip(legacy, ("Legacy UC-01 basic", "Legacy aggregate SQ-01 to SQ-19")):
        fn, width, height = sequence_page(mermaid, title)
        pages.append((fn, title, width, height))
    save(DOCS / "use-case/iHanoi_Alert_Sequence_legacy_reconstructed.drawio", pages)
    print("Generated 21 editable .drawio files from Markdown (CVCA, context, UC, 17 SD, legacy).")


if __name__ == "__main__":
    main()
