# J614s notch support on Omarchy (Arch Linux ARM), 2026-12-29

MacBook Pro 14" M4 Pro (`j614s`, 12-core CPU, 48 GB RAM). Sanitized: usernames,
hostnames, serial numbers and local paths are left out.

## Identity

| Item | Value |
| --- | --- |
| System | Arch Linux ARM with Omarchy (`omarchy-dev 4.6.0.r9917.g115a307-1`, `omarchy-mac 0.2.14-6`, `omarchy-mac-boot 20261219-1`) |
| Compositor | Hyprland 0.57.2 (upstream 0.57.2, commit `11cbc6c577b84ffb1edf4df3fc5b6128c3ae6947`) |
| Kernel | `linux-aurora 7.3.0.aurora22-1` = `06e433eff82483c8dfcc2b41e2780637d8b3050c`, `7.3.0-22-1-ARCH` |
| Aura | stage 1 `1.0.0b21`, stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`) |
| Firmware | OS FW 26.6.2 |

No kernel, cmdline or config changes were made for this check.

## Notch

Device tree and kernel:

```text
/sys/firmware/devicetree/base/dcp@402e00000/apple,notch-height: 00 00 00 4a (74 px)
/sys/firmware/devicetree/base/chosen/asahi,show-notch: 31 00 (1)
/sys/firmware/devicetree/base/chosen/aurora,show-notch: 31 00 (1)
apple-dcp 402e00000.dcp: Detected display with notch of 74 pixel (shown)
```

Connector state and geometry:

```text
/sys/class/drm/card1-eDP-1/status: connected
/sys/class/drm/card1-eDP-1/enabled: enabled
/sys/class/drm/card1-eDP-1/dpms: On
/sys/class/drm/card1-eDP-1/notch: shown
```

`panel_geometry`:

```text
panel_width 3024
panel_height 1964
width_mm 302
height_mm 196
adj_height_mm 189
ppi 254
corner_radius 39 39 0 0
notch_rows 74
safe_area 0 74 3024 1890
safe_area_top_insets 39 39
safe_area_bottom_insets 0 0
safe_area_top_left 39 0 1279 74
safe_area_top_right 1706 0 1279 74
cutout 1328 0 368 63 0 20 10 10
camera_above_active_area 0
scanout_offset_y 0
```

Hyprland reports the internal panel at its native full-panel mode
`eDP-1 3024x1964@120` with scale `1.3333334`, `reserved` top `48` logical px
and `dpmsStatus: true`. The owner visually confirmed that the desktop fills the
full panel.

## Desktop safe area

Omarchy Shell is notch-aware on `eDP-1`: the `omarchy-bar` layer covers the top
`48` logical px (`64` physical px at scale `1.3333334`, matching the `63` px
visible cutout). The center bar widgets are moved away from the cutout instead
of being drawn beneath it; the left workspaces and right clock/status widgets
remain visible beside the notch.

Tiled windows on `eDP-1` are placed at `60` logical px below the monitor top
(`80` physical px), which clears the `74` px notch safe area. A screenshot taken
during the check showed the bar content on both sides of the empty center notch
region and the window top below it.

## Notes

In `shown` mode a fullscreen application uses the full `3024x1964` output, so
the physical notch can cover content at the top center; an earlier fullscreen
game run (Assetto Corsa Competizione) showed this. Runtime switching to the
hidden-notch mode (`3024x1890`) was not exercised in this pass.
