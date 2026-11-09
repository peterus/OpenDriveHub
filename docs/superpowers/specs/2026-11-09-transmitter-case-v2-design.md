# Transmitter Case v2 — Design

Date: 2026-11-09
Status: approved by owner 2026-11-09

## Intent

The current transmitter case (`hardware/transmitter/case/`, OpenSCAD, two
tapered shells) works but its owner does not like it. Holding a hand-held
transmitter for a full trade-fair day wore out hands and shoulders, so the
long-term goal is a **strap-carried console** ("Pultsender"): the case sits
on a tray that hangs from a two-point shoulder harness in front of the
belly, and the hands only operate the controls.

This is done in two separate projects:

1. **This document — the case.** A self-contained, flat box that is usable
   on its own in the hands, styled after reference photo 1 (below).
2. **Later — the tray.** A base plate in the style of reference photo 3
   (AHLTEC tray): tall strap brackets with eyelets above the centre of
   gravity, padded palm rests left/right, concave cut-out on the body side.
   The case bolts onto it unchanged.

The case must not need any change when the tray arrives.

## References

1. **Look and construction** — a flat grey console with a frame of black
   corner caps and straight side profiles (profile split at the centre of
   the front edge), two flat top plates (left/right, seam on the centre
   line) screwed down with visible screws at the edges, a raised display
   frame centred at the rear edge. Image provided in the brainstorming
   conversation (a third-party photo, deliberately not committed); its
   controls are NOT ours. Features to carry over:
   - **Corner caps:** black, large radius in plan view (≈ 15–20 mm), full
     case height, round over the top edge; they frame the plate corners.
   - **Side profiles:** grey, straight, plain rectangular outside with a
     small top-edge round; same height as the caps. The front profile is
     split at the centre line, matching the plate seam.
   - **Top plates sit inside the frame**, flush or ~1 mm below its top
     edge; plain flat face with a light texture.
   - **Visible screws** (countersunk or pan head) along the plate edges at
     roughly 60–80 mm spacing, plus a few in the field near the seam.
   - **Display frame:** its own part, wider than the screen by ~10 mm per
     side, sitting on the top plates and overhanging the rear edge.
2. **Harness** — two shoulder straps, each ending in a snap hook, clipping
   to two eyelets left and right of centre
   (`https://www.lindinger.at/thumbnail/1b/ae/aa/1690817369/9796627_800x800.jpg`).
   Relevant for phase 2 only.
3. **Tray** — AHLTEC tray carrying a FrSky X14
   (`https://www.lindinger.at/thumbnail/05/d4/ac/1712314464/9800416_800x800.JPG`).
   Phase 2 only.

## Goals

- Look and construction of reference 1: corner caps + straight side
  profiles + two flat top plates, left and right.
- Top plates are **flat**. All controls mount in the flat plate — no wells,
  no domes, no sculpted surfaces.
- **Display tilted toward the user**, in its own raised housing centred at
  the rear edge (reference 1 has it flat; the owner wants it angled).
- Every printed part fits the 200 × 200 mm print bed (the split is the
  reason for the frame construction).
- Flat, plain bottom so the case can later bolt onto the tray.
- A fixed **tray interface** on the bottom from day one.
- Parametric: panel size, display tilt, plate thickness, case depth and
  control positions are parameters, so proportions can be tuned after a
  first print.

## Non-goals

- The tray, strap brackets, eyelets, palm rests (phase 2).
- Electronics changes. The 4.3" display (below) may need a different bus
  than the current 4.0" ST7796 module; that is a separate electronics task.
- Retiring the OpenSCAD case. It stays in the repo untouched until v2 has
  been printed and accepted.
- **Transport lid** — a snap-on cover protecting sticks and toggle levers
  in a bag. Wanted, but later; v2 does not need to prepare for it.
- **Swappable control fields** (using `hardware/modules/` in panel
  pockets) — was in the original concept, deliberately left out for now.
  v2 uses fixed cut-outs.
- Considered and rejected by the owner: emergency-stop button, display
  sun visor, external SMA antenna.

## Anti-goals (would make this a failure even if it technically works)

- Grips, grip bulges or a contoured bottom — the owner explicitly wants it
  flat, also to keep the tray conversion simple.
- Anything on the bottom or sides that would have to be cut off or redone
  to mount the tray.
- A part that does not fit the 200 × 200 bed.

## Constraints

### Controls (owner's decision: keep the existing set)

From `hardware/transmitter/parts/` (dimensions there are the source of
truth):

| Qty | Part | File | Notes |
|-----|------|------|-------|
| 1 | Display, **4.3" capacitive touch** | new — see below | replaces the 4.0" `display.scad` module |
| 2 | Joystick JH-D400X-R4 | `joystick.scad` | 38 × 38 base, M3 on 30 × 30, 34 mm below panel |
| 6 | Long-bat toggle switch | `toggle_switch.scad` | Ø6.5 cut-out, 3 per side |
| 6 | Illuminated push button | `button_illuminated.scad` | 12.5 × 8.5 cut-out, 3 per side |
| 2 | EC11 rotary encoder | `encoder.scad` | Ø7.2 cut-out |
| 3 | Tact nav button | `button_tact.scad` | 1 row of 3 |
| 1 | 2S LiPo pouch 80 × 35 × 15 | `battery.scad` | |
| 1 | Main PCB 80 × 100 | `pcb_main.scad` | |
| 7 | Sub-panel PCBs | `pcb_subpanel.scad` | toggle×3 (2), illum×3 (2), encoder×1 (2), nav×3 (1) |
| 1 | USB-C panel-mount pigtail, 17 mm screw pitch | `usb_c.scad` | |
| 1 | 28 mm speaker | `speaker.scad` | |
| 1 | **Vibration motor** (new) | none yet | coin type Ø10 × 3 mm or cylindrical ERM Ø6–7 × 12 mm; parametric placeholder |

**Vibration motor (owner's decision):** a fair hall is too loud for the
speaker, so alarms (low battery, link loss) must be felt. Mount the motor
rigidly to the bottom or a frame part, not to a top plate, so the
vibration carries to the hands and, in phase 2, through the tray to the
body. Driving it (transistor, GPIO) is part of the electronics task.

The sub-panel PCBs exist as KiCad designs (at least the first one is
merged). **Each cluster (3 toggles, 3 buttons, 1 encoder, 3 nav) keeps its
internal geometry** so the sub-PCBs stay valid; clusters may move as a
whole.

### Display — 4.3" capacitive

The exact module is not chosen yet. Model it as a parametric placeholder
(PCB outline, active area, visible-area window, mounting-hole pattern,
module thickness, FPC/connector exit) sized for a typical 4.3" 480 × 272
capacitive module (≈ 106 × 68 mm PCB, ≈ 95 × 54 mm active area). When the
real module is chosen, only these parameters change.

### Print

- FDM, 0.4 mm nozzle, 200 × 200 bed (`parts/parameters.scad`).
- Fit tolerances and heat-set insert pockets (M2, M3) from
  `parts/parameters.scad`.
- Fasteners: M3 heat-set inserts in the frame for the top plates;
  visible screw heads on the top plates are fine (reference 1 has them).

### Size

- Starting point: panel area of the current case, 280 × 130 mm, which
  already fits the current control layout. Width may grow if the larger
  display housing needs it.
- Internal depth below the top plate must clear the deepest part: the
  joystick body (≈ 34 mm below panel incl. pin block) plus wiring margin.

## Decided

### By the owner

- Construction and look of reference 1; split for printing.
- One top plate left, one right.
- Flat top plates; display tilted toward the user, at the rear centre.
- Existing controls; 4.3" capacitive display.
- Flat box, no grips.
- Two phases: case now, tray later.
- **Nav buttons move into the display housing**, as a row directly below
  the screen. The plate seam stays on the centre line (x = 0) and no
  control cut-out or sub-PCB crosses it. The nav3 sub-PCB keeps its
  geometry and mounts in the housing, parallel to the tilted face. The
  two encoders stay on the left and right plates.

### Calls I made (owner can overrule)

- **Tool:** SolidCraft, as a parametric `.sc` design in
  `hardware/transmitter/case-v2/`. Vitamins are modelled there as simple
  keep-out bodies from the dimensions in `parts/*.scad`.
- **Tray interface:** 4 × M4 heat-set inserts in the bottom on a fixed
  rectangular grid centred under the case. The grid size is a named
  parameter that phase 2 reads; it must avoid the battery hatch.
- **Battery** sits toward the rear (under the display housing) so the
  centre of gravity is close to where phase-2 eyelets will be. It is
  charged in place over USB-C; the screwed bottom hatch is only for
  replacing it, so removing the tray for that is acceptable. The hatch
  outline is still exposed as a parameter so phase 2 can add a cut-out.
- **Tray interface is structural.** The case will hang from the harness
  through these four inserts, so each sits in a boss tied into the frame
  (ribs or caps), not only in a thin bottom plate. Design for ≈ 3× the
  case weight as a downward load at the top plate.
- **Hand-held use in phase 1** is short: thumbs on the sticks, fingers
  under the flat bottom. No maximum depth was given; keep the box as
  shallow as the joystick body allows (target ≈ 45 mm total height
  without the display housing).
- **Main PCB** no longer plugs directly onto the display (the display now
  tilts); it lies flat inside, connected to the display by cable/FPC.
- **Display housing** is its own printed part spanning the two top plates
  at the rear, with tilt angle as a parameter (start at 25°).

## Left to the builder

- Exact split lines of the frame (corner caps vs. profiles) as long as
  every part fits the bed and the look matches reference 1.
- How profiles, caps and plates join (tongues, dowels, screws, inserts).
- Re-layout of the control clusters within the constraints above.
- Wall and plate thicknesses, fillets, boss placement.
- USB-C and speaker placement (side wall or bottom).
- Bottom plate as one part or two halves.
