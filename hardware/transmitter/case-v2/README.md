# Transmitter case v2

Flat, printable console box for the transmitter, modelled in SolidCraft. Later
it will bolt onto a strap-carried tray (four M4 inserts in the bottom).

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

## Design rules

Decided by the owner; keep them when you change the case.

- A flat box without grips. All controls sit in flat plates.
- Two top plates, left and right, with the seam in the middle. Nothing crosses
  the seam. Each stick sits in the middle of its plate.
- Buttons above the sticks, so that a belly cannot press them.
- Display housing in the middle at the rear, flush with the back, tilted 15°.
  The four nav keys sit below the screen, evenly spread.
- Socket head cap screws, sunk flush. No countersunk screws, no alignment pins.
- Every part fits a 200 x 200 mm bed.
- The bottom stays flat. The tray must fit later without changes to the case.
- The battery pack stays as bought. Its plug goes straight into the main PCB.
- Not wanted: emergency stop, sun visor, external SMA antenna, swappable
  control panels. A transport lid may follow later.

The case will hang on the four M4 inserts. Their bosses are part of
the bottom plate, not separate pieces.

## Fixed sizes from outside

| Part | Position |
|---|---|
| Main PCB, 78 x 64 mm | rear left; USB-C and microSD go through the rear wall |
| Battery box | in front of the main PCB; the battery connector reaches through a slot in its wall |
| Space for the IO PCB, 78 x 80 x 14 mm with connectors | right half |
| Power button and antenna | left side wall |

`case_params.py` gives the allowed range next to each driving parameter:
panel width 248 to 280 mm, panel depth 185 to 195 mm, display tilt 12 to 25°.
The tests check both ends.
