# j413 Hands-On Validation — Kernel 7.3.0-12-aurora (`1ce5def3908e`) / Aura `1.0.0b23.2`

Date: 2026-12-26

## Environment

- Board: MacBook Air 13" M2 (`apple,j413`, `apple,t8112`, `Mac14,2`), 16 GB Micron LPDDR5 (`memory-micron`), 8 CPU / 10 GPU cores (`m2-8c10g`, G14G B0 rev `0x10`, `core_mask=0x3ff`, 10 active cores @ 1398 MHz max), 2 TB NVMe (`APPLE SSD AP2048Z`, `ssd-ap2048z`, fw `591.40.3`)
- Distro: Debian testing (`forky/sid`, `aarch64`, fresh Aurora Installer 0.2.0 install)
- Kernel: `7.3.0-12-aurora` (`linux-image-7.3.0-12-aurora 7.3.0-43`, pinned to `aurora-silicon/linux` `1ce5def3908e`)
- Boot / Firmware (from device tree & DMI):
  - `aurora,os-fw-version`: `27.2`
  - `aurora,aura-stage1-version`: `1.0.0b23`
  - `aurora,aura-stage2-version`: `1.0.0b23.2`
  - `u-boot,version`: `2026.07-aurora-src.20261223153824-ge42101402032`
- Userspace:
  - `mesa-vulkan-drivers 27.0.0~devel.202612232225.6e98bc6c876-1` (Borealis)
  - `speakerguardd-v2 1.0.0~alpha.2-33`
  - `fprintd 1.94.5-4+b2+aurora1`, `libfprint-2-2 1:1.94.100-1+aurora4`, `aurora-sep 1.34`
  - `libwlroots-0.20 0.20.2-1+aurora2` (Sway Wayland desktop at `2560x1664@60Hz`)
- Health: `0` failed systemd units, `0` kernel oopses/BUGs, `0` GPU faults/errors.

## Variant Start (`m2-8c10g`) & Parts

- `DRM_IOCTL_AURORA_GET_INFO` on `/dev/dri/renderD128`:
  `gen=G14G rev=0x10 chip=0x8112 dies=1 clusters=1 cores_per_cluster=10 max_freq_khz=1398000 core_mask=0x3ff active_cores=10`
- Storage: `APPLE SSD AP2048Z` (`ssd-ap2048z`, fw `591.40.3`)
- Memory vendor (from live ADT `dram-vendor`): `Micron` (`memory-micron`)
- Other observed parts (already recorded): `bcm4387`, `cs42l84` (rev 36), `imx558-1922_02`, `vd6286`.

## Results

### `boot-kbd-internal` — PASS (hands-on)

- With `GRUB_TIMEOUT=10` and `GRUB_TIMEOUT_STYLE=menu` in `/etc/default/grub`, physically navigated the GRUB boot menu using the built-in keyboard arrow keys and booted with Enter into `7.3.0-12-aurora`.
- Kernel handoff log:
  ```text
  rtkit-helper 24e400000.mtp: adopted the running RTKit session (4 retained buffers)
  ```

### `input` — PASS (hands-on)

- Bound devices:
  - `Apple MTP keyboard` (`hidraw2`, `event1`/`input5`)
  - `Apple MTP multi-touch` (`hidraw1`, `mouse0`/`input8`)
  - `Apple MTP multi-touch Force Click` (`input9`)
  - `hid-apple-mtp-haptic` (`hidraw3`, `magicmouse: initialised MTP haptics`)
  - `Apple SMC power/lid events` (`event5`)
- Owner physically verified built-in keyboard typing, trackpad movement/scrolling, and haptic Force Click feedback in Sway Wayland.

### `touchid-internal` — PASS (hands-on)

- `aurora-sep status`: `PASS` (`pass 22 warn 1 fail 0`, 12 endpoints attached, `touchid=ready`, `sensor=online`, `xart=enabled`, `xart-guard-refusals=0`, `log-errors=0`).
- Physical finger enrollment completed cleanly (`fprintd-enroll`: `enroll-completed`).
- First post-boot password authentication via PAM armed Touch ID (`aurora-touchid-rearm: Touch ID armed by the first password since boot`).
- Physical finger verification matched cleanly (`fprintd-verify`: `Verify result: verify-match (done)`), with kernel confirmation:
  ```text
  apple_sep 25e400000.sep: verify: match operation opened (OPERATION_DEVICE_LIST, 1 device(s))
  apple_sep 25e400000.sep: verify: enclave matched identity <redacted> (host index present)
  apple_sep 25e400000.sep: sbio: background result (after a match result): TemplatesUpdated
  apple_sep 25e400000.sep: sbio: template update persisted (user, then master)
  ```

### `speakers` — PASS (5/5 cold silent starts + audible hands-on)

- `speakerguardd-v2 1.0.0~alpha.2-33` supervising `card 0 (AppleJ413)` PCM 1 `"Secondary"`, V/I sense initialized (8 switches enabled and read back), crossover declared to kernel (`true`).
- **Audible test:** Played a 2.5 s stereo test tone (440 Hz left → 660 Hz right, `-18 dBFS`, volume `0.60`) to `sgv2.voicing.j413`:
  ```text
  speakerguardd: protection granted
  speakerguardd: wake: the first 3455 frames (72.0 ms) held until the amps played; 0 frames over capacity since start
  ```
  Owner confirmed clean audible playback from the built-in speakers.
- **5× separate cold silent starts** (1 s 48 kHz stereo silence to `sgv2.voicing.j413` with 7 s idle pause between runs so `speakerguardd` released and re-granted protection on every start):
  - **5/5 PASS**, **0 xruns**, **0 warnings**, **0 errors** (every cycle logged `protection granted` → `nothing plays: protection released` → `protection ready`).

### `gpu` — PASS

- `aurora-silicon/linux#7187` (Vulkan `synchronization2` failures on J413 `drm/aurora`) was verified fixed and closed in `e5559ffbc415` (`0` fails across 18,000 cases); `1ce5def3908e` includes that fix.
- On `1ce5def3908e` + Mesa `27.0.0~devel.202612232225.6e98bc6c876-1`:
  - OpenGL 4.6 Core / ES 3.2: `Apple M2 (G14G B0)`
  - Vulkan 1.4.370: `Borealis` (`Apple M2 (G14G B0)`, 10 active cores `0x3ff` @ 1398 MHz)
  - `vkcube --c 60` on Wayland (`Apple M2 (G14G B0)`): PASS, `0` GPU faults/errors.

### `cam-privacy-led` — PASS (eyes-on)

- Owner visually verified the built-in camera and physical green privacy indicator LED during live capture on `7.3.0-12-aurora` (`1ce5def3908e`).
