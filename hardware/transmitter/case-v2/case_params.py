"""Every number of transmitter case v2, in mm and degrees.

Bought-part sizes are copied from hardware/transmitter/parts/*.scad (file named per block);
those files stay the source of truth. Coordinates: X right, Y away from the user (toward the
display), Z up, z = 0 the bottom face, origin at the centre of the case footprint.
"""

# --- Case (driving parameters carry their allowed range) ---
PANEL_W = 250          # top-plate area width, 240–280
PANEL_D = 190          # top-plate area depth, 180–195 (owner: closer to square, not a long box)
PLATE_T = 6            # top plate thickness (owner: heads sunk flush, stiffer)
CASE_H = 49            # bottom face to plate top, without the display housing
WALL_T = 3             # frame wall thickness
BOTTOM_T = 6           # bottom plate thickness (heads sunk flush)
CORNER_R = 18          # corner cap radius in plan view (outer)
PROFILE_FR_LEN = 194   # front and rear profile, one piece across the seam (fits the 195 bed)
CAP_LEN = (PANEL_W + 2 * WALL_T - PROFILE_FR_LEN) / 2   # corner cap leg; derived (31 at PANEL_W 250)
LEDGE_W = 6            # frame ledge under the plate edge
LEDGE_T = 6            # ledge thickness (holds the M3 insert pockets)
PLATE_GAP = 0.2        # plate edge to frame clearance (and half the seam gap)
SLEEVE_H = 6           # button sleeves under the plate
SLEEVE_WALL = 1.6
SLEEVE_FIT = 0.15      # sleeve inner clearance per side around a button body
STIFF_DEPTH = 6        # stiffening ring + ribs under the plate around each joystick
STIFF_WALL = 3
THIN_T = 2             # plate thickness left under switches, encoders, buttons, joysticks (their bushings)
CBORE_D = 6.0          # counterbore for M3 socket head cap screws (head 5.5 x 3)
CBORE_DEPTH = 3.2

# --- Layout rules ---
SEAM_CLEAR = 4         # nothing within this distance of x = 0
EDGE_MARGIN = 8        # keep-outs this far inside the plate outer edges
MIN_GAP = 4            # keep-outs on one surface at least this far apart
SCREW_CLEAR = 3        # screw centre to any keep-out
BED_USABLE = 195       # every printed part fits 195 x 195 lying flat ...
BED_Z = 190            # ... or standing, within this build height

# --- Display housing ---
TILT_DEG = 15          # display face tilt toward the user, 10–25 (owner: 25 was too steep)
DISP_PCB_W = 106            # 4.3" capacitive placeholder (real module: verify), walk 100–112
DISP_PCB_D = 68             # walk 62–74
DISP_PCB = (DISP_PCB_W, DISP_PCB_D, 1.6)
DISP_AA_W = 95              # active area
DISP_AA = (DISP_AA_W, 54)
DISP_STACK_H = 6            # PCB + glass stack height
DISP_HOLES = (98, 60)       # M2 hole pattern
DISP_BEZEL = 7              # housing border above the PCB (and at the sides: +3)
NAV_STRIP = 20              # face length below the display carrying the nav row
NAV_ROW_FROM_FRONT = 10     # nav row centre measured along the face from its front edge
HOUSING_OVERHANG = WALL_T   # housing rear flush with the back of the case (owner)
HOUSING_FRONT_H = 12        # vertical front wall under the tilted face (room for the nav tacts)
HOUSING_WALL = 2.5
DISP_BOSS_D = 5             # M2 bosses holding the display PCB behind the face
NAV_BOARD = (92, 16, 1.6)   # carrier for the 4 nav tacts, M2 holes at +-NAV_BOARD_HOLE
NAV_BOARD_HOLE = 42

# --- Tray interface and inside ---
TRAY_GRID_X = 200           # M4 insert grid, centred (clear of the board zones)
TRAY_GRID_Y = 120
TRAY_BOSS_D = 12
TRAY_BOSS_H = 9.5           # from the bottom face; stays under the joystick boxes (z 10)
M4_INSERT_OD = 5.6          # verify with calipers
M4_INSERT_LEN = 8           # verify with calipers
BATT_HATCH_X = 106          # rebate the hatch sits in (countersunk screws 5 mm in from both ends)
BATT_HATCH_Y = 45
BATT_HATCH = (BATT_HATCH_X, BATT_HATCH_Y)
BATT_HOLE_X = 84            # opening the battery passes through
BATT_HOLE_Y = 39
HATCH_T = 5                 # sunk socket heads (owner: no countersunk screws)
VIB_MOTOR_D = 10            # coin motor placeholder
VIB_MOTOR_H = 3
ANCHOR = (10, 6, 3)         # cable-tie anchor on the bottom: x, y, height
ANCHOR_SLOT = (4.5, 1.6)    # tie slot width, height (runs along y)

STANDOFF_D = 7
SEAM_POST = (20, 10)        # x, y of the posts under the plate seam
SEAM_POST_X = 20

# --- Fasteners (parts/parameters.scad) ---
M3_POCKET_D = 3.9
M3_POCKET_H = 4.5
M2_POCKET_D = 2.9
M2_POCKET_H = 4.5
M3_CLEAR_D = 3.4

# --- Bought parts ---
# JH-D400X-R4 manufacturer drawing (parts/joystick.scad models a different, small stick)
JS_CUT_D = 41          # panel hole
JS_RING_D = 53.5       # pressure ring above the panel (keep-out)
JS_MOUNT = 32.5        # 4 x M2.5 on this square
JS_MOUNT_D = 2.7       # M2.5 clearance
JS_BOX = 40.4          # control box
JS_BOX_POTS = 49.6     # box with the X/Y pots on two adjacent sides
JS_BELOW = 34          # plate top to box bottom: 33.5 on a 1.5 mm panel, the plate is THIN_T there
JS_SWEEP_R = 42        # handle edge reach from the axis at 25 deg
# toggle_switch.scad
SW_CUT_D = 6.5
SW_BODY = (13, 8, 13)
SW_NUT_AF = 9
# button_illuminated.scad
BTN_IL_CUT = (12.5, 8.5)
BTN_IL_BEZEL = (14, 10)
BTN_IL_BODY = (14, 10, 10)
# encoder.scad
EC_CUT_D = 7.2
EC_BODY = (12.5, 13.4, 6.5)
EC_NUT_AF = 10
# button_tact.scad
TACT_CUT_D = 6.8
TACT_BODY = (6, 6, 3.5)
# battery: 1S2P 18650 pack, 3.7 V 5200 mAh (DY01 / Mspalocell), JST-XH 2-pin lead
BATT_L = 68
BATT_W = 37
BATT_H = 19
BATT = (BATT_L, BATT_W, BATT_H)
BATT_BOX_WALL = 2           # box around the pack, printed with the bottom
BATT_BOX_GAP = 1            # clearance around the pack
BATT_LIP = 3                # inward lip on top of the box walls (keeps the pack down)
BATT_LIP_T = 2
BATT_PLUG_HOLE = (10, 9)    # opening in the +x end wall for the XH plug (y, z)
# main and IO PCB: not designed yet, zones kept free (board + parts + connectors)
MAIN_PCB_W = 100
MAIN_PCB_D = 45
MAIN_PCB_H = 13
IO_PCB_W = 76
IO_PCB_D = 65
IO_PCB_H = 12
# speaker.scad
SPK_OD = 28
SPK_H = 6.5
SPK_GRILLE_D = 24
# usb_c.scad / case/parameters.scad
USBC_PITCH = 17
USBC_OPENING_W = 13
USBC_OPENING_H = 8
# --- Pitches ---
TOGGLE_PITCH = 17
ILLUM_PITCH = 18
NAV_PITCH = DISP_AA_W / 4      # 4 nav keys spread evenly under the screen
