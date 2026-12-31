# SPICE models

Models for the simulations on the main schematic (see
`../../docs/design/simulation.md`). KiCad's simulator (ngspice) loads them
through the `Sim.Library` field of each symbol.

## Third-party models

These files are **not part of OpenDriveHub** and are **not** covered by the
project's licence (CERN-OHL-S-2.0). They stay under their publishers' terms,
which are in each file's header. They are kept here only so that the
simulations run straight from a checkout. Each has a `.source.json` beside it
with the source URL, licence line, download date and SHA-256.

| File | Models | Publisher | Source | Terms | Changes |
|---|---|---|---|---|---|
| `2N7002.spice.txt.lib` | `N7002` (Q202, Q204, Q205, Q206) | Diodes Incorporated | [diodes.com SPICE models](https://www.diodes.com/design/tools/spice-models) | as is, see header | none |
| `DMP2045U.spice.txt.lib` | `DMP2045U` (Q201, Q203) | Diodes Incorporated | [diodes.com SPICE models](https://www.diodes.com/design/tools/spice-models) | as is, see header | none |
| `1N4148WS.spice.txt.lib` | `1N4148WS` (D201, D202) | Diodes Incorporated | [diodes.com SPICE models](https://www.diodes.com/design/tools/spice-models) | as is, see header | one stray text line ("Switching Diode") commented out so ngspice reads it |
| `MCP6561.lib` | `MCP6561` (in U203) | Microchip Technology | [MCP6561 product page](https://www.microchip.com/en-us/product/mcp6561), `MCP6561_MM_B.zip` (Rev B) | Microchip software licence in the header: for use on Microchip products only, all rights reserved | none |

The Diodes 1N4148WS model stands in for the onsemi 1N4148WS fitted on the
board (onsemi publishes none).

## Our own models

Written for OpenDriveHub, CERN-OHL-S-2.0 like the rest of `hardware/`.

| File | Model | What it is |
|---|---|---|
| `MCP6562.lib` | `MCP6562` (U203) | Dual comparator in SOIC-8 pin order, built from two Microchip `MCP6561` macromodels (includes `MCP6561.lib`) |
| `74LVC1G32_ideal.lib` | `LVC1G32_IDEAL` (U204) | Ideal OR gate (ngspice XSPICE) standing in for the Nexperia 74LVC1G32GW, which has an IBIS model only. Thresholds for VCC = 5 V, no delay |

## Adding a model

Get it from the part maker's own site. Keep the file unchanged where possible,
add a `.source.json` and a row above, and note any change in the Changes column.
Do not replace a part's model with a generic or another maker's model without
agreeing it first.
