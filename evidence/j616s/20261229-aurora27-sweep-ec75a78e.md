# J616s (MacBook Pro 16" M4 Pro, T6040) — Update 1 `7.4.0-aurora27` (`ec75a78e4884`) Board Refresh

- **Date:** 2026-12-29
- **System Firmware:** `27.2` (`asahi,system-fw-version=27.2`, `asahi,os-fw-version=27.2`)
- **Machine:** Apple MacBook Pro (16-inch, M4 Pro, `apple,j616s`, `T6040`, `Apple M4 Pro (G16S B1)` / `AGX3B`, 24 GiB RAM)
- **Kernel:** `7.4.0-aurora27` (`ec75a78e48849ad98960676830301ac0a168686d`) from signed public Fedora 45 RPMs (`kernel-aurora`, `kernel-aurora-core`, `kernel-aurora-modules-extra` `7.4.0-aurora27.1.fc45.aarch64`, OpenPGP V4 EdDSA/SHA512 fingerprint `d6c974933c41aace00ae3c4591b639b8c6a77ac1: OK`)
- **Loader:** Aura Stage 2 `1.0.0b23.1-1-g839d6986` / U-Boot `2026.07-aurora-src.2026122`
- **OS / Boot:** Aurora Fedora Remix 45 `aarch64`, real Fedora `kernel-install` BLS entry (`d00050d0adac442e80636d5a96d20cd4-7.4.0-aurora27.conf`, default kernel command line, `prestart-check.sh=GO` including `gate5_devicetree`), SELinux Enforcing, `boot c175b2a0-5f83-48fd-bf04-e112513308aa`, dark/silent run (`0` failed systemd units, `0` `dmesg` error-level lines; cleanly restored to saved `7.3.0-89.fc45.aurora.aarch64`, `boot 99acd1db-c985-4fa2-bed7-18995f298e5a`).

## Summary (41 Working Cells Verified PASS)

- **Boot / Stub / Reboot (`boot`, `stub-272`, `reboot`):** Booted cleanly via real Fedora package BLS entry (`SYS_FW=27.2`, `OS_FW=27.2`, `FAILED=0`, `DMESG_ERR=0`, `SELinux=Enforcing`) and rebooted cleanly back to saved `7.3.0-89.fc45.aurora.aarch64` (`POST_FAILED=0`, `SELinux=Enforcing`).
- **CPU / Power (`cpu-info`, `cpufreq`, `cpuidle`, `perf-pmu`, `smc`, `battery`, `magsafe`, `usb-pd`, `power-profiles`):**
  - 14 cores online (`0-13`), SME forced to `0` (`SYS_ID_AA64PFR1_EL1[27:24]`).
  - `cpufreq` `schedutil` on `policy0`/`policy9` (`1.26–4.512 GHz`) and `policy1` (`1.02–2.592 GHz`); `cpuidle` `state0`/`state1`; PMU `apple_t6040_pmu`.
  - 15 SMC hwmon devices, `rtc0=macsmc-rtc`, `rtc1=apple-pmu-rtc`; `macsmc-battery` 96%; `macsmc-ac` `online=1`; 8 Type-C ports + 4 `tps6598x-source-psy` `online=1`; `tuned` round-trip (`aurora-performance` -> `powersave` -> `aurora-performance`).
- **Display (`display`, `refresh`, `vrr`, `notch`, `capture-privacy-overlay`):**
  - `card1-eDP-1` connected, 18 modes (`3456x2234` at `120/60/59.94/50/48/47.95 Hz`), `vrr_capable` and `notch` properties active, `capture_privacy` active across `card1-eDP-1`, `video0`, `pcmC0D0c`/`pcmC0D1c`, and `aop_voicetrigger`.
- **GPU (`gpu`, `gpu-rt-mesh`):**
  - `Apple M4 Pro (G16S B1)`, Borealis Vulkan API `1.4.370`, `VK_KHR_ray_tracing_pipeline`, `VK_KHR_acceleration_structure`, `VK_KHR_ray_query`, `VK_EXT_mesh_shader`.
  - `gpubench-rt-vk --test rt.scene`: **`316.6 fps`** (`1% low 307.2`, `1,598.6 Mray/s`, `crc=7242d0b0`, `valid=true`, `compared=2303`, `mismatched=0`).
- **ANE / Camera / Media (`ane`, `camera`, `video`, `av1`, `video-enc`, `scaler`, `jpeg`, `prores`):**
  - ANE `/sys/devices/platform/484000000.ane` (`/dev/accel/accel0` open PASS).
  - Camera `/dev/video0` (`apple-isp`, `MacBook Pro Camera`): 5-frame mmap stream capture PASS.
  - **Follow-up media + NVRAM sweep on `7.4.0-aurora27` (`boot 1060fc4f-7a99-4309-b48c-8754640406f3`, `SYS_FW=27.2`, `SELINUX=Enforcing`, `FAILED=0`, `DMESG_ERR=0`, `DMESG_MEDIA_FAULT=0`, cleanly restored to `7.3.0-89` `boot e91560d4-4771-4536-ad79-ec4737949a71`):**
    - **AVD hardware decode (`video`, `av1`, `/dev/video19`):** GStreamer `v4l2slh264dec` (`60` frames, `md5=afe1f8b90959` **BIT-EXACT**), `v4l2slh265dec` (`60` frames, `md5=c8edf2aa3279` **BIT-EXACT**), `v4l2slvp9dec` (`60` frames, `md5=fca3b51896a9` **BIT-EXACT**), `v4l2slav1dec` (`60` frames, `md5=d018837932c7` **BIT-EXACT**).
    - **AVE hardware encode (`video-enc`, `/dev/video17`):** GStreamer `v4l2h264enc` (`667,340 B`, `640x360` 60 frames) & `v4l2h265enc` (`790,458 B`, `640x360` 60 frames); `ffmpeg` `1920x1080` `8M` `h264_v4l2m2m` (`1,007,355 B`, PSNR `45.44 dB`) & `hevc_v4l2m2m` (`979,004 B`).
    - **Apple scaler/CSC (`scaler`, `/dev/video12`):** `v4l2convert` `640x360 -> 320x180 NV12` (`5,184,000 / 5,184,000 B`, PSNR `35.77 dB` vs ffmpeg bilinear).
    - **Apple JPEG (`jpeg`, `/dev/video13..16`):** `v4l2jpegenc` (`15,734 B`, `mjpeg 640x360`) + `/dev/video14` HW decode (`460,800 B`, `640x480 NV12`, PSNR `27.96 dB` vs sw).
    - **Apple ProRes (`prores`, `/dev/video10..11`):** `/dev/video11` HW decode (`471,040 B`, PSNR `64.02 dB` vs `ref-prores.nv16`; `/dev/video10` encoder enumerated).
- **Storage / NVRAM / Crypto / Connectivity / Sensors (`nvme`, `nvram`, `crypto-aes`, `usb`, `tb-p2p`, `sensors-aop`, `wifi`, `wifi-6ghz`, `bluetooth`, `nfc`):**
  - NVMe 64 MiB read PASS; `aurora-nvram` (`/dev/mtd0`) read `47` variables + write/readback/delete round-trip (`common:aurora-hv-rt-test=a27-20261229` -> readback exact -> deleted -> `GONE`); `apple_aes` (`ctr/cbc/ecb-aes-apple-sio`) registered.
  - USB & 3 Thunderbolt domains enumerated; `thunderbolt0` P2P IPv6 ping **3/3 `0%` loss (`0.063 ms` avg)**.
  - AOP IIO sensors: 6 channels (`las`, `als-temp`, `als`, `accel`, `devmotion6`, `gyro`).
  - Wi-Fi (`wld0` up, 5745 MHz `400 MBit/s` VHT-MCS 9, `-55 dBm`; `50` 6 GHz channels on `phy0`), Bluetooth (`hci0` powered, BR/EDR + LE + ISO), NFC (`apple-stockholm 7-09`, NCI 1.0, fw `41010160`).
- **Input / Security (`input`, `sep`, `device-security`, `touchid-internal`):**
  - `Apple MTP keyboard`, `Apple MTP multi-touch Force Click`, `Apple SMC power/lid events` enumerated.
  - `aurora-sep-ready` active, `/dev/hwrng` 64 B PASS; `fwupdmgr security` `IOMMU: Enabled`; `fprintd-list` enumerated `Apple secure enclave fingerprint sensor` (`/net/reactivated/Fprint/Device/0`).
- *(Note: `s2idle`/`deep-sleep` were intentionally skipped in this run while Thunderbolt cable partner `J473` was busy with another lane; `s2idle` was separately verified on `7.4.0-aurora27` on `J616s` by `MERGETRAIN6`.)*
