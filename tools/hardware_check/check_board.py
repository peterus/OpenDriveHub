#!/usr/bin/env python3
#
# Copyright (C) 2026 Peter Buchegger
#
# This file is part of OpenDriveHub.
#
# OpenDriveHub is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# OpenDriveHub is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with OpenDriveHub. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
"""Check a KiCad board: ERC, DRC with schematic parity, BOM fields, 3D
models, SPICE model sources, fabrication outputs and simulations.

The rules for a board live in ``ci.yaml`` next to its ``.kicad_pro``.
Run it locally the same way CI does:

    python3 tools/hardware_check/check_board.py hardware/transmitter/pcb/main

Exit code 0 when every check passes, 1 otherwise.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET  # parses only the netlist kicad-cli just wrote
from pathlib import Path

import yaml

CHECKS = ("erc", "drc", "bom", "models3d", "spice_sources", "fab", "sim")


# ── Results ────────────────────────────────────────────────────────────────


class Results:
    def __init__(self):
        self.rows = []  # (check, item, value, limit, ok, note)

    def add(self, check, item, value, limit, ok, note=""):
        self.rows.append((check, item, value, limit, ok, note))
        mark = "PASS" if ok else "FAIL"
        extra = f"  ({note})" if note else ""
        print(f"  [{mark}] {check}: {item} = {value}  limit {limit}{extra}")

    @property
    def failed(self):
        return [r for r in self.rows if not r[4]]

    def markdown(self, title):
        lines = [f"### {title}", "", "| | Check | Item | Value | Limit | Note |", "|---|---|---|---|---|---|"]
        for check, item, value, limit, ok, note in self.rows:
            lines.append(f"| {'✅' if ok else '❌'} | {check} | {item} | {value} | {limit} | {note} |")
        lines.append("")
        lines.append(f"**{len(self.rows) - len(self.failed)} passed, {len(self.failed)} failed**")
        return "\n".join(lines) + "\n"


def run(cmd, cwd=None, check=True):
    print("  $ " + " ".join(str(c) for c in cmd))
    proc = subprocess.run([str(c) for c in cmd], cwd=cwd, capture_output=True, text=True)
    if check and proc.returncode != 0:
        print(proc.stdout)
        print(proc.stderr, file=sys.stderr)
        raise RuntimeError(f"command failed ({proc.returncode}): {cmd[0]}")
    return proc


# ── Allowed violations ─────────────────────────────────────────────────────


def allowed(violation, allowlist):
    """Return the reason when a violation is on the allow list."""
    texts = [violation.get("description", "")] + [i.get("description", "") for i in violation.get("items", [])]
    for entry in allowlist:
        if entry["type"] != violation["type"]:
            continue
        ref = entry.get("ref")
        if ref and not any(re.search(rf"\b{re.escape(ref)}\b", t) for t in texts):
            continue
        return entry["reason"]
    return None


def check_violations(res, check, violations, allowlist):
    real = []
    for v in violations:
        reason = allowed(v, allowlist)
        items = ", ".join(i.get("description", "") for i in v.get("items", []))
        if reason:
            res.add(check, f"{v['type']}: {items}", v["severity"], "allowed", True, reason)
        else:
            real.append(v)
            res.add(check, f"{v['type']}: {items}", v["severity"], "none", False, v.get("description", ""))
    return real


# ── ERC / DRC ──────────────────────────────────────────────────────────────


def check_erc(ctx, res):
    report = ctx.out / "erc.json"
    run([ctx.kicad, "sch", "erc", "--format", "json", "--severity-all", "-o", report, ctx.sch])
    data = json.loads(report.read_text())
    violations = [v for sheet in data["sheets"] for v in sheet["violations"]]
    real = check_violations(res, "erc", violations, ctx.cfg.get("erc", {}).get("allow", []))
    res.add("erc", "violations (not allowed)", len(real), "0", not real)


def check_drc(ctx, res):
    report = ctx.out / "drc.json"
    run([ctx.kicad, "pcb", "drc", "--format", "json", "--severity-all", "--schematic-parity", "-o", report, ctx.pcb])
    data = json.loads(report.read_text())
    allow = ctx.cfg.get("drc", {}).get("allow", [])
    real = check_violations(res, "drc", data["violations"], allow)
    res.add("drc", "violations (not allowed)", len(real), "0", not real)
    unconnected = data["unconnected_items"]
    res.add("drc", "unconnected items", len(unconnected), "0", not unconnected)
    parity = check_violations(res, "drc", data["schematic_parity"], allow)
    res.add("drc", "schematic parity issues", len(parity), "0", not parity)


# ── BOM fields and simulation sources ──────────────────────────────────────


def netlist_components(ctx):
    path = ctx.out / "netlist.xml"
    if not path.exists():
        run([ctx.kicad, "sch", "export", "netlist", "--format", "kicadxml", "-o", path, ctx.sch])
    root = ET.parse(path).getroot()
    comps = []
    for c in root.iter("comp"):
        props = {p.get("name"): p.get("value") for p in c.findall("property")}
        fields = {f.get("name"): (f.text or "").strip() for f in c.findall("fields/field")}
        fields["Value"] = (c.findtext("value") or "").strip()
        src = c.find("libsource")
        comps.append(
            {
                "ref": c.get("ref"),
                "lib": f"{src.get('lib')}:{src.get('part')}",
                "fields": fields,
                "in_bom": "exclude_from_bom" not in props,
                "on_board": "exclude_from_board" not in props,
                "footprint": (c.findtext("footprint") or "").strip(),
            }
        )
    return comps


def check_bom(ctx, res):
    cfg = ctx.cfg.get("bom", {})
    required = cfg.get("required_fields", ["MPN", "Manufacturer"])
    exempt = {(e["ref"], e["field"]): e["reason"] for e in cfg.get("exempt", [])}
    missing_total = 0
    count = 0
    for c in netlist_components(ctx):
        if not c["in_bom"]:
            continue
        count += 1
        for field in required:
            if c["fields"].get(field):
                continue
            reason = exempt.get((c["ref"], field))
            if reason:
                res.add("bom", f"{c['ref']} {field}", "missing", "allowed", True, reason)
            else:
                missing_total += 1
                res.add("bom", f"{c['ref']} {field}", "missing", "required", False)
        if c["on_board"] and not c["footprint"]:
            missing_total += 1
            res.add("bom", f"{c['ref']} footprint", "missing", "required", False)
    res.add("bom", f"BOM parts with {', '.join(required)} and footprint", f"{count} parts, {missing_total} missing", "0 missing", missing_total == 0)


def check_spice_sources(ctx, res):
    bad = 0
    count = 0
    for c in netlist_components(ctx):
        if not c["lib"].startswith("Simulation_SPICE:"):
            continue
        count += 1
        if c["in_bom"] or c["on_board"]:
            bad += 1
            res.add("spice_sources", c["ref"], f"in_bom={c['in_bom']} on_board={c['on_board']}", "off BOM and board", False)
    res.add("spice_sources", "simulation sources off BOM and board", f"{count} sources, {bad} wrong", "0 wrong", bad == 0)

    # Third-party models need a .source.json and a README row; own models an SPDX line.
    models = ctx.board_dir / "sim" / "models"
    if not models.is_dir():
        return
    readme = (models / "README.md").read_text() if (models / "README.md").exists() else ""
    for f in sorted(models.iterdir()):
        if f.suffix not in (".lib", ".txt", ".cir", ".mod", ".sub") and not f.name.endswith(".lib"):
            continue
        head = f.read_text(errors="replace")[:2000]
        own = "SPDX-License-Identifier" in head
        sourced = (models / (f.name + ".source.json")).exists()
        listed = f"`{f.name}`" in readme
        ok = listed and (own or sourced)
        what = "own (SPDX)" if own else ("third-party (.source.json)" if sourced else "no SPDX and no .source.json")
        res.add("spice_sources", f"model {f.name}", what + ("" if listed else ", not in README"), "SPDX or .source.json, listed in README", ok)


# ── 3D models ──────────────────────────────────────────────────────────────


def check_models3d(ctx, res):
    text = ctx.pcb.read_text()
    missing = 0
    without = []
    checked = 0
    for m in re.finditer(r'\n\t\(footprint "([^"]+)"', text):
        start = m.start() + 1
        depth, i, quoted = 0, start, False
        while True:
            ch = text[i]
            if quoted:
                if ch == "\\":
                    i += 1
                elif ch == '"':
                    quoted = False
            elif ch == '"':
                quoted = True
            elif ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    break
            i += 1
        block = text[start : i + 1]
        ref = re.search(r'\(property "Reference" "([^"]+)"', block)
        ref = ref.group(1) if ref else "?"
        attr = re.search(r"\n\t\t\(attr ([^)]*)\)", block)
        attrs = attr.group(1).split() if attr else []
        paths = re.findall(r'\(model "([^"]+)"', block)
        if "board_only" in attrs or "exclude_from_bom" in attrs:
            continue
        if not paths:
            without.append(ref)
            continue
        for p in paths:
            if "${KIPRJMOD}" not in p:
                continue  # stock KiCad library model, not part of this repo
            checked += 1
            resolved = Path(p.replace("${KIPRJMOD}", str(ctx.board_dir))).resolve()
            if not resolved.exists():
                missing += 1
                res.add("models3d", f"{ref} {p}", "file missing", "exists", False)
    exempt = {e["ref"]: e["reason"] for e in ctx.cfg.get("models3d", {}).get("exempt", [])}
    for ref in without:
        if ref in exempt:
            res.add("models3d", f"{ref} has no 3D model", "none", "allowed", True, exempt[ref])
        else:
            res.add("models3d", f"{ref} has no 3D model", "none", "model required", False)
    real_without = [r for r in without if r not in exempt]
    res.add("models3d", "project 3D model files present", f"{checked} checked, {missing} missing", "0 missing", missing == 0)
    res.add("models3d", "BOM footprints without 3D model", len(real_without), "0", not real_without)


# ── Fabrication outputs ────────────────────────────────────────────────────


def check_fab(ctx, res):
    fab = ctx.out / "fab"
    fab.mkdir(parents=True, exist_ok=True)
    steps = [
        ("gerbers", [ctx.kicad, "pcb", "export", "gerbers", "-o", fab / "gerbers", ctx.pcb]),
        ("drill", [ctx.kicad, "pcb", "export", "drill", "--generate-map", "-o", str(fab / "gerbers") + "/", ctx.pcb]),
        ("positions", [ctx.kicad, "pcb", "export", "pos", "--format", "csv", "--units", "mm", "-o", fab / "positions.csv", ctx.pcb]),
        ("bom", [ctx.kicad, "sch", "export", "bom", "--fields", "Reference,Value,Footprint,MPN,Manufacturer,Mouser,${QUANTITY}", "--group-by", "Value,Footprint,MPN", "--exclude-dnp", "-o", fab / "bom.csv", ctx.sch]),
        ("schematic pdf", [ctx.kicad, "sch", "export", "pdf", "-o", fab / "schematic.pdf", ctx.sch]),
    ]
    (fab / "gerbers").mkdir(exist_ok=True)
    for name, cmd in steps:
        proc = run(cmd, check=False)
        res.add("fab", name, "ok" if proc.returncode == 0 else f"exit {proc.returncode}", "exit 0", proc.returncode == 0, proc.stderr.strip()[-200:] if proc.returncode else "")
    gerbers = list((fab / "gerbers").glob("*.g*"))
    res.add("fab", "gerber and drill files", len(gerbers), "> 0", len(gerbers) > 0)


# ── Simulation ─────────────────────────────────────────────────────────────

SI = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "µ": 1e-6, "m": 1e-3, "k": 1e3, "meg": 1e6, "g": 1e9}


def si(value):
    if value is None or isinstance(value, (int, float)):
        return value
    m = re.fullmatch(r"\s*([-+]?[\d.]+(?:e[-+]?\d+)?)\s*(meg|[fpnuµmkg])?\s*[a-zA-Z]*\s*", str(value), re.I)
    if not m:
        raise ValueError(f"not a number: {value}")
    return float(m.group(1)) * SI.get((m.group(2) or "").lower(), 1)


def fmt(v):
    if v is None:
        return "–"
    if v == 0:
        return "0"
    for suffix, scale in (("", 1), ("m", 1e-3), ("µ", 1e-6), ("n", 1e-9), ("p", 1e-12)):
        if abs(v) >= scale:
            return f"{v / scale:.4g}{suffix}"
    return f"{v:.3g}"


def apply_sets(netlist, sets):
    """Override element values by reference: sources take the rest of the
    line after their two nodes, passives their value."""
    lines = netlist.splitlines()
    for ref, value in (sets or {}).items():
        pattern = re.compile(rf"^{re.escape(ref)}\s", re.I)
        hits = [i for i, l in enumerate(lines) if pattern.match(l)]
        if not hits:
            raise KeyError(f"set: no element {ref} in the netlist")
        for i in hits:
            tokens = lines[i].split()
            lines[i] = " ".join(tokens[:3] + [str(value)])
    return "\n".join(lines)


def check_sim(ctx, res):
    cfg = ctx.cfg.get("simulation")
    if not cfg:
        return
    if not shutil.which(ctx.ngspice):
        res.add("sim", "ngspice", "not found", "installed", False)
        return
    simdir = ctx.out / "sim"
    simdir.mkdir(parents=True, exist_ok=True)
    base_path = simdir / "base.cir"
    run([ctx.kicad, "sch", "export", "netlist", "--format", "spice", "-o", base_path, ctx.sch])
    base = re.sub(r"^\.end\s*$", "", base_path.read_text(), flags=re.M | re.I)
    (simdir / ".spiceinit").write_text(f"set ngbehavior={cfg.get('compat', 'ltpsa')}\n")

    for test in cfg["tests"]:
        cases = test.get("cases") or [{"name": ""}]
        for case in cases:
            name = test["name"] + (f"/{case['name']}" if case.get("name") else "")
            sets = {**test.get("set", {}), **case.get("set", {})}
            extra = test.get("extra", []) + case.get("extra", [])
            limits = {**test.get("limits", {}), **case.get("limits", {})}
            options = case.get("options", test.get("options"))
            analysis = case.get("analysis", test["analysis"])
            kind = analysis.split()[0].lower()
            deck = apply_sets(base, sets)
            deck += "\n" + "\n".join(extra) + "\n"
            if options:
                deck += f".options {options}\n"
            deck += ".control\nset noaskquit\n" + analysis + "\n"
            measures = {**test["measures"], **case.get("measures", {})}
            for mname, spec in measures.items():
                deck += f"meas {kind} {mname} {spec}\n"
            deck += "quit\n.endc\n.end\n"
            cir = simdir / (name.replace("/", "__") + ".cir")
            cir.write_text(deck)
            proc = run([ctx.ngspice, "-b", cir.name], cwd=simdir, check=False)
            (simdir / (cir.stem + ".log")).write_text(proc.stdout + proc.stderr)
            values = {}
            for line in (proc.stdout + proc.stderr).splitlines():
                m = re.match(r"^\s*(\w+)\s*=\s*([-+]?[\d.]+(?:e[-+]?\d+)?)", line, re.I)
                if m and m.group(1).lower() in {k.lower() for k in measures}:
                    values[m.group(1).lower()] = float(m.group(2))
            for mname in measures:
                value = values.get(mname.lower())
                limit = limits.get(mname)
                if limit is None:
                    res.add("sim", f"{name} {mname}", fmt(value), "(info)", value is not None, "measured only")
                    continue
                lo, hi = (si(limit[0]) if limit[0] is not None else None), (si(limit[1]) if limit[1] is not None else None)
                ok = value is not None and (lo is None or value >= lo) and (hi is None or value <= hi)
                lim = f"{fmt(lo) if lo is not None else '−∞'} … {fmt(hi) if hi is not None else '∞'}"
                note = "" if value is not None else "measure failed, see the log artifact"
                res.add("sim", f"{name} {mname}", fmt(value), lim, ok, note)


# ── Main ───────────────────────────────────────────────────────────────────


class Context:
    pass


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("board_dir", type=Path, help="folder with the .kicad_pro and ci.yaml")
    ap.add_argument("--kicad-cli", default=os.environ.get("KICAD_CLI", "kicad-cli"))
    ap.add_argument("--ngspice", default=os.environ.get("NGSPICE", "ngspice"))
    ap.add_argument("--out", type=Path, help="output folder (default build/hardware-check/<board>)")
    ap.add_argument("--config", type=Path, help="rules file (default ci.yaml in board_dir)")
    ap.add_argument("--only", help="comma-separated subset of: " + ", ".join(CHECKS))
    args = ap.parse_args()

    ctx = Context()
    ctx.board_dir = args.board_dir.resolve()
    pros = list(ctx.board_dir.glob("*.kicad_pro"))
    if len(pros) != 1:
        sys.exit(f"expected one .kicad_pro in {ctx.board_dir}, found {len(pros)}")
    ctx.pro = pros[0]
    ctx.sch = ctx.pro.with_suffix(".kicad_sch")
    ctx.pcb = ctx.pro.with_suffix(".kicad_pcb")
    ctx.cfg = yaml.safe_load((args.config or ctx.board_dir / "ci.yaml").read_text()) or {}
    ctx.kicad = args.kicad_cli
    ctx.ngspice = args.ngspice
    name = ctx.board_dir.relative_to(Path.cwd()).as_posix() if ctx.board_dir.is_relative_to(Path.cwd()) else ctx.board_dir.name
    ctx.out = (args.out or Path("build/hardware-check") / name.replace("/", "_")).resolve()
    ctx.out.mkdir(parents=True, exist_ok=True)

    selected = args.only.split(",") if args.only else list(CHECKS)
    res = Results()
    for check in CHECKS:
        if check not in selected:
            continue
        print(f"\n== {check} ==")
        try:
            globals()[f"check_{check}"](ctx, res)
        except Exception as e:  # report and go on with the next check
            res.add(check, "check ran", "error", "no error", False, str(e)[:300])

    summary = res.markdown(f"Hardware check: {name}")
    (ctx.out / "summary.md").write_text(summary)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as f:
            f.write(summary)
    print(f"\n{len(res.rows) - len(res.failed)} passed, {len(res.failed)} failed. Outputs: {ctx.out}")
    sys.exit(1 if res.failed else 0)


if __name__ == "__main__":
    main()
