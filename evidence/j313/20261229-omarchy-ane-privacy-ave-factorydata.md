# J313 (MacBook Air M1, T8103) ANE, Capture Privacy Overlay, AVE Video Encode, and FactoryData Validation

- **Date:** 2026-12-29
- **Machine:** Apple MacBook Air M1 (`apple,j313`, SoC `T8103`, G13G B1 7 GPU cores, 16 GiB RAM)
- **Firmware:** System firmware `27.2` / OS firmware `13.5` (`22G74`) stub
- **Bootloader:** Aura `1.0.0b21-gb31fa7f6` / U-Boot `2026.07.aurora12-1` / Limine `12.12.0` (`boot.bin` untouched)
- **Kernels tested:**
  - Stock Omarchy `linux-aurora 7.3.0.aurora22-1` (`7.3.0-22-1-ARCH`, base `06e433eff824`, default cmdline) for `ane`, `capture-privacy-overlay`, and ESP `FactoryData`
  - Unmodified `aurora-silicon/linux` `main` `cd8b238473c1` (Linux 7.4, one-shot boot, default cmdline) for `video-enc` (`apple-ave` `22G74`) and `ane`

## 1. Neural Engine (`ane`, working)

Verified `/dev/accel/accel0` (`ane 26bc04000.ane`, H13, `DART containment armed: 3`) with `omarchy-ane-smoke` (`add-fixture`, 20 calls, golden SHA-256 `5ad7eccd2977a88a375f123fe42c6780855953a1e9df4ac442cae383bc240dd6`):

- **Stock `06e433eff824` (`7.3.0-22-1-ARCH`):** `20/20` calls bit-exact, min `0.046 ms`, median `0.062 ms`, `0` errors, `0` DART faults.
- **Unmodified `main` `cd8b238473c1` (Linux 7.4):** `20/20` calls bit-exact, min `0.046 ms`, median `0.049 ms`, `0` errors, `0` DART faults.

## 2. Capture Privacy Overlay (`capture-privacy-overlay`, working)

Verified full kernel `capture_privacy` matrix on stock `06e433eff824` (`7.3.0-22-1-ARCH`, `eDP-1` `2560x1600`, Omarchy Hyprland `0.57.2`):

- **Pre-raise defaults:** `mode=0`, `camera=auto`, `style=auto`, `panel_off=revoke`, `position=0,0`, `uncovered=0`, `capture_indicator=off 0 0 0 0 none`; `capture_privacy_indicator=none` on `card1-eDP-1`, `video0`, `pcmC0D0c`, and `pcmC0D1c`.
- **Raised `mode=1`, `camera=on`:**
  - `card1-eDP-1/capture_privacy_indicator=kernel`
  - `video0/capture_privacy_indicator=kernel`
  - `pcmC0D0c/capture_privacy_indicator=kernel`
  - `pcmC0D1c/capture_privacy_indicator=kernel`
- **Live indicator transitions (`eDP-1` DPMS On):**
  - Mic only (`arecord -D hw:0,0 -f FLOAT_LE -c 3 -r 48000`): `mic 1120 0 320 32 bar`, `uncovered=0` -> post-mic `off 0 0 0 0 none`.
  - Camera only (`v4l2-ctl -d /dev/video0 --stream-mmap`): `camera 1120 0 320 32 bar`, `uncovered=0` -> post-cam `off 0 0 0 0 none`.
  - Camera + Mic simultaneous: `both 1120 0 320 32 bar`, `uncovered=0` -> idle `off 0 0 0 0 none`, `uncovered=0`.
- **Security ratchets (as root):** lowering `mode` to `0` refused (`EPERM`); lowering `camera` to `auto` refused (`EPERM`).
- **DPMS-off revocation (`eDP-1` `dpms=Off`, `panel_off=revoke`):**
  - Mic capture refused (`arecord: pcm_read:2285: read error: Operation not permitted`, kernel `snd_soc_apple_aop audio.3.auto: capture refused: privacy indicator has no display (-19)`).
  - Camera stream refused (`VIDIOC_STREAMON returned -1 (No such device)`, kernel `apple-isp 22a000000.isp: camera capture refused: indicator unavailable (-19)`).
- **Cleanup and regression check:** `0` UBSAN/FORTIFY/DART/kernel faults; clean reboot restored default `mode=0`, `camera=auto`, `0` failed units.

## 3. Video Encode (`video-enc`, working)

Verified `apple-ave` (`267100000.video-codec`, `/dev/video13`) on unmodified `aurora-silicon/linux` `main` `cd8b238473c1` (Linux 7.4, one-shot boot, default cmdline, `boot.bin` untouched):

- **Probe and runtime PM:** `firmware build 22G74 (TEXT 0xcc000 CRC a82dae1d, DATA 0x128000)`, `runtime_status=suspended`, all 6 `venc_*` power domains (`venc_sys`, `venc_dma`, `venc_pipe4`, `venc_pipe5`, `venc_me0`, `venc_me1`) `off-0`, `0` `venc` `sync_state` pending. (Stock `06e433eff824` predates T8103 `22G74` segment support and fails probe with `-EINVAL`.)
- **H.264 (`h264_v4l2m2m`):**
  - `640x480` 30 fps 30 frames (`2 Mbps`): `27003 B`, `30/30` decoded, PSNR `y:47.70 / u:42.91 / v:42.81 / avg:45.44 dB`.
  - `1600x1200` 60 fps 300 frames (`8 Mbps`) x2 cold-restart runs: `6084786 B`, byte-identical across cold restarts (`sha256 6237161ad8f00f89`), `300/300` decoded, PSNR `avg:41.64 dB`.
  - `2560x1600` 30 fps 60 frames (`12 Mbps`): `2382795 B`, `60/60` decoded, PSNR `avg:42.33 dB`.
- **HEVC (`hevc_v4l2m2m`):**
  - `640x480` 30 fps 30 frames (`2 Mbps`): `21636 B`, `30/30` decoded, PSNR `y:46.83 / u:44.78 / v:44.21 / avg:45.90 dB`.
  - `1920x1080` 30 fps 150 frames (`6 Mbps`) x2 cold-restart runs: `3244194 B`, byte-identical across cold restarts (`sha256 6732d876303bc338`), `150/150` decoded, PSNR `avg:41.17 dB`.
  - `1280x720` 30 fps `-bf 3` 90 frames (`4 Mbps`): `910012 B`, `90/90` decoded.
- **Suspend/resume (`s2idle`):** `rtcwake -d rtc1 -m freeze -s 8` (`suspend_stats/success 0 -> 1`); post-wake `H.264 1920x1080` (`150/150` decoded) and `HEVC 1920x1080` (`150/150` decoded) both pass and return `apple-ave` cleanly to `runtime_status=suspended`.
- **MCTF scope:** `MCTF` pre-filter is not exposed on `22G74` (`6070.11.1`) firmware (`MCTF_NODES=none`).
- **Health:** `0` Oops/BUG/WARN/DART faults/AVE errors; one-shot kernel removed and rolled back cleanly to stock `7.3.0-22-1-ARCH` (`0` failed units).

## 4. Boot ESP Hardware FactoryData Cache (`Installation-Checks.md`)

Read-only comparison on stock `06e433eff824` (`7.3.0-22-1-ARCH`, saved boot unchanged, `0` failed units):

- Walked `iBootSystemContainer` (`nvme0n1p1`) APFS `Hardware` volume (slot `2`, `/FactoryData/System/Library/Caches/com.apple.factorydata`) read-only without mounting (`apfs_ro`).
- Checked active ESP fallback archive (`/boot/efi/asahi/all_firmware.tar.gz`) using `aurora-installer/tools/check-firmware-inventory.py --complete-factory-isp`:
  - **Local FactoryData:** `25` expected, `25` matched SHA-256, `0` missing, `0` extra, `0` differing, `0` invalid, `0` `iCCl`.
- Separate restore-image ISP setfile comparison was not run (`6` `apple/isp_*.dat` files present in active `vendorfw/firmware.tar`).
