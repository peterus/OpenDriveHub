# Transmitter case v2

Flat, printable console box for the transmitter, modelled in SolidCraft. It is
meant to replace the OpenSCAD case in `../case/` once it has been printed and
accepted. Later it will bolt onto a strap-carried tray (four M4 inserts in the
bottom).

![Case](images/hero.png)

| Inside, with the main PCB | Rear |
|---|---|
| ![Inside](images/inside.png) | ![Rear](images/rear.png) |

![Exploded view](images/exploded.png)

The sticks, levers and knobs in the pictures are simple stand-ins. The blue box
is the space kept free for the IO PCB, which is not designed yet.

## Size and parts

Outside 256 x 196 x 49 mm, about 86 mm high at the display housing. Every
printed part fits a 200 x 200 mm bed.

| Printed part | Qty |
|---|---|
| Corner cap | 4 |
| Front, rear, left and right profile | 1 each |
| Top plate, left and right | 1 each |
| Bottom, left and right | 1 each |
| Display housing | 1 |
| Display bar (both are the same) | 2 |
| Battery hatch | 1 |

| Fastener | Qty | Where |
|---|---|---|
| Socket head cap screw M3 x 6 (ISO 4762) | 50 | plates, bottom, battery hatch, display bars |
| Socket head cap screw M3 x 10 | 4 | display housing, from below |
| Socket head cap screw M2.5 x 14 | 8 | joysticks |
| Socket head cap screw M2 x 6 | 10 | main and IO PCB, nav key carrier |
| Heat-set insert M3 x 4 | 50 | |
| Heat-set insert M2 x 4 | 10 | |
| Heat-set insert M4 x 8 | 4 | tray interface |

`fasteners.py` has the list; `python3 -c "import fasteners; print(fasteners.bom())"`
prints it.

## Files

| File | Content |
|---|---|
| `case_params.py` | every number |
| `layout.py` | where everything sits |
| `fasteners.py` | screws, inserts, nuts |
| `build.py` | writes the SolidCraft command script `build.json` |
| `sc.py` | runs `solidcraft-cli`, builds the design |
| `case_v2.json` | the design; opens in SolidCraft |
| `exploded.py` | renders the exploded view |
| `tests/` | layout rules, collisions, holes, parameter ranges, the real PCB in the case |

Rebuild (needs [`solidcraft-cli`](https://github.com/tangency-labs/solidcraft)
0.30.1, the version the design is checked with):

    python3 build.py && python3 sc.py

Run all tests (about 10 minutes): `tests/run_all.sh`. CI runs them for
every change to the case, see `.github/workflows/case.yml`.

## Open

- Not printed yet.
- Placeholders until the part is bought: power button (12 mm panel mount),
  antenna, illuminated buttons, M4 insert size.
- The display cable has to be longer than the 47 mm between the two
  connectors, so that the top can be lifted off. The main PCB docs ask for
  50 mm at most.

Design and decisions: `docs/superpowers/specs/2026-11-09-transmitter-case-v2-design.md`.
