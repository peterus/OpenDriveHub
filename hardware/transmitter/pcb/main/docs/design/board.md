---
doc: board
status: draft
user_edited: false
approved_at:
---
# Board

## Summary
Fab: JLCPCB, Preset: jlcpcb-4l (stackup jlc-4l-1.6-7628), 4 layers: Signal / GND / Signal+Versorgung / Signal, 1.6 mm.
Assembly: hot plate + stencil (self-assembled); sides: top
Size: as small as possible, free (user, 2026-12-05). No case for the main PCB yet. The earlier sizes (80 x 65 mm, then 90 x 75 mm) no longer apply; the board is redone from scratch after the schematic rework of 2026-12-05. M2 holes in the four corners.
Outline 78 x 64 mm (x 100–178, y 100–164 in the board file), M2 holes in the corners.
Status: routed, DRC clean (2026-12-06).

## Mechanical
(Superseded 2026-12-05, see Summary.) Outline 80 x 65 mm, corner radius 3 mm. M2 holes (2.2 mm) in the four corners, inset 3.5 mm. Source: user statement 2026-11-28 (no case file for the main PCB).
Edges (confirmed 2026-11-28): top J201 only; bottom J302; left J401 display header (about mid); right J202, J501 (lower right), antenna end of U301 (top right). J301 and J402 on the right/bottom edge.
Keepout: no copper on all layers around the U301 antenna end / U.FL. No height keepouts (case cavity 27 mm).
Supply currents (estimates, confirmed): VBUS/VSYS/VBAT up to 1.5 A, 3V3 about 0.6 A.

## Stack-up and rules
Preset jlcpcb-4l, stackup jlc-4l-1.6-7628 (JLC04161H-7628, 1.6 mm). Layers: F.Cu signal, In1.Cu GND plane, In2.Cu signal + supply, B.Cu signal.
Preset minimums: clearance 0.127, track 0.127, via 0.6/0.2 min, annular 0.15, copper-edge 0.3, hole-hole 0.45, silk 1.0 mm / 0.15.

| Class | Width | Clearance | Via | Nets |
|---|---|---|---|---|
| Default | 0.2 | 0.15 | 0.6/0.3 | * (all other signals) |
| Power | 0.5 | 0.2 | 0.6/0.3 | *VBUS*, *VSYS*, *VBAT_IN, *VBAT_PROT |
| Supply3V3 | 0.4 | 0.2 | 0.6/0.3 | +3V3 |

Keepout ANT_keepout: x 174..180, y 106..132 (all copper: no tracks, vias, copper), top right edge for the U301 antenna end / U.FL; position adjusted after placement.

## Placement
| Ref | Edge/position | Reason |
|---|---|---|
| J201 | top, 40 mm, overhangs the edge by 3.5 mm | Akku-Stecker schaut in die Akkubox; sonst nichts an dieser Kante (Nutzer). Mating face 3.5 mm beyond the board edge so the header passes through a case wall (up to 3 mm, WALL_T) and the plug mates from the battery side (user, 2026-12-06) |
| J302 | bottom, 25 mm | USB-C, Öffnung nach außen (Nutzer) |
| J401 | left, 40 mm | Display-Stecker (JST GH 15-polig, stehend) nah an der Kante, Kabel <= 50 mm |

J202 (Taster, andere Kante als J201), J501 (Link) und J402 (microSD, von außen zugänglich) sollen an Rand rechts/unten liegen; keine Kantenzeile, weil der Floorplan damit nicht aufging; Position per pcb_move/place_block.

| Block | Parts | Region | Notes |
|---|---|---|---|
| Charger | U201, J201, Q201, C202-C204, D203, R203-R208, R222 | | Q201/U201 nah an J201, Leitung J201-Q201 kurz |
| BuckBoost | U202, L201, C205-C209, R209-R211 | | Hot-Loop kurz |
| PowerCtl | J202, D201, D202, Q202, R212-R214, C210, Q203, Q204, R201, R202, R215, R216, C201 | | Soft-Latch und Akku-Messteiler; J202 rechts |
| ESP32 | U301, C301-C303, R301, SW301, SW302, J301 | | Antennenende zur rechten Kante, Keepout frei |
| USB_CC | J302, U302, R302, R303, U203, U204, C211-C213, Q205, R217-R221 | | ESD zwischen Buchse und Rest; CC-Erkennung |
| Display | J401, R401, R402 | | |
| SD | J402, C402 | | |
| RTC | U401, Y401, BT401, C401, C403 | | Quarz <= 5 mm von U401 |
| Link | J501, R501-R503 | | |

(Superseded 2026-12-05: size free, as small as possible.) Board 90 x 75 mm (user chose option A on 2026-11-28: 80 x 65 mm gave courtyard fill 39.5 % and no floorplan).

## Part classes
| Ref | Class | Reason |
|---|---|---|
| J402 | connector | microSD socket, wrongly classed module_with_antenna |
| C201 | other | ADC filter cap on the VBAT divider node, not IC decoupling |
| C210 | other | EN hold cap (soft latch), not decoupling |
| C211 | other | VREF_CC filter cap on the divider |
| C202 | other | VBUS input cap of U201 (analysis attaches it to J302); placed by hand <= 3 mm from U201 IN |
| C212 | other | 100 nF of U204 on VBUS (analysis attaches it to U302); placed by hand next to U204 |
| C213 | other | 100 nF of U203 on VBUS (analysis attaches it to U302); placed by hand next to U203 |
| C302 | other | 22 uF 3V3 bulk of U301 (analysis attaches it to J402); placed by hand near U301 |
| C303 | other | 100 nF 3V3 of U301 (analysis attaches it to J402); placed by hand next to U301 |
| C401 | other | 100 nF 3V3 of U401 (analysis attaches it to J402); placed by hand next to U401 |
| C402 | other | 100 nF 3V3 of microSD J402 / link, placed by hand next to J402 |

## Routing
- All parts on top. F.Cu signals + GND pour, In1.Cu solid GND (no tracks), In2.Cu +3V3 pour with the power trunks (VBUS, VSYS, VBAT_PROT, ILIM_HI, PWR_EN), B.Cu signals + GND pour.
- SPI/display bus as a staircase: F stubs from the ESP32 to vias at x 156.5, B.Cu verticals, then 45° fans to J401 and J402 (pin swaps see decisions 2026-12-06).
- GND: fan-out via at every GND pad, stitching grid about 3 mm, U201/U202 exposed pads with vias, solid zone connection on U201-area parts (U202, J302, U203, R204), dead islands removed.
- No vias inside the microSD keepout of J402 (library footprint).

## Checks
- 2026-12-06 DRC (kicad-cli, schematic parity): 0 errors, 0 unconnected, parity clean. One warning: lib_footprint_mismatch J402 (footprint is the current library copy of the bundled KiCad; the check compares against another library version).
- Custom rule J302_vendor_pattern: hole clearance 0.15 mm inside J302 (board default 0.25 mm). Since 2026-12-30 the smallest pad to NPTH gap is 0.21 mm: GND pads A1/A12/B1/B12 are 1.22 mm instead of 1.24 mm long, shortened at the hole side, on the board only (DRC warning lib_footprint_mismatch J302, allowed in ci.yaml).
- 2026-12-30 No open via hole overlaps an SMD pad any more, except the thermal via in the exposed pad of U201 (hot plate assembly, solder wicking). U201 OUT goes to C203 on F.Cu between the pads of R204; the VSYS via next to C203 only feeds EN2.
- 2026-12-06 J201 moved 4.05 mm towards the top edge (overhang 3.5 mm); VBAT_IN rerouted, two GND stitch vias under its pads removed. DRC: 4 silk_edge_clearance warnings (J201 silk clipped by the edge, expected), no errors.
- 2026-12-06 3D models: every part has a model now (mounting holes excepted). Library models added/fixed for J301, BT401, U201 (WQFN-16 3x3 EP1.68), U202 (VSON-10 3x3 EP1.65x2.4); L201 uses the Sunlord SWPA3012S model as a 3x3x1.2 stand-in (also in the library footprint); U301 and J302 use vendor models in footprints/OpenDriveHub.3dshapes (see its README).
- 2026-12-08 J401 is now the JST GH BM15B-GHS-TBT (vertical SMD, 15 pins at 1.25 mm, Waveshare 3.5" module order) in place of the 1x14 header, same position (104.05, 132.625, rot -90). Its nets were re-routed; the SPI_MISO branch to J401 is gone (MISO open at the display).
- 2026-12-06 Bottom silk: board name, "Transmitter Main PCB", Rev 0.3 2026-12, author, CERN-OHL-S-2.0 and the source URL github.com/peterus/OpenDriveHub (centred, x 139, y 123-134.3) and the OSHW logo LOGO1 (Symbol:OSHW-Logo2_9.8x8mm_SilkScreen, board-only) below it at (139, 141); the board centre is (139, 132). Update the revision text with each board revision.
- Silk: references 1 mm / 0.15 mm; footprint silk lines 0.15 mm (raised from the library's 0.12 mm to the fab's minimum, 2026-12-30); placed clear of pads; hidden where there is no room (C202, C207, C403, D203, Q204, U201, H1–H4).

## Open points
- Fab file (`main.fab.json`) and manufacturing review before ordering.
- Board size and position in the case, now that the display is fixed (Waveshare 3.5", 61.00 × 92.44 mm); the mechanics session decides.

### Done (history)
- S3 (2026-11-28): 80 x 65 mm did not fit (courtyard fill 39.5 %); the user chose 90 x 75 mm, later the board became 78 x 64 mm.
- S4 (2026-11-28): placed by block with fixed connectors (J201 top, J302 bottom with opening down, J401 left, J202/J501 right, J402 bottom, U301 rotated 270 deg, U.FL to the right). Reviews: M9 (C209 5.4 mm, L201 5.2 mm from U202), M10 (H4 inside the Link block hull).
- J302 hole clearance was 0.194 mm (vendor land pattern), 0.21 mm since 2026-12-30: see Routing, custom rule J302_vendor_pattern.
- J201 is the side-entry S2B-XH-A (user, 2026-11-28).
- SW301 (RESET) moved towards the board centre, next to BOOT (user, 2026-11-28).
