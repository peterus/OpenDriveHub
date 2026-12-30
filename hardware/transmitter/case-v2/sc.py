"""Small helpers around solidcraft-cli: write a command script, run one, build the design.

    python3 build.py && python3 sc.py        # build.json -> case_v2.json, prints what is wrong
    python3 sc.py --compare committed.json   # does case_v2.json match another build of it?
"""

import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
DESIGN = HERE / "case_v2.json"
INSPECT = {"command": "document.inspect", "params": {"measure": True}}


class Script:
    """A list of SolidCraft commands. Names must be unique: SolidCraft takes the first match."""

    def __init__(self) -> None:
        self.commands: list[dict] = []
        self._names: set[tuple[str, str]] = set()

    def cmd(self, command: str, /, **params) -> None:
        if command.startswith(("solid.", "sketch.create")):
            for key in ("name", "body_name"):
                if key in params:
                    if (key, params[key]) in self._names:
                        raise ValueError(f"{key} used twice: {params[key]}")
                    self._names.add((key, params[key]))
        self.commands.append({"command": command, "params": params})

    def rounded_rectangle(self, sketch: str, width: str, height: str, bottom: str, radius: str, start: tuple,
                          offset: str | None = None) -> None:
        """Fully dimensioned rounded rectangle on XY, symmetric about the y axis, its bottom edge `bottom`
        below the origin. `start` = (left, bottom, right, top) is where the solver begins."""
        left, low, right, top = start
        plane = {"plane": "XY", "name": sketch}
        if offset:
            plane["offset"] = offset
        self.cmd("sketch.create", **plane)
        self.cmd("sketch.rectangle.two_point", p0=[left, low], p1=[right, top])
        self.cmd("sketch.constraint.symmetry", a="p1", b="p2", line="y")
        for entities, kind, value in ((["l4", "l2"], "distance", width), (["origin", "l1"], "distance", bottom),
                                      (["l4"], "length", height)):
            self.cmd("sketch.dimension", entities=entities, type=kind, value=value)
        self.cmd("sketch.fillet", points=["p1", "p2", "p3", "p4"], radius=radius)
        self.cmd("sketch.finish")

    def save(self, path: Path) -> None:
        path.write_text(json.dumps({"commands": self.commands}, indent=1))


def run(commands: list, design: Path | None = None, save: Path | None = None) -> list:
    """Run commands in one session (on `design` if given); the result of each. Raises on a failure."""
    with TemporaryDirectory() as tmp:
        script = Path(tmp) / "script.json"
        script.write_text(json.dumps({"commands": commands}))
        args = ["solidcraft-cli", "run", script, "--results"]
        args += ["--in", design] if design else []
        args += ["--save", save] if save else []
        done = subprocess.run(args, capture_output=True, text=True)
    if done.returncode:
        raise RuntimeError(done.stderr.strip()[-2000:])
    return json.loads(done.stdout)


def problems(inspection: dict) -> list[str]:
    """Failed or warned features and sketches that are not fully constrained."""
    out = [f'{f["name"]}: {f.get("error") or f.get("warning")}' for f in inspection["timeline"]
           if f.get("error") or f.get("warning")]
    out += [f'sketch {s["name"]}: dof {s["dof"]}, {s["status"]}' for s in inspection.get("sketches", [])
            if s["dof"] or s["status"] != "solved"]
    return out


def build(save: Path = DESIGN) -> list[str]:
    """Build the design from build.json and save it; its problems."""
    commands = json.loads((HERE / "build.json").read_text())["commands"]
    return problems(run([*commands, INSPECT], save=save)[-1])


def differences(a, b, path: str = "") -> list[str]:
    """Where two saved designs differ. Numbers may be off by rounding: another CPU solves a sketch to
    slightly different last digits."""
    if isinstance(a, dict) and isinstance(b, dict) and a.keys() == b.keys():
        return [d for k in a for d in differences(a[k], b[k], f"{path}/{k}")]
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return [d for i, (x, y) in enumerate(zip(a, b)) for d in differences(x, y, f"{path}/{i}")]
    numbers = all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in (a, b))
    if a == b or (numbers and abs(a - b) <= 1e-6):
        return []
    return [f"{path}: {str(a)[:80]} != {str(b)[:80]}"]


if __name__ == "__main__":
    if sys.argv[1:2] == ["--compare"]:
        found = differences(json.loads(Path(sys.argv[2]).read_text()), json.loads(DESIGN.read_text()))
        print("\n".join(found[:40]) or "same design")
        sys.exit(bool(found))
    bad = build()
    print("\n".join(bad) or "design is clean")
    sys.exit(bool(bad))
