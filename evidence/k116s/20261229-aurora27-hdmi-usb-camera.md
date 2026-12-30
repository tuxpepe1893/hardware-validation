# K116s: HDMI, HDCP, USB storage and Center Stage

29 December 2026, MacBook Pro 16-inch M5 Pro (`Mac17,12`), Arch Linux ARM Minimal with Hyprland 0.57.2.

- Kernel `7.4.0-aurora27` (`ec75a78e4884`), Stage 2 `1.0.0b23.2-2-gf9939cd4`, OS firmware 27.2

## HDMI output

LG UltraGear on the HDMI port, 1920x1080 maximum, next to the built-in display. Modes were set in Hyprland and read back from it 5 to 6 seconds later:

| Mode | Set |
|---|---|
| 1920x1080 at 120 Hz (on connect) | yes |
| 1920x1080 at 143.98 Hz | yes |
| 1920x1080 at 60 and 50 Hz | yes |
| 1280x1024 at 75 Hz | yes |
| 1280x720 at 60 Hz | yes |

- The tester used the desktop on this monitor and read on-screen messages on it.
- Unplugged and plugged back in twice: back at 1920x1080 and 143.98 Hz by itself each time.
- Hyprland ran with `cursor.no_hardware_cursors = 1`, because of [linux#9053](https://github.com/aurora-silicon/linux/issues/9053). A hardware pointer over HDMI was not tested.
- Each mode change logs DCP firmware messages (`read_pmu_data_sync: pmu ram read error (e00002d8)`, `updateFrequencies EDT ERROR`), with no visible effect. J614s logs the same kind.
- 4K was not tested; this monitor has none. `vrr_capable` is 0 on it.
- Sound: the sink takes a silent 48 kHz stereo S24 stream and its position advances. Nobody listened, so `display-audio` stays untested.

## HDCP

A small KMS program took DRM master on an empty console, asked for each type on the HDMI connector, and restored `Content Protection` to 0:

```text
type 0: Desired -> 2 in 2.29 s (ENABLED)
type 1: Desired -> 2 in 0.82 s (ENABLED)
apple-dcp 2b2e00000.dcp: HDCP: encrypted, type 0 (repeater)
apple-dcp 2b2e00000.dcp: HDCP: encrypted, type 1 (repeater)
```

HDMI only; not tested over USB-C.

## USB storage

One 30.8 GB USB 3 drive (vfat, `usb-storage`), moved between the three USB-C ports. Mounted read-only, 20 files (1076 MB) read twice and hashed:

| Port | Controller | Link | Reads | Speed |
|---|---|---|---|---|
| Right | `382280000.usb` | 5 Gbit/s | identical | 113 and 130 MB/s |
| Left | `2a2280000.usb` | 5 Gbit/s | identical | 116 and 128 MB/s |
| Left | `2aa280000.usb` | 5 Gbit/s | identical | 117 and 127 MB/s |

No USB or I/O errors in the kernel log. Writing, 10 Gbit/s and Thunderbolt were not tested.

## Center Stage

`aurora-camera-denoise-framing` 0.1.0-18 with OpenCV 5.1.0, after a restart of the user service:

- The filter reports `framing.supported=true`, and the framing library is loaded in the running process.
- Automatic framing (`framing=on`, `zoom=0.0`) and a fixed zoom of 2.0 were accepted. 1609 frames, no errors.
- Automatic framing, watched by the tester while moving for 30 seconds: **the tracking kept cutting in and out**. The cause is not known. Whether the face detector lost the face was not logged.
- The camera node offers 1920x1080 only; a request for 4032x3024 returns 1920x1080.
- No Desk View node.
