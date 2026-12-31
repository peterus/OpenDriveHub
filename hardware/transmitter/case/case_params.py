"""The sizes of the transmitter case, in mm and degrees. Where things sit is in layout.py.

This file is the source of truth for the sizes of the bought parts. Coordinates: X right, Y away
from the user (toward the display), Z up, z = 0 the bottom face, origin at the centre of the case
footprint.
"""

# --- Case (driving parameters carry their allowed range) ---
PANEL_W = 250          # top-plate area width, 248–280 (the battery box stands between the sticks)
PANEL_D = 190          # top-plate area depth, 185–195 (owner: closer to square, not a long box)
PLATE_T = 6            # top plate thickness (owner: heads sunk flush, stiffer)
CASE_H = 49            # bottom face to plate top, without the display housing, 44–51 (lower: the joystick boxes
                       # come down to the tray bosses; higher: the display cable has too little slack)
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
TILT_DEG = 15          # display face tilt toward the user, 12–25 (owner: 25 was too steep)
# Waveshare 3.5" capacitive LCD (SKU 29318), maker's drawing and STEP. The 15-pin connector is at the
# left short edge seen from the front (module turned that way: nearest to J401 of the main board).
DISP_GLASS_W = 92.44
DISP_GLASS_D = 61
DISP_GLASS_T = 2.05
DISP_PANEL = (83.06, 54.5, 2.65)      # LCD between glass and PCB
DISP_PCB = (83.44, 55.16, 1.6)
DISP_PCB_DU = -2.7                    # PCB centre from the glass centre, toward the connector
DISP_AA_W = 73.44                     # active area, centred on the glass
DISP_AA = (DISP_AA_W, 48.96)
DISP_NUT_PITCH = (73.84, 45.56)       # 4 M3 threaded spacers on the PCB back
DISP_NUT = (5.5, 4)                   # diameter, height
DISP_NUT_DEPTH = 10.3                 # glass front to spacer end
DISP_CONN = (6, 22, 8.2)              # GH connector with plug on the PCB back
DISP_CONN_U = -36.6                   # its centre from the glass centre
DISP_BAR = (106, 8, 3)                # two printed bars clamp the module: spacers and housing bosses
DISP_BAR_BOSS_U = 50.4
DISP_BEZEL = 6              # face length behind the glass (rear wall and the tilted glass edge)
NAV_STRIP = 20              # face length below the display carrying the nav row
NAV_ROW_FROM_FRONT = 10     # nav row centre measured along the face from its front edge
HOUSING_OVERHANG = WALL_T   # housing rear flush with the back of the case (owner)
HOUSING_FRONT_H = 14        # vertical front wall under the tilted face (room for the display bars)
HOUSING_WALL = 2.5
NAV_BOSS_D = 5              # M2 bosses holding the nav carrier behind the face
NAV_BOARD = (92, 16, 1.6)   # carrier for the 4 nav tacts, M2 holes at +-NAV_BOARD_HOLE
NAV_BOARD_HOLE = 42

# --- Tray interface and inside ---
TRAY_GRID_X = 200           # M4 insert grid, centred (clear of the board zones)
TRAY_GRID_Y = 120
TRAY_BOSS_D = 12
TRAY_BOSS_H = 9.5           # from the bottom face; stays under the joystick boxes (z 10)
M4_INSERT_OD = 5.6          # verify with calipers
M4_INSERT_LEN = 8           # verify with calipers
BATT_HATCH_X = 97           # rebate the hatch sits in (screws 5 mm in from both ends)
BATT_HATCH_Y = 59
BATT_HATCH = (BATT_HATCH_X, BATT_HATCH_Y)
BATT_HOLE_X = 75            # opening for the battery and its plug: the inside of the battery box
BATT_HOLE_Y = 53
HATCH_T = 5                 # sunk socket heads (owner: no countersunk screws)
GUIDE_H = 9                 # cable guides under the top plates: depth of the channel
GUIDE_WALL = 1.6
GUIDE_LONG = 8              # length of one piece of wall; the cables leave through the gaps between them
GUIDE_NOSE_T = 1            # tip of the noses that keep the cables in; 45 deg below, prints without support
GUIDE_MAIN_W = 12           # clear width of the channel over the plugs of the main PCB
GUIDE_SIDE_W = 10           # and of the two that lead to it

STANDOFF_D = 7
SEAM_POST = (20, 10)        # x, y of the posts under the plate seam
SEAM_POST_X = 20

# --- Fasteners ---
M3_POCKET_D = 3.9
M3_POCKET_H = 4.5
M2_POCKET_D = 2.9
M2_POCKET_H = 4.5
M3_CLEAR_D = 3.4

# --- Bought parts ---
# joystick JH-D400X-R4, manufacturer drawing
JS_CUT_D = 41          # panel hole
JS_RING_D = 53.5       # pressure ring above the panel (keep-out)
JS_MOUNT = 32.5        # 4 x M2.5 on this square
JS_MOUNT_D = 2.7       # M2.5 clearance
JS_BOX = 40.4          # control box
JS_BOX_POTS = 49.6     # box with the X/Y pots on two adjacent sides
JS_BELOW = 34          # plate top to box bottom: 33.5 on a 1.5 mm panel, the plate is THIN_T there
JS_SWEEP_R = 42        # handle edge reach from the axis at 25 deg
# toggle switch
SW_CUT_D = 6.5
SW_BODY = (13, 8, 13)
SW_NUT_AF = 9
# illuminated button
BTN_IL_CUT = (12.5, 8.5)
BTN_IL_BEZEL = (14, 10)
BTN_IL_BODY = (14, 10, 10)
# rotary encoder EC11
EC_CUT_D = 7.2
EC_BODY = (12.5, 13.4, 6.5)
EC_NUT_AF = 10
# tact switch of the nav keys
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
BATT_LEAD_GAP = 5           # extra length beside the pack for its lead
BATT_PLUG_SPACE = 15        # beside the pack for the XH plug on the main board's connector
BATT_NOTCH_W = 10           # notch in the box wall the board connector drops into (open at the top)
# main PCB: hardware/transmitter/pcb/main (board.md): 150 x 64, parts on top, centred in the case
MAIN_PCB_W = 150
MAIN_PCB_D = 64
MAIN_PCB_H = 13.4           # board and mated XH plugs
MAIN_X1 = 75                # its right edge
MAIN_HOLES = ((3.5, 3.5), (39.5, 3.5), (110.5, 3.5), (146.5, 3.5),       # M2, from the top left corner of the
              (13.475, 26.4), (136.525, 26.4), (82, 22),                 # board file (y down); the last four
              (3.5, 60.5), (39.5, 60.5), (110.5, 60.5), (146.5, 60.5))   # are at the rear wall
MAIN_LEDGE_PINS = ((22.25, 59.05), (128.8, 59.05), (99, 57.62))  # pins over the frame ledge: J710, J610, J301
DRIVER_NOTCH_W = 5          # notch in the upper ledge over each board screw at the wall, for the screwdriver
PLUG_NOTCH_W = 10           # and over the plugs J710 and J610, so that they can be pulled
PIN_RELIEF = (7, 5, 3)      # pocket in the ledge under each: x, y, depth
WALL_GAP = 0.3              # board edge to the rear wall
BOARD_Z = 13                # underside of the board: 1 mm above the frame ledge
BOARD_T = 1.6
# openings in the rear wall for USB-C and microSD of the main PCB
USBC_OPENING_W = 13
USBC_OPENING_H = 8
SD_OPENING_W = 16
SD_OPENING_H = 9.8
SD_RECESS = (20, 14, 1.5)   # finger recess on the outside: width, height, depth
# power button (momentary, soft latch, J202) and stick-on 2.4 GHz antenna: placeholders, verify when bought
PWR_CUT_D = 12.2
PWR_NUT = (16, 3)
PWR_DEPTH = 22              # inside the wall
PWR_Y = 22
ANTENNA = (0.6, 45, 15)     # thickness, length, height
# --- Pitches ---
TOGGLE_PITCH = 17
ILLUM_PITCH = 18
NAV_PITCH = DISP_AA_W / 4      # 4 nav keys spread evenly under the screen
