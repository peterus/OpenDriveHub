# Hardware check

`check_board.py` checks a KiCad board and runs its simulations. CI runs it
for every board that has a `ci.yaml` next to its `.kicad_pro`
(`.github/workflows/hardware.yml`); run it locally the same way before you
push.

## What it checks

| Check | Passes when |
|---|---|
| `erc` | KiCad's ERC reports nothing (all severities) that `ci.yaml` does not allow |
| `drc` | DRC with schematic parity reports nothing that is not allowed, no unconnected items, no parity issues |
| `bom` | Every part in the BOM has the fields in `bom.required_fields` and a footprint |
| `models3d` | Every BOM footprint has a 3D model; every project model file (`${KIPRJMOD}`) exists |
| `spice_sources` | Simulation sources are off the BOM and the board; every file in `sim/models/` is our own (SPDX line) or third-party with a `.source.json`, and listed in that folder's README |
| `fab` | Gerbers, drill files, positions, BOM and schematic PDF can be generated (CI keeps them as the `hardware-check` artifact) |
| `sim` | Every measure of every test in `ci.yaml` lies inside its limits |

Allowed violations and exemptions in `ci.yaml` each need a `reason`.

## Simulations

The schematic is the single source of truth: the check exports its SPICE
netlist with `kicad-cli sch export netlist --format spice` and runs ngspice on
it. A test in `ci.yaml` names the analysis, values to override (`set`: a
source takes everything after its nodes, a passive its value), extra netlist
lines (`extra`), ngspice `meas` statements and limits (`[min, max]`, `null`
for open, SI suffixes allowed). `cases` repeat a test with other values; a
case may override `set`, `limits` and `measures`. Node names are the
schematic's net names (ngspice reads them in lower case).

Limits come from requirements and datasheets, not from today's results.
The decks and ngspice logs land in `build/hardware-check/<board>/sim/`.

## Running it locally

Needs Python 3 with PyYAML, ngspice and the KiCad the boards are saved with
(`KICAD_VERSION` in the workflow; Backplane's KiCad here):

```bash
python3 tools/hardware_check/check_board.py hardware/transmitter/pcb/main \
    --kicad-cli ~/.backplane/hub/kicad/10.99.0-bp.13.5/bin/kicad-cli
python3 tools/hardware_check/check_board.py hardware/transmitter/pcb/main --only erc,drc
```

The summary is in `build/hardware-check/<board>/summary.md`.

## KiCad version

The boards are saved by Backplane's build of KiCad master, whose file formats
are newer than any KiCad release. CI downloads the same build from
[Backplane_KiCad releases](https://github.com/BackplaneWorks/Backplane_KiCad/releases)
(GPL-3.0, SHA-256 checked) and caches it. When the boards are saved with a
newer version, raise `KICAD_VERSION` in `.github/workflows/hardware.yml` and
`.github/workflows/case.yml`;
otherwise the check fails with "created with a more recent version".
