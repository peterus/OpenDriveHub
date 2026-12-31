---
name: kicad-hardware
description: Use when editing .kicad_sch / .kicad_pcb / .kicad_pro files or designing PCBs in hardware/*/pcb/.
---

# KiCad hardware in OpenDriveHub

## Rules

1. **Never write `.kicad_sch` or `.kicad_pcb` files directly**, neither with a
   text editor nor with a script (this includes `pcbnew` Python scripts).
   Change them only through KiCad: its API or MCP tools, or `kicad-cli`. If
   these are not available, say so and stop.
2. **A change is done when** ERC is clean, DRC with schematic parity is clean,
   and you have looked at a rendered picture of it. Report every warning you
   leave in, with the reason.
3. **Use the KiCad version the boards are saved with** (`KICAD_VERSION` in
   `.github/workflows/hardware.yml`). Older versions cannot open the files.
4. **The user decides** on parts, connectors, board outline and anything that
   costs money.

## Before you start

Read the design documents of the board, in `pcb/<board>/docs/design/`:

| File | Content |
|---|---|
| `requirements.md` | what the board has to do |
| `architecture.md` | blocks, power, interfaces, pin map |
| `parts.md` | every part with its order number |
| `board.md` | outline, rules, placement, routing, open points |
| `decisions.md` | what was decided and why |
| `simulation.md` | circuit simulations and their limits |
| `testing.md` | equipment and first steps for testing the first board |

`docs/parts/<MPN>/notes.md` has the datasheet facts of the main parts. Datasheet
values in the documents carry their source; keep it that way.

Update these documents in the same change as the design. They describe the
current state only. Remove what no longer applies; Git keeps the history.

## Check

```bash
python3 tools/hardware_check/check_board.py hardware/transmitter/pcb/<board> --kicad-cli <path>
```

It runs ERC, DRC, BOM, 3D model, fabrication and simulation checks, the same as
CI. Details: `tools/hardware_check/README.md`. A new board needs a `ci.yaml` next to its
`.kicad_pro`.

Pictures to look at:

```bash
kicad-cli sch export pdf board.kicad_sch -o board.pdf
kicad-cli pcb render board.kicad_pcb -o top.png --side top --quality high
```

## Libraries

Look for a part in this order: KiCad's own libraries, the manufacturer's KiCad
library, SnapEDA or similar, a drawing of your own. Our own symbols and
footprints are in `symbols/` and `footprints/` at the top of the repository and
are registered in the project's `sym-lib-table` and `fp-lib-table`. Compare
pads and pin numbers with the datasheet before use.

## Common mistakes

- Power net without a `PWR_FLAG` at its source.
- IC supply pin without its 100 nF capacitor.
- I²C bus without pull-ups, or with more than one pair.
- Unused logic inputs left open.
- Track width of a supply line left at the default.
- Zones not filled before DRC.

## Fit in the case

After a change of the outline, a connector or a tall part, run
`hardware/transmitter/case/tests/test_pcb_fit.py`. It exports the saved board
to STEP and checks it in the case, see `hardware/transmitter/README.md`.
