# Transmitter case

Flat, printable console box for the transmitter, modelled in SolidCraft. Later
it will bolt onto a strap-carried tray (four M4 inserts in the bottom).

![Case](images/hero.png)

| Inside, with the main PCB | Rear |
|---|---|
| ![Inside](images/inside.png) | ![Rear](images/rear.png) |

Top plates from below. The cable channels are shown in orange:

![Top plates from below](images/lid.png)

![Exploded view](images/exploded.png)

The sticks, levers and knobs in the pictures are simple stand-ins.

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
| Socket head cap screw M2 x 6 | 13 | main PCB (11), nav key carrier (2) |
| Heat-set insert M3 x 4 | 50 | |
| Heat-set insert M2 x 4 | 13 | |
| Heat-set insert M4 x 8 | 4 | tray interface |

`fasteners.py` has the list; `python3 -c "import fasteners; print(fasteners.bom())"`
prints it.

## Files

| File | Content |
|---|---|
| `case_params.py` | sizes of the case and of the bought parts |
| `layout.py` | where everything sits, screws and cable opening included |
| `fasteners.py` | screws, inserts, nuts |
| `build.py` | writes the SolidCraft command script `build.json` |
| `sc.py` | runs `solidcraft-cli`, builds the design |
| `case.json` | the design; opens in SolidCraft |
| `export.py` | writes the print files |
| `main_pcb.py` | exports the main PCB as STEP for the fit test |
| `exploded.py` | renders the exploded view |
| `tests/` | layout rules, collisions, holes, parameter ranges, the real PCB in the case |

Rebuild (needs [`solidcraft-cli`](https://github.com/tangency-labs/solidcraft)
0.30.1, the version the design is checked with):

    python3 build.py && python3 sc.py

Run all tests (about 11 minutes on six cores, needs `kicad-cli` too): `tests/run_all.sh`. CI runs them for
every change to the case, see `.github/workflows/case.yml`.

## Print files

    python3 export.py

writes one STL per printed part and `case.step` (the whole case, for other CAD
programs) to `export/`. Each STL already lies the way it is printed: plates and
display housing face down, profiles on their outer face, bottom halves and
hatch on their outside, caps standing. Print `display_bar_print_2x.stl` twice,
everything else once.

`cable_channel_test.stl` is not a part of the case: a small piece of the right
top plate, 2 mm thick, to try the cable channel before a whole plate is printed.

The files are not in Git. CI makes them for every change to the case (artifact
`case-print-files` of the workflow run). Pushing a tag `case-v*`, for example
`case-v0.1`, publishes them as a GitHub release once all checks have passed.

Material and slicer settings are open until the first print.

## Open

- Not printed yet.
- Placeholders until the part is bought: power button (12 mm panel mount),
  antenna, illuminated buttons, M4 insert size.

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
- Channels under the top plates lead the cables of the controls to the main PCB,
  where each one hangs down to its plug. They guide the cables, they are no
  strain relief: noses keep the cables in, there are no ties. To take a plate
  off, only the plugs are pulled.
- The battery pack stays as bought. Its plug goes straight into the main PCB.
- Not wanted: emergency stop, sun visor, external SMA antenna, swappable
  control panels. A transport lid may follow later.

The case will hang on the four M4 inserts. Their bosses are part of
the bottom plate, not separate pieces.

## Fixed sizes from outside

| Part | Position |
|---|---|
| Main PCB, 150 x 64 mm | rear middle, on 11 supports: 7 on the bottom, 4 on the ledge of the rear profile; USB-C and microSD go through the rear wall |
| Battery box | in front of the main PCB; the battery connector reaches through a slot in its wall |
| Power button and antenna | left side wall |
| Cable channels, 9 mm deep | under each top plate: one behind the buttons, one between encoder and toggle switches; both lead to the channel over the plugs of the main PCB |
| Display cable, 100 mm | 46 mm straight between the two connectors; the rest is slack to lift the top off |

`case_params.py` gives the allowed range next to each driving parameter:
panel width 248 to 280 mm, panel depth 185 to 195 mm, display tilt 12 to 25°.
Case height 44 to 51 mm.
The tests check both ends.
Change the height in `case_params.py` and rebuild; changing it in the finished
design keeps SolidCraft 0.30.1 busy for many minutes.
