# Transmitter Case v2 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A parametric SolidCraft model of the flat transmitter console (frame of corner caps + profiles, two flat top plates, tilted display housing with nav row, bottom with tray interface), every printed part fitting a 200 × 200 bed.

**Architecture:** All numbers and the control layout live in a pure-Python module (`case_params.py`, `layout.py`) that is unit-tested on its own. A generator (`build.py`) turns them into a SolidCraft command script using the `scb.Script` helper, `run.py` builds and saves the design as plain JSON (`case_v2.json`). Each printed part is its own named body; every bought part is a named keep-out body (`V_*`) so interference checks catch collisions. pytest drives `solidcraft-cli` for the design checks.

**Tech Stack:** SolidCraft (`solidcraft-cli` 0.30.1, MCP for interactive looks), Python 3 + pytest via `uv run --no-project --with pytest`, helper scripts from the `solidcraft-checking` skill (`scb.py`, `run.py`, `compare_step.py`, `templates/test_design.py`).

**Spec:** `docs/superpowers/specs/2026-11-09-transmitter-case-v2-design.md`

## Global Constraints

- Every printed body fits a 200 × 200 mm bed: its two smallest bbox extents ≤ `BED_USABLE = 195` mm.
- Top plates are flat: no wells, domes or sculpted surfaces. No grips, no contoured bottom.
- Plate seam on x = 0. No control cut-out, flange or sub-PCB outline within `SEAM_CLEAR = 4` mm of x = 0.
- Nav row (3 tact buttons, nav3 sub-PCB unchanged) sits in the display housing, directly below the screen, parallel to the tilted face.
- Control clusters keep their internal geometry (pitches from `parts/layout_front.scad`): toggles 18 mm, illuminated buttons 18 mm, nav 10 mm.
- Display housing tilt is a parameter, default 25°, allowed 15–35°.
- Height without display housing ≈ 45 mm (`CASE_H`).
- Tray interface: 4 × M4 heat-set inserts in bosses tied to the frame, on a named grid; battery hatch outline is a named parameter.
- Vibration motor mounted to the bottom or a frame part, never a top plate.
- Fit tolerances and M2/M3 insert pockets from `hardware/transmitter/parts/parameters.scad`.
- The OpenSCAD case (`hardware/transmitter/case/`) is not touched.
- Coordinates: X right, Y away from the user (toward the display), Z up; z = 0 is the bottom face; origin at the centre of the case footprint.

## Review Focus

1. Internal collisions between bought parts (main PCB vs. sub-PCBs vs. joystick bodies vs. battery) — a reasonable person expects it to assemble. Test: `test_no_vitamin_collides` (Task 6).
2. Changing the display tilt within 15–35° breaks or silently mirrors the housing (zero-dimension trap). Test: tilt walk in `test_parameter_walk` (Task 7).
3. A part outgrows the bed when `PANEL_W`/`PANEL_D` go to the top of their range. Test: `test_bed_fit_at_range_ends` (Task 7).
4. A screw boss or insert lands in a cut-out, a sub-PCB or under a joystick flange. Test: `test_screws_clear_cutouts` (Task 2) and `test_printed_parts_clear_vitamins` (Task 4–6).
5. The real 4.3" module differs from the placeholder by a few mm. Test: display size walk (±6 mm on each PCB axis) in `test_parameter_walk` (Task 7).

---

## Amendment 2026-11-09 (during Task 3)

Spec amended: sub-panel PCBs dropped (main PCB + IO PCB, sizes unknown, everything wired), real JH-D400X-R4 dimensions. Changes to the tasks below:

- **Task 1 (rework):** `PANEL_W = 300`. Joystick from the datasheet: cut-out Ø41, pressure ring Ø53.5 (keep-out), box 49.6 × 49.6 × 35 below the plate top (pots on the outer and front side), M2.5 holes on 32.5 × 32.5, sweep radius `JS_SWEEP_R = 42`. Drop cluster-pitch and sub-PCB tests; add `test_toggles_clear_joystick_sweep` (toggle keep-out ≥ `JS_SWEEP_R` from the stick axis) and `test_joystick_sweep_clears_housing` (sweep circle ≥ `MIN_GAP` from `housing_footprint()`).
- **Task 2 (rework):** remove `V_pcb_*`; add `V_main_pcb` (rear, above the battery) and `V_io_pcb` (middle, on standoffs) sized by `MAIN_PCB_W/D/H` and `IO_PCB_W/D/H` parameters; joystick keep-out becomes the 49.6 box.
- **Task 4:** add `button_holder` bodies (one per illuminated-button row) screwed under the plate; nav tact holder moves to Task 5.
- **Task 6:** standoffs for main and IO PCB instead of main PCB only.
- Review Focus 1 now includes cable room: `test_no_vitamin_collides` stays the gate.

---

## File Structure

All new files in `hardware/transmitter/case-v2/`:

| File | Responsibility |
|------|----------------|
| `case_params.py` | Every number: bought-part sizes (copied from `parts/*.scad`, source noted), case sizes, tolerances, ranges. Pure data. |
| `layout.py` | Cluster positions, cut-out list, screw positions, part outlines; geometry checks (seam, spacing, edge margin, bed fit). Pure Python. |
| `build.py` | Writes `build.json` (SolidCraft command script) from `case_params` + `layout`; one function per part. |
| `case_v2.json` | The saved design (plain JSON, generated, committed). |
| `tests/test_layout.py` | Unit tests for `layout.py` (no SolidCraft). |
| `tests/test_design.py` | Design tests via `solidcraft-cli` (bodies, bed fit, interference, walk, frozen measures). |
| `tests/conftest.py` | Fixture that builds once per session and exposes `inspect()` / `interference()` helpers. |
| `README.md` | How to rebuild, test, export; parts to print. |
| `renders/*.png` | Snapshots for review, one per task. |

`.gitignore` (repo root): add `*.bak`, `hardware/transmitter/case-v2/build.json` and `hardware/transmitter/case-v2/export/`.

Commands used throughout (run from `hardware/transmitter/case-v2/`):

```bash
SK=~/.claude/skills/solidcraft-checking/scripts
PYTEST="uv run --no-project --with pytest pytest -p no:cacheprovider"
python3 build.py && python3 $SK/run.py build.json --save case_v2.json      # rebuild
solidcraft-cli snapshot case_v2.json --out renders/<task>.png --view iso   # look
```

---

### Task 1: Tooling check, parameters and layout

**Files:**
- Create: `case-v2/case_params.py`, `case-v2/layout.py`, `case-v2/tests/test_layout.py`
- Modify: `.gitignore`

**Interfaces:**
- Produces: `case_params` constants named below; `layout.Cutout(name: str, kind: str, x: float, y: float, w: float, d: float, keepout_w: float, keepout_d: float, surface: Literal["plate_l","plate_r","housing"])`; `layout.cutouts() -> list[Cutout]`; `layout.Screw(x, y, d)`; `layout.plate_screws() -> list[Screw]`; `layout.Outline(name: str, w: float, d: float, h: float)`; `layout.printed_outlines() -> list[Outline]`; `layout.housing_footprint() -> tuple[float, float, float, float]` (x0, y0, x1, y1).

- [ ] **Step 1: Verify the skill still matches the installed SolidCraft (skill checked against 0.21.0, installed 0.30.1)**

Run: `PYTHONDONTWRITEBYTECODE=1 uv run --no-project --with pytest --with build123d pytest -p no:cacheprovider ~/.claude/skills/solidcraft-checking/scripts/tests`
Expected: all pass. If any fail, note which trap/convention changed in the task report and avoid relying on it; do not edit the skill.

- [ ] **Step 2: Write `case_params.py`** with these values (bought parts copied from the named `.scad` file, comment each with its source):

```
PANEL_W = 280; PANEL_D = 130          # top-plate area, range W 260–300, D 120–150
PLATE_T = 3; CASE_H = 45; WALL_T = 3; BOTTOM_T = 3
CORNER_R = 18                          # corner cap radius in plan view
CAP_LEN = 30                           # corner cap leg length along each side
SEAM_CLEAR = 4; EDGE_MARGIN = 8; MIN_GAP = 4   # cut-out keep-out rules
BED_USABLE = 195
TILT_DEG = 25                          # range 15–35
DISP_PCB = (106, 68, 1.6); DISP_AA = (95, 54); DISP_STACK_H = 6; DISP_HOLES = (98, 60); DISP_BEZEL = 10
TRAY_GRID = (120, 80); M4_INSERT_OD = 5.6; M4_INSERT_LEN = 8   # verify with calipers
BATT_HATCH = (90, 45)                  # battery 80 × 35 + margin
VIB_MOTOR_D = 10; VIB_MOTOR_H = 3
M3_POCKET_D = 3.9; M3_POCKET_H = 4.5; M2_POCKET_D = 2.9; M2_POCKET_H = 4.5
```
plus bought-part sizes: joystick (base 38, mount 30, body Ø30 × 28, pin block 6, cut-out Ø26), toggle (cut-out 6.5, body 13 × 8 × 13, nut AF 9), illuminated button (cut-out 12.5 × 8.5, bezel 14 × 10, body 14 × 10 × 10), encoder (cut-out 7.2, body 12.5 × 13.4 × 6.5, nut AF 10), tact, battery 80 × 35 × 15, main PCB 80 × 100 × 1.6, speaker Ø28, USB-C pigtail (pitch 17, opening 13 × 8), sub-PCB outlines and depths from `parts/pcb_subpanel.scad` and `layout_front.scad`.

- [ ] **Step 3: Write the failing tests in `tests/test_layout.py`**

```python
def test_no_cutout_near_seam():          # every keep-out rectangle on a plate stays ≥ SEAM_CLEAR from x=0
def test_cutouts_inside_plate_margin():  # keep-out ≥ EDGE_MARGIN from plate outer edges
def test_cutouts_do_not_overlap():       # keep-outs on the same surface ≥ MIN_GAP apart
def test_plate_cutouts_clear_housing():  # no plate cut-out keep-out inside housing_footprint()
def test_nav_row_on_housing():           # the 3 nav cut-outs have surface == "housing", pitch 10
def test_cluster_pitches_kept():         # toggles 18, illum 18 within each cluster
def test_counts():                       # 2 joystick, 6 toggle, 6 illum, 2 encoder, 3 nav
def test_mirror_symmetric():             # every plate_l cut-out has a plate_r twin at (-x, y)
def test_screws_clear_cutouts():         # plate_screws() ≥ 3 mm from every keep-out, ≥ SEAM_CLEAR from x=0
def test_printed_parts_fit_bed():        # two smallest dims of every printed_outlines() ≤ BED_USABLE
```

- [ ] **Step 4: Run them, expect FAIL** (`ModuleNotFoundError: layout`)

Run: `$PYTEST tests/test_layout.py -v`

- [ ] **Step 5: Implement `layout.py`.** Start from the positions in `parts/layout_front.scad` (origin there = panel centre, same X/Y sense), then move clusters so all tests pass with the housing footprint derived from `DISP_PCB`, `DISP_BEZEL`, `TILT_DEG`. Plate screws: along each plate's outer edges at ≤ 80 mm spacing plus 2 near the seam per plate. `printed_outlines()` lists: `cap_fl, cap_fr, cap_rl, cap_rr, profile_front_l, profile_front_r, profile_rear_l, profile_rear_r, profile_side_l, profile_side_r, plate_l, plate_r, housing, bottom_l, bottom_r, battery_hatch`.

- [ ] **Step 6: Run, expect PASS.** `$PYTEST tests/test_layout.py -v`

- [ ] **Step 7: Add the three `.gitignore` entries from File Structure; commit**

```bash
git add .gitignore hardware/transmitter/case-v2/{case_params.py,layout.py,tests/test_layout.py}
git commit -m "case-v2: parameters and control layout with layout checks"
```

---

### Task 2: Generator skeleton and bought-part keep-outs

**Files:**
- Create: `case-v2/build.py`, `case-v2/tests/conftest.py`, `case-v2/tests/test_design.py`, `case-v2/case_v2.json`, `case-v2/renders/02-vitamins.png`

**Interfaces:**
- Consumes: Task 1 `case_params`, `layout.cutouts()`.
- Produces: `build.main() -> None` writes `build.json`; `build.parameters(s: Script)` adds SolidCraft user parameters with the same names as `case_params` (driving ones: `PANEL_W, PANEL_D, CASE_H, TILT_DEG, DISP_PCB_W, DISP_PCB_D`, each comment states its range, marked favourite); `build.vitamins(s)` adds keep-out bodies named `V_<cutout.name>` plus `V_battery, V_main_pcb, V_speaker, V_vib_motor, V_usb_c, V_display`, and sub-PCBs `V_pcb_<name>`. conftest fixtures: `design` (path, rebuilt once per session), `inspect(commands=[]) -> dict`, `interference(a: list[str], b: list[str]) -> list[dict]` (wraps `inspect.interference`).

- [ ] **Step 1: Failing test** in `tests/test_design.py`:

```python
def test_vitamin_bodies_present(inspect):   # every expected V_* name is a body
def test_design_builds_clean(design):       # run.py output has no FAIL, WARN or SKETCH lines
```

- [ ] **Step 2: Run, expect FAIL** (`build.py` missing). `$PYTEST tests/test_design.py -v`
- [ ] **Step 3: Implement `build.py`** (`sys.path.insert(0, ~/.claude/skills/solidcraft-checking/scripts)`, `from scb import Script`). Keep-outs are simple boxes/cylinders (`solid.box`, `solid.cylinder`) with expression fields referencing the parameters, so they follow `PANEL_*`/`TILT_DEG`.
- [ ] **Step 4: Rebuild and run, expect PASS.**
- [ ] **Step 5: Snapshot** `renders/02-vitamins.png` (iso) and look at it: parts sit where the layout puts them, under z = `CASE_H`.
- [ ] **Step 6: Commit** `build.py`, tests, `case_v2.json`, render.

---

### Task 3: Frame — corner caps and profiles

**Files:** Modify `build.py` (add `frame(s)`), `tests/test_design.py`; create `renders/03-frame.png`.

**Interfaces:**
- Produces: bodies `cap_fl, cap_fr, cap_rl, cap_rr, profile_front_l, profile_front_r, profile_rear_l, profile_rear_r, profile_side_l, profile_side_r`; a plate ledge (inner step at z = `CASE_H - PLATE_T`, ≥ 6 mm wide) with M3 insert pockets at every `layout.plate_screws()` position on the frame. Front profile split at x = 0. Joins between caps and profiles are the builder's choice (spec) — use a tongue into the cap plus one M3 screw from below.

- [ ] **Step 1: Failing tests**

```python
def test_frame_bodies_present(inspect)
def test_frame_outer_bbox(inspect)       # union bbox: x ±(PANEL_W/2+WALL_T), y ±(PANEL_D/2+WALL_T), z 0..CASE_H
def test_frame_parts_fit_bed(inspect)    # each frame body: two smallest extents ≤ BED_USABLE
def test_frame_parts_do_not_overlap(interference)   # interference among frame bodies is empty
def test_front_profile_split_at_seam(inspect)       # profile_front_l bbox max x ≤ 0 ≤ profile_front_r min x
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Implement `frame(s)`.** Fillet outer vertical cap edges with `CORNER_R`, top outer edges 2 mm.
- [ ] **Step 4: Rebuild, run all tests, expect PASS.**
- [ ] **Step 5: Snapshot `renders/03-frame.png`**, compare by eye with the spec's description of reference 1 (caps, profiles, plates sit inside).
- [ ] **Step 6: Commit.**

---

### Task 4: Top plates

**Files:** Modify `build.py` (add `plates(s)`), `tests/test_design.py`; create `renders/04-plates.png`.

**Interfaces:**
- Consumes: `layout.cutouts()` (surface `plate_l`/`plate_r`), `layout.plate_screws()`.
- Produces: bodies `plate_l`, `plate_r` (flat, `PLATE_T` thick, top face at z = `CASE_H`, flush with the frame or 0.5 mm below), countersunk M3 clearance holes at the screws, cut-outs per `Cutout.kind`, joystick M3 holes on 30 × 30. Housing area: plates stay closed under the housing except a cable opening for the display/nav (size the builder's choice).

- [ ] **Step 1: Failing tests**

```python
def test_plates_present_and_flat(inspect)          # bbox z extent == PLATE_T (±0.05)
def test_plates_split_at_seam(inspect)             # plate_l max x ≤ -0.1, plate_r min x ≥ 0.1
def test_plates_fit_bed(inspect)
def test_printed_parts_clear_vitamins(interference) # plates + frame vs. all V_* bodies: empty
def test_plate_hole_count(inspect)                 # via inspect cylinders: expected count per plate from layout
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Implement `plates(s)`** — joins before cuts (convention: a later join fills cuts).
- [ ] **Step 4: Rebuild, run all, expect PASS.**
- [ ] **Step 5: Snapshot `renders/04-plates.png`** (iso and top).
- [ ] **Step 6: Commit.**

---

### Task 5: Display housing with nav row

**Files:** Modify `build.py` (add `housing(s)`), `tests/test_design.py`; create `renders/05-housing.png`.

**Interfaces:**
- Consumes: `layout.housing_footprint()`, nav cut-outs (surface `housing`), `TILT_DEG`, `DISP_*`.
- Produces: body `housing`: a wedge sitting on both plates across the seam, overhanging the rear edge by up to 10 mm (reference 1); tilted face at `TILT_DEG` toward the user carrying the display window (`DISP_AA` + 1 mm), a recess for the module, M2 insert pockets at `DISP_HOLES`, and the nav row below the window with a mount for the unchanged nav3 sub-PCB parallel to the face. Fastened to the plates with M3 from below. Sketch dimensions for the tilt are taken from points that never reach 0 over 15–35° (trap 1).

- [ ] **Step 1: Failing tests**

```python
def test_housing_present_and_fits_bed(inspect)
def test_housing_clears_vitamins(interference)      # vs. V_display, V_pcb_nav3, V_nav_*: empty
def test_housing_tilt_follows_parameter(inspect)    # set TILT_DEG 15 and 35: window face normal angle vs. +Z within 0.2°
def test_housing_spans_seam(inspect)                # bbox min x < 0 < max x
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Implement `housing(s)`.**
- [ ] **Step 4: Rebuild, run all, expect PASS.**
- [ ] **Step 5: Snapshot `renders/05-housing.png`** (iso + a view from the user's eye: camera behind-above, pitch ≈ 50°).
- [ ] **Step 6: Commit.**

---

### Task 6: Bottom, tray interface, battery hatch, motor, USB-C, speaker

**Files:** Modify `build.py` (add `bottom(s)`), `tests/test_design.py`; create `renders/06-bottom.png`.

**Interfaces:**
- Produces: bodies `bottom_l`, `bottom_r` (flat outside, seam on x = 0), `battery_hatch`; 4 bosses with M4 insert pockets (`M4_INSERT_OD - 0.1` × `M4_INSERT_LEN + 0.5`) at (±`TRAY_GRID[0]/2`, ±`TRAY_GRID[1]/2`), each tied to the frame by a rib ≥ 3 mm thick running to the nearest profile; battery under the housing (toward +Y) behind the hatch; motor clip on `bottom_l` or `bottom_r` inner face; USB-C opening + 2 × M2 at 17 mm pitch in a side profile; speaker grille (builder's choice of location, not on a top plate). Main PCB on standoffs from the bottom.

- [ ] **Step 1: Failing tests**

```python
def test_bottom_bodies_present_and_fit_bed(inspect)
def test_bottom_outside_flat(inspect)          # bottom_l/r bbox min z == 0; no feature below z = 0 anywhere in the design
def test_tray_inserts_on_grid(inspect)         # cylinders of radius (M4_INSERT_OD-0.1)/2 at the 4 grid points, axis Z
def test_tray_grid_clears_hatch()              # layout: hatch outline and grid points ≥ 5 mm apart
def test_vib_motor_not_on_plate(interference)  # V_vib_motor touches bottom_* or a frame body, not plate_*
def test_no_vitamin_collides(interference)     # all V_* pairwise: empty
def test_printed_parts_clear_vitamins(interference)   # extend Task 4's test to every printed body
```

- [ ] **Step 2: Run, expect FAIL.**
- [ ] **Step 3: Implement `bottom(s)`**; move main PCB / battery / speaker positions in `layout.py` if `test_no_vitamin_collides` fails.
- [ ] **Step 4: Rebuild, run all, expect PASS.**
- [ ] **Step 5: Snapshot `renders/06-bottom.png`** (bottom view + section `--section z=20`).
- [ ] **Step 6: Commit.**

---

### Task 7: Parameter walk, frozen regression, export, README

**Files:** Modify `tests/test_design.py`; create `case-v2/README.md`, `renders/07-final-*.png`; modify `hardware/transmitter/README.md` (one line pointing to case-v2).

**Interfaces:**
- Consumes: everything above.

- [ ] **Step 1: Failing tests**

```python
def test_parameter_walk(design)
    # one session: TILT_DEG 15 → 35 → 25; PANEL_W 260 → 300 → 280; PANEL_D 120 → 150 → 130;
    # DISP_PCB_W 100 → 112 → 106; DISP_PCB_D 62 → 74 → 68. After each end: no FAIL/WARN/SKETCH,
    # all printed bodies present, closed, volume > 0.
def test_bed_fit_at_range_ends(design)          # PANEL_W 300 and PANEL_D 150: every printed body fits BED_USABLE
def test_frozen_measures(inspect)               # templates/test_design.py pattern: volume, area, CoM, bbox per printed body at defaults
```

- [ ] **Step 2: Run, expect FAIL** (frozen values empty → fill after Step 4).
- [ ] **Step 3: Fix whatever the walk breaks** (most likely trap 1 in the housing sketch).
- [ ] **Step 4: Render** `renders/07-final-iso.png`, `07-final-top.png`, `07-final-user.png`; **stop and show the user**. Only after the user approves the look, freeze measures into `test_frozen_measures` (set `REL` per the template comment).
- [ ] **Step 5: Run full suite, expect PASS.** `$PYTEST tests -v`
- [ ] **Step 6: Export STEP of all printed bodies** to `case-v2/export/case_v2.step` (gitignored) as a smoke test; write `README.md` (rebuild/test commands, parts list with counts: 4 caps, 6 profiles, 2 plates, 1 housing, 2 bottoms, 1 hatch; inserts: M3 ×n, M2 ×4, M4 ×4).
- [ ] **Step 7: Commit.**
