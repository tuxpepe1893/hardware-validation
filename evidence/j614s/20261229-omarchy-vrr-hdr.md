# J614s VRR and HDR on Omarchy (Arch Linux ARM), 2026-12-29

MacBook Pro 14" M4 Pro (`j614s`, 12-core CPU). Sanitized: usernames, hostnames,
serial numbers and local paths are left out.

## Identity

| Item | Value |
| --- | --- |
| System | Arch Linux ARM with Omarchy (`omarchy-dev 4.6.0.r9917.g115a307-1`, `omarchy-mac 0.2.14-6`, `omarchy-mac-boot 20261219-1`) |
| Compositor | Hyprland 0.57.2-32 (upstream 0.57.2, commit `11cbc6c577b84ffb1edf4df3fc5b6128c3ae6947`) |
| Kernel | `linux-aurora 7.3.0.aurora22-1` = `06e433eff82483c8dfcc2b41e2780637d8b3050c`, `7.3.0-22-1-ARCH` |
| Aura | stage 1 `1.0.0b21`, stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`) |
| Firmware | OS FW 26.6.2 |

Only the internal `eDP-1` was connected (`3024x1964@120`, scale `1.3333334`).
No kernel, kernel cmdline or config files were changed for these tests; the
display changes were Hyprland runtime state and were restored at the end.

## VRR

Baseline: `eDP-1` at `3024x1964@120`, `XRGB8888`, `cm=edid`, `vrr: false`,
`misc:vrr = 0`.

Test: `hyprctl eval 'hl.config({ misc = { vrr = 2 } })'`, then a fullscreen
`ffplay` with `testsrc2=size=1920x1080:rate=48`. `VRR_ENABLED` of the active
CRTC and `vrr_capable` were read through the KMS property ioctls at 20 Hz.

```text
connector 49: vrr_capable=1
15:59:15.190 crtc 47 3024x1964@120 VRR_ENABLED=0
15:59:15.792 crtc 47 3024x1964@120 VRR_ENABLED=1
15:59:22.718 crtc 47 3024x1964@120 VRR_ENABLED=0
```

Hyprland reported `vrr: true` during the fullscreen client and `vrr: false`
after it exited; the mode stayed `3024x1964@120`, `XRGB8888`, `cm=edid`.
`hardwareDetails.vrrCapable` is `true`.

Kernel DCP lines from 15:58:55 to 15:59:30 (all display lines in that window):

```text
15:59:15 apple-dcp ... FramebufferDCP.cpp:6854: IOMFBParameter_adaptive_sync Req minRR = 0x180000, mediaTargetRate = 0x0, Fractional Rate = 0
15:59:22 apple-dcp ... FramebufferDCP.cpp:6854: IOMFBParameter_adaptive_sync Req minRR = 0x780000, mediaTargetRate = 0x0, Fractional Rate = 0
```

`minRR` is 16.16 fixed point: `0x180000` = 24 Hz, `0x780000` = 120 Hz.
No mode switch or DCP error occurred, and `misc:vrr` was restored to `0`.

Not tested: frame presentation cadence, games, external displays, rates below
48 fps, `s2idle` with VRR on.

## HDR

### Capability and output setup

EDID of `eDP-1`:

```text
Bits per primary color channel: 10
Colorimetry Data Block:
  BT2020RGB
HDR Static Metadata Data Block:
  Traditional gamma - SDR luminance range
  SMPTE ST2084
  Desired content max luminance: 160 (1600.000 cd/m^2)
  Desired content max frame-average luminance: 160 (1600.000 cd/m^2)
  Desired content min luminance: 0 (0.000 cd/m^2)
```

Hyprland `hardwareDetails`: `hdr: true`, `chroma: true`, `bt2020: true`.
Omarchy's default wide-gamut rule keeps `eDP-1` on `cm=edid` (HDR off). HDR
was enabled at runtime with:

```lua
hl.monitor({ output = "eDP-1", cm = "hdr", bitdepth = 10 })
```

During HDR mode:

- Hyprland: `3024x1964@120`, `XRGB2101010`, `colorManagementPreset: hdr`,
  `sdrBrightness: 1`, `sdrSaturation: 1`, `sdrMinLuminance: 0.2`,
  `sdrMaxLuminance: 80`, `vrr: false`.
- `modetest`: `Colorspace = 9` (`BT2020_RGB`), `PQ_REFERENCE_LUMINANCE = 100`,
  `vrr_capable = 1`.
- `HDR_OUTPUT_METADATA` blob (32 bytes):

```text
000000000200488a08393421aa9b9619
fc08133d424040060000400640060000
```

Decoded with the DRM layout: `metadata_type = 0`, `eotf = 2` (PQ), primaries
R(0.708, 0.292) G(0.170, 0.797) B(0.131, 0.046), white point (0.3127, 0.3290),
max mastering luminance 1600 cd/m^2, min 0, maxCLL 1600, maxFALL 1600.

### End-to-end playback

A 1280x720 30 fps 10-bit FFV1 Matroska test file was generated for each PQ
level as a uniform full-screen field: BT.2020 primaries, SMPTE ST 2084
transfer, limited-range Y10 codes 509 / 573 / 674 / 768 for 100 / 203 / 600 /
1600 nits. SDR white was BT.709 limited-range Y10 940.

Played fullscreen with mpv 0.42.0 (libplacebo 7.387.0) and
`--no-config --fs --no-audio --loop-file=inf --target-colorspace-hint=yes`
(and `--target-colorspace-hint=no` for the control):

- mpv: `VO: [gpu-next] 1280x720 yuv420p10`
- Wayland debug: mpv created a `wp_color_manager_v1` image description with
  `primaries_named(6)` (BT.2020), `tf_named(11)` (PQ),
  `set_luminances(0, 10000, 203)`, mastering primaries, mastering luminance
  `(0, 1600)`, `set_max_cll(1600)`, and called
  `set_image_description`. It logged `primaries: bt.2020, transfer: pq` and
  `target: min_luma=0, max_luma=1600, max_cll=1600, max_fall=1600`.
- During PQ 1600 playback Hyprland still reported `XRGB2101010`, `cm=hdr`;
  `modetest` still reported `Colorspace = 9` and the same HDR metadata blob.

System power was read from the SMC `power73_input` hwmon channel, once per
second for 10 s after a 2 s settle (settled value = mean of the last 4
samples). AC was connected, backlight stayed at `108/600` (sysfs readback)
and the same mpv invocation was used for every case. Two passes in different
case order:

| Case | Pass 1 | Pass 2 |
| --- | ---: | ---: |
| Idle desktop | 7.83 W | 7.75 W |
| SDR white before | 11.49 W | 11.49 W |
| PQ 100 | 11.85 W | 11.90 W |
| PQ 203 | 12.41 W | 12.39 W |
| PQ 600 | 13.95 W | 13.89 W |
| PQ 1600 | 16.92 W | 16.95 W |
| PQ 1600 without color hint | 12.15 W | — |
| SDR white after | 12.53 W | 12.27 W |

Against the internal-panel HDR bar used by `j516s`:

- PQ 100 within 10 % of SDR white: +3.1 % / +3.6 %
- PQ 1600 at least 5 W above SDR white: +5.43 W / +5.46 W
- monotonic: PQ 100 <= 203 <= 600 <= 1600 in both passes
- SDR white after within 10 % of SDR white before: +9.0 % / +6.8 %
- the no-hint control was 12.15 W, far below PQ 1600

No `apple-dcp`/DRM/display lines and no DCP errors appeared in the kernel log
during the HDR power passes (only unrelated firewall messages).

### Notes and limits

- Luminance and local dimming were not measured with a meter; the evidence is
  the PQ-dependent system power response above.
- After returning with `hyprctl reload` to `XRGB8888`, `cm=edid`,
  `Colorspace = Default (0)`, `vrr: false` and `misc:vrr = 0`, Hyprland 0.57.2
  left the `HDR_OUTPUT_METADATA` property blob populated on the connector
  (not investigated further).
- HDR was tested only on the internal panel with runtime `cm=hdr`; default
  Omarchy configuration, external displays, Dolby Vision/HDR10+ metadata and
  `cm_auto_hdr` behavior were not tested.
