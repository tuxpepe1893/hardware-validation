# J614s Center Stage camera on Omarchy (Arch Linux ARM), 2026-12-29

MacBook Pro 14" M4 Pro (`j614s`, T6040, IMX958). Sanitized: usernames,
hostnames, network identifiers, serial numbers and local paths are left out.
No camera frames are retained or published.

## Identity

| Item | Value |
| --- | --- |
| System | Arch Linux ARM with Omarchy Mac |
| Kernel | `linux-aurora 7.3.0.aurora22-1` = `06e433eff82483c8dfcc2b41e2780637d8b3050c`, `7.3.0-22-1-ARCH` |
| Aura | stage 1 `1.0.0b21`, stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`), U-Boot `2026.07-g84382f65f672-dirty` |
| Firmware | OS FW 26.6.2 |
| Camera | `apple-isp` `580000000.isp` (sensor `0x958`), `/dev/video0` "MacBook Pro Camera" |
| Center Stage | `apple,center-stage` present in the `isp@580000000` device-tree node |
| Userspace filter | Public `aurora-silicon/camera-denoise` `07fa4a6ec7157779cbabc6d592ad676bc485305c` (version 0.1.0), built with OpenCV 5.1.0, meson 1.13.1, ninja 1.13.2 |

The filter was built from source with:

```
meson setup build --prefix=/usr --libdir=lib -Dframing=enabled -Dgpu=auto -Ddaemon=enabled
ninja -C build
meson test -C build
```

All 20 tests passed. The system-wide install provided
`/usr/bin/aurora-camera-denoise`, `/usr/lib/aurora-camera-denoise/` (including
`libaurora-camera-framing.so`, `cdn-backend-ane.so` and `cdn-backend-ave.so`),
the WirePlumber camera rules and the user unit
`aurora-camera-denoise.service`. The user service is enabled and active.

Before any camera stream was opened after starting the service, PipeWire
published the filter node
`aurora_camera_denoise.v4l2_input.platform-580000000.isp` with:

```
camera.framing.supported = true
camera.zoom.min = 1.0
camera.zoom.default = 1.5
camera.zoom.max = 3.0
```

The raw V4L2 node remained `v4l2_input.platform-580000000.isp`; the service log
reported `board sensor:imx958-uw, mode auto`, `11 formats`, and while streaming
`MacBook Pro Camera: 1280x720@30/1, temporal cpu, low light ane` with the
`h16g-640x360` ANE workload running.

## Full-resolution modes

`v4l2-ctl -d /dev/video0 --list-formats-ext` exposes 11 NV12 modes, including
`3040x2880` and `2880x2880`. A `4032x3024` NV12 request negotiates `3040x2880`
(3072 bytes per line, 13,271,040 bytes image).

- `v4l2-ctl -d /dev/video0 --set-fmt-video=width=4032,height=3024,pixelformat=NV12 --stream-mmap --stream-count=30 --stream-to=/dev/null`: 30 frames, `rc=0`.
- `v4l2-ctl -d /dev/video0 --set-fmt-video=width=1920,height=1080,pixelformat=NV12 --stream-mmap --stream-count=30 --stream-to=/dev/null`: 30 frames, `rc=0`.

No ISP or ANE errors were logged. The kernel does log two pre-existing setup
gaps on this install: `setfile 'apple/isp_2224_01XX.dat' missing, streaming
without sensor tuning` and `no apple/ispane-j614s.afpp (-2): no ANE endpoint, no
MLVNR`. The owner reported the live image quality as poor; the Centre Stage
framing itself worked. These gaps are independent of the framing plugin.

## Auto-framing

The live preview ran through the filter node at `1280x720@30` NV12 using
GStreamer `pipewiresrc ! videoconvert ! waylandsink`. The owner moved side to
side and nearer/farther in front of the uncovered camera while
`aurora-camera-denoise --ctl framing=on` with `zoom=0.000` (automatic zoom) was
active; the owner visually confirmed that the crop and zoom followed the face.
`libaurora-camera-framing.so` was mapped in the running daemon. Setting
`zoom=2.0` with framing on was accepted and read back as `zoom=2.000`
(`zoom.min=1.0`, `zoom.max=3.0`). Afterwards `framing=off,zoom=0.0` was restored
and the preview was stopped. The only filter log message was an OpenCV warning
`setPreferableTarget Targets are not supported by the new graph engine for
now`; there were no kernel, ISP, ANE, or service errors.

## Desk View

Only one camera video node exists on this boot: `/dev/video0` (`apple-isp`,
"MacBook Pro Camera"). There is no `/dev/video1` "Desk View Camera" node on OS
FW 26.6.2. On the same SoC T6040 (`j616s`) with OS FW 27.2 the Desk View node
exists but capture fails with `OPCODE 0x0a42 (-62)`; this remains tracked in
[linux#4398](https://github.com/aurora-silicon/linux/issues/4398). Desk View
is therefore not validated on `j614s` and the row remains partial.

## Scope

Covered: full-resolution modes (30-frame NV12 captures at 3040x2880 and
1920x1080), userspace PipeWire filter and framing properties, live auto-framing
with moving face and fixed zoom 2.0, owner eyes-on confirmation. Not covered:
Desk View (no node on this firmware; same-SoC 27.2 failure in linux#4398),
fresh-boot auto-start of the installed service (service was started and
WirePlumber restarted in the same boot), and sensor-tuning image quality
(missing `apple/isp_2224_01XX.dat`). No frames were saved or published.
