# j813 Hardware Validation Sweep — Kernel 7.4.0 (`ea9febb17d1c`) / Aura 1.0.0b23.2

Date: 2026-12-25

## Environment

- Board: MacBook Air 13" M5 (`apple,j813`, `apple,t8142`), 24 GB RAM (`22Gi` usable), 10 CPU / 10 GPU cores (`m5-10c10g`, G17G C0 rev `0x20`), 1 TB NVMe (`APPLE SSD AP1024Z`, fw `241.60.3`)
- Distro: Arch Linux ARM (`aarch64`)
- Kernel: `7.4.0-1-81-j813core-ARCH` (`linux-aurora-j813-core 7.4.0.aurora1-81`, built from `ea9febb17d1c` with 0 kernel source patches)
- Cmdline: `root=UUID=<redacted> rw rootflags=subvol=root plymouth.ignore-serial-consoles arm64.nomte user4k=on`
- Boot/Firmware (from device tree):
  - `asahi,iboot1-version`: `mBoot-20457.61.4`
  - `asahi,iboot2-version`: `mBoot-20457.41.3`
  - `aurora,aura-stage1-version`: `1.0.0b23`
  - `aurora,aura-stage2-version`: `1.0.0b23.2`
  - `asahi,os-fw-version`: `27.2`
  - `asahi,system-fw-version`: `unknown`
  - `u-boot,version`: `2026.07-aurora-src.20261223153824-ge42101402032`
- Userspace:
  - `mesa-aurora 1:27.0.0_devel.202612232225.6e98bc6c876-1` (Borealis)
  - `libva-v4l2-request-avd 1.3.r11-31`
  - `speakerguardd-v2 1.0.0alpha.2-48`
  - `aurora-camera-denoise 0.1.0-18`, `aurora-camera-denoise-framing 0.1.0-18`
  - Wi-Fi firmware: `Rev 93.1.7 PrxB1 dF=0` (`apple_centauri`)
- Taint: `12292` (out-of-tree DKMS `btcentauri` loaded; `bluetooth` row intentionally skipped).
- Local deviations / skipped rows:
  - `boot`: skipped (systemd zram0 setup unit failed on boot; `arm64.nomte` and DKMS taint active).
  - `mte`: skipped (`arm64.nomte` set on cmdline).
  - `sme`: skipped (`SYS_ID_AA64SMFR0_EL1` masked to 0 in this kernel build; `AT_HWCAP2` reports `SME=0`).
  - `bluetooth`: skipped (local DKMS `btcentauri` build loaded).
  - `input`: skipped (local `libinput` patch active).
  - `nvram`: read-only check only (`aurora-nvram read` returned 40 keys; write/persistence not re-tested, existing entry kept).
  - `usb`: no USB devices currently attached; `sn201202x` USB4/TB routers bound (`3-0a`, `3-0c`), 3 Type-C ports and 2 Thunderbolt domains present (existing entry kept).
  - `deep-sleep`, `s2idle`, `reboot`: not re-run on `ea9febb17d1c`.

## Video & Codec Results

Device node numbering on `7.4.0-1-81-j813core-ARCH`:
- `/dev/video0`: `MacBook Air Camera` (`4a0000000.isp`)
- `/dev/video1`: `Desk View Camera` (`4a0000000.isp:desk`)
- `/dev/video10` (enc) / `/dev/video11` (dec): `Apple ProRes encoder` (`3a1000000.prores`, id `0x40018`)
- `/dev/video12` (enc) / `/dev/video13` (dec): `Apple JPEG encoder` (`301000000.jpeg`, HWREV `0x110010`)
- `/dev/video14` (enc) / `/dev/video15` (dec): `Apple JPEG encoder` (`301060000.jpeg`, HWREV `0x110010`)
- `/dev/video16`: `avd` (`501080000.avd`)
- `/dev/video17`: `Apple AVE video encoder` (`281100000.video-codec`)
- `/dev/video18`: `Apple scaler/CSC` (`305000000.scaler`, MSR23)

0 new codec or DART faults in `dmesg` across all tests below.

### `video` — AVD stateless decode (`/dev/video16`)
640x480@30, 30 frames via GStreamer `v4l2codecs`:
- H.264 (`v4l2slh264dec`): 13824000 B, PSNR `y:43.78 u:43.45 v:44.38 average:43.82 dB`
- HEVC (`v4l2slh265dec`): 13824000 B, PSNR `y:42.64 u:42.35 v:42.54 average:42.57 dB`
- VP9 (`ivfparse ! vp9parse ! v4l2slvp9dec`): 13824000 B, PSNR `y:42.34 u:41.47 v:41.05 average:41.95 dB`
- `vainfo` (`libva-v4l2-request-avd 1.3.r11-31`): reports H.264, HEVC, HEVC Main10 (`VLD` + `EncSlice`), VP9 Profile 0/2 (`VLD`), AV1 Profile 0 (`VLD`), and `VideoProc` (`/dev/video18`).

### `av1` — AVD stateless AV1 decode (`/dev/video16`)
640x480@30, 15 frames via GStreamer `v4l2slav1dec`:
- 6912000 B, PSNR `y:54.17 u:53.52 v:53.83 average:54.00 dB`

### `video-enc` — AVE video encode (`/dev/video17`)
640x480@30 NV12, 2 Mbps, 30 frames:
- `h264_v4l2m2m`: 259548 B MP4 (`h264,640,480,30`), aligned PSNR `y:49.07 u:47.41 v:47.52 average:48.47 dB`
- `hevc_v4l2m2m`: 261726 B MP4 (`hevc,640,480,30`), decoded via AVD `v4l2slh265dec` PSNR `y:51.38 u:48.71 v:48.79 average:50.32 dB` (frame 0 bit-identical across sw/vaapi/avd, PSNR `44.58 dB`)
- `hevc_vaapi`: PSNR `y:51.23 u:48.26 v:48.34 average:50.02 dB`

### `jpeg` — Dual `apple-jpeg` M2M engines (`301000000.jpeg`, `301060000.jpeg`)
Direct V4L2 M2M (`VIDIOC_*` C harness, 1920x1080 NV12 -> JPEG -> NV12, handling `V4L2_EVENT_SOURCE_CHANGE` dynamic resolution on decode):
- Engine 0 (`/dev/video12` -> `/dev/video13`): enc `77578 B` baseline JPEG (`yuvj420p`, `SOI=True`, `EOI=True`), dec `1920x1088` stride-aligned (`3133440 B`), unpadded `3110400 B`, PSNR `y:43.36 u:40.11 v:38.29 average:41.44 dB`
- Engine 1 (`/dev/video14` -> `/dev/video15`): enc `77578 B` baseline JPEG (`yuvj420p`, `SOI=True`, `EOI=True`), dec `1920x1088` stride-aligned (`3133440 B`), unpadded `3110400 B`, PSNR `y:43.36 u:40.11 v:38.29 average:41.44 dB`
- Both engines bit-identical on encode and decode.

### `prores` — `apple-prores` M2M (`3a1000000.prores`, `/dev/video10` -> `/dev/video11`)
Direct V4L2 M2M (`VIDIOC_*` C harness, 1920x1080 NV16 -> `PRES` -> NV16, setting `OUTPUT` `sizeimage` for compressed bitstream):
- Encode: `280638 B` (`icpf=True`)
- Decode: `4147200 B` (exact match to source), round-trip `MSE=0.0071`, `PSNR=69.62 dB`

### `scaler` — `apple-scaler` MSR23 M2M (`305000000.scaler`, `/dev/video18`)
Direct V4L2 M2M (`VIDIOC_*` C harness, 640x480 NV12 -> `AR24`):
- `640x480`: `1228800 B` (expected `1228800`), `nonzero=True`, `unique=36`
- `320x240`: `307200 B` (expected `307200`), `nonzero=True`, `unique=109`
- `1280x720`: `3686400 B` (expected `3686400`), `nonzero=True`, `unique=62`

## Non-Video Results

### `display` & `notch`
- `card1-eDP-1`: connected, mode `2560x1664`; `card1-DP-1`, `card1-DP-2` disconnected.
- Backlight `apple-panel-bl`: write/readback/restore `99 -> 149 -> 99` (max `500`).
- Notch (`apple-dcp 286e00000.dcp`): `Detected display with notch of 64 pixel (shown)`; sysfs `notch=shown`, `notch_rows=64`, `safe_area 0 64 2560 1600`, `cutout 1125 0 310 58 0 20 9 9`.

### `gpu`
- Probe (`dmesg`): `drm_aurora 582600000.gpu: Aurora GPU: Apple G17G (M5, J813) (board J813, ID variant 2, 1 die(s)): 1 clusters x 10 cores, 10 of 10 cores enabled, revision 0x20`
- `drm_aurora` with Borealis (`Mesa 27.0.0-devel (git-6e98bc6c87)`) on `Apple M5 (G17G C0)` (`vendorID=0x106b`, `deviceID=0x8142`).
- Vulkan `1.4.370` (`DRIVER_ID_AURORA_BOREALIS`), OpenGL `4.6` (Core/Compat), GLES `3.2`.
- `agx_stats`: `pstate_status valid`, reached `pstate 12` (`achieved_frequency_hz 1578000000`, `1578 MHz`); 0 GPU fault/error lines in `dmesg`.

### `camera`
- `/dev/video0` (`MacBook Air Camera`, NV12 `1280x720` and `1440x1080` up to 60 fps): `v4l2-ctl --stream-mmap=4 --stream-count=30` captured 30/30 frames cleanly.
- `/dev/video1` (`Desk View Camera`, NV12 `1920x1440` up to 30 fps): `v4l2-ctl --stream-mmap=4 --stream-count=15` captured 15/15 frames cleanly.

### `center-stage`
- Packages: `aurora-camera-denoise 0.1.0-18`, `aurora-camera-denoise-framing 0.1.0-18` (`aurora-camera-denoise.service` active on `sensor:imx958-uw`).
- PipeWire nodes (both publishing `camera.framing.supported=true`, `camera.zoom` range `1.0`–`3.0`, default `1.5`):
  - `aurora_camera_denoise.v4l2_input.platform-4a0000000.isp` (`MacBook Air Camera`, `/dev/video0`, 10 discrete NV12 formats: `1280x720`, `1440x1080`, `1080x1080`, `1920x1080`, `1080x1920`, `1760x1328`, `1328x1760`, `1552x1552`, `960x1280`, `1280x960`)
  - `aurora_camera_denoise.v4l2_input.platform-4a0000000.isp.2` (`Desk View Camera`, `/dev/video1`, `1920x1440` NV12 at 15–30 fps)
- PipeWire capture via `libpipewire-0.3` (non-zero real frames; ANE H17 low-light backend `h17-640x360` / `h17-960x540` ran on `420000000.ane`):
  - `MacBook Air Camera` with `camera.framing=true`, `camera.zoom=0.0` (readback verified):
    - `1280x720@30`: 30/30 frames (`41472000 B`, last frame `1382400 B`), `Y min=19 max=155 mean=60.6 std=30.5 | UV min=115 max=135 mean=125.0 std=2.7`
    - `1920x1080@30`: 15/15 frames (`46656000 B`, last frame `3110400 B`), `Y min=17 max=115 mean=39.9 std=24.5 | UV min=120 max=136 mean=126.6 std=1.7`
    - Framing restored cleanly to `off`.
  - `Desk View Camera` (`1920x1440@30`, temporal CPU denoise; ANE backend unavailable for `1920x1440`):
    - 30/30 frames (`124416000 B` exact, last frame `4147200 B`), `Y min=16 max=147 mean=51.5 std=26.6 | UV min=119 max=139 mean=127.0 std=2.6`
- 0 new ISP/ANE/kernel faults in `dmesg`.

### `wifi` & `wifi-6ghz`
- Driver: `apple_centauri` (`wlp1s0f0`), firmware `Rev 93.1.7 PrxB1 dF=0`.
- 5 GHz link (`wifi`): `5320 MHz` (channel 64, 160 MHz width), `-41 dBm`, HE-MCS 11 NSS 2 (`rx 2402.0 MBit/s`, `tx 2401.9 MBit/s`).
- 6 GHz link (`wifi-6ghz`): linked at `6295 MHz` (`-62 dBm`, WPA3) with concurrent Bluetooth LE Audio (`48_6_2`, 20 s playback): `ping` 35/35 (0% loss, min 4.81 / avg 6.76 / max 9.14 ms). Cross-reference: https://github.com/aurora-silicon/linux/issues/7827#issuecomment-8057878176

### `speakers`
- `speakerguardd-v2` (`1.0.0alpha.2-48`) active.
- ALSA playback: `AppleJ813` (`Primary`, `Secondary`), `USBC` / `USBC_1`; PipeWire sinks `j813.miraeq` (12ch 48 kHz) and `sgv2.voicing.j813` (8ch 48 kHz).
- ALSA capture present: `AppleJ813Mic` (`hpai`), `AppleJ813` (`Primary`, `Speaker Sense`).

### `smc`, `battery`, `usb-pd`, `power-profiles`
- `smc`: 14 hwmon devices, 66 temperature channels (`22.6`–`60.4 C`), 44 power rails.
- `battery`: `macsmc-battery` `81%`, `Not charging` (`charge_control_end_threshold=80`), `73` cycles, `12.601 V`; `macsmc-ac` `online=1`.
- `usb-pd`: `tps6598x-source-psy-3-08` `online=1` (`20 V`), `tps6598x-source-psy-3-0a` and `tps6598x-source-psy-3-0c` bound; `sn201202x 3-0a` and `3-0c` USB4/TB routers bound.
- `power-profiles`: `apple-clpc` `platform-profile-0` (`low-power balanced performance`), cycled `balanced -> low-power -> performance -> balanced` with exact readback.

### `cpu-info`, `cpufreq`, `cpuidle`, `perf-pmu`, `crypto-aes`
- `cpu-info`: Apple M5, 10/10 CPUs online (`6` E-cores `300-2964 MHz` + `4` P-cores `300-4464 MHz`).
- `cpufreq`: `schedutil` on 10/10 CPUs (`policy0` CPUs `0 7 8 9`: `300-4464 MHz`; `policy1` CPUs `1 2 3 4 5 6`: `300-2964 MHz`).
- `cpuidle`: `WFI` `state0` (usage `809`) and `state1` (usage `297651`) active on `cpu0`.
- `perf-pmu`: `perf stat -e cycles,instructions -- true` recorded `1,210,247` cycles and `957,845` instructions.
- `crypto-aes`: `ctr-aes-apple-sio`, `cbc-aes-apple-sio`, `ecb-aes-apple-sio` (priority `150`) all report `selftest : passed` in `/proc/crypto`.

### `sensors-aop`, `kbd-backlight`, `sep`, `nfc`, `nvme`
- `sensors-aop`: 6 IIO sensors returning live readings:
  - `aop-sensors-als`: `in_colortemp_input=3554.990966`, `in_illuminance_input=0.605699`
  - `aop-sensors-las`: `in_angl_raw=108`
  - `aop-sensors-devmotion6`: quaternion live
  - `aop-sensors-als-temp`: `22640` mC
  - `aop-sensors-accel`: `x=145`, `y=-1365`, `z=-65845`
  - `aop-sensors-gyro`: `x=-8000`, `y=-24000`, `z=-8000`
- `kbd-backlight`: write/readback/restore `127 -> 64 -> 127` (max `255`).
- `sep`: `/dev/sep-attest`, `/dev/sep-bio`, `/dev/sep-bio-rearm`, `/dev/sep-key`, `/dev/sep-pnon` present.
- `nfc`: `apple-stockholm 0-09: NCI 1.0 controller, manufacturer 0x04, firmware 45010160, 0 RF interfaces; parked off`.
- `nvme`: `APPLE SSD AP1024Z` fw `241.60.3`, 3 namespaces (`nvme0n1` `931.8G`, `nvme0n2` `3M`, `nvme0n3` `128M`), temp `30 C` (recorded in `ledger/parts-seen.yml`).
