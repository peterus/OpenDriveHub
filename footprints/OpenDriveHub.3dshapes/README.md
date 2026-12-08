# OpenDriveHub 3D models

Project-local STEP models for parts the KiCad library does not cover.

| File | Part | Source | Placement in the board footprint |
|---|---|---|---|
| ESP32-S3-WROOM-1U.step | Espressif ESP32-S3-WROOM-1U | espressif/kicad-libraries on GitHub (3dmodels/espressif.3dshapes), unchanged | RF_Module:ESP32-S3-WROOM-1U, offset (-9, -9.6, 0) |
| USB_C_Receptacle_G-Switch_GT-USB-7010ASV.step | G-Switch GT-USB-7010ASV | EasyEDA model of the fab's stock part C2988369, converted with easyeda2kicad 1.0.1 | Connector_USB:USB_C_Receptacle_G-Switch_GT-USB-7010ASV, offset (0, 1.325, 0) |
| JST_GH_BM15B-GHS-TBT_1x15-1MP_P1.25mm_Vertical.step | JST BM15B-GHS-TBT (GH, 15 pins, vertical) | Built from the KiCad library model JST_GH_BM14B-GHS-TBT (KiCad has no 15-pin one): cut between pins 7 and 8, one pitch repeated, re-centred (CadQuery 2.8); single colour | Connector_JST:JST_GH_BM15B-GHS-TBT_1x15-1MP_P1.25mm_Vertical, offset (0, 0, 0) |

The models are third-party files under their publishers' terms; they are
only used for 3D views and case-fit checks.
