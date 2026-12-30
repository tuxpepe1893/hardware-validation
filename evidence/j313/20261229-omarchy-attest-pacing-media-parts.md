# J313 (MacBook Air 13" M1, T8103): SEP Attestation, Frame Pacing, JPEG/Scaler & Hardware Parts

Sanitized live bare-metal sweep on Omarchy `linux-aurora 7.3.0.aurora22-1` (no usernames, hostnames, ECIDs, serial numbers, MAC addresses, UUIDs, local paths, or per-unit voltage tables).

## Environment

| Item | Value |
| --- | --- |
| Date (UTC) | 2026-12-29 |
| Board | MacBook Air 13" M1 (2020), `apple,j313` / `apple,t8103`, 16 GiB LPDDR4 (`m1-8c7g`, `Apple M1 (G13G B1)`) |
| Firmware | System fw `27.2` (`mBoot-20457.41.3`), OS fw `13.5` stub (`iBoot-8422.141.2`) |
| Bootloader | Aura Stage 1 `v1.6.1-dirty`, Stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`), U-Boot `2026.07-g84382f65f672-dirty` |
| Kernel | `7.3.0-22-1-ARCH` (`linux-aurora 7.3.0.aurora22-1`, base `06e433eff824`), default installed boot & DTBs |
| Compositor | Hyprland `0.57.2-33` / Aquamarine `0.16.0-2.4` on `eDP-1` (`2560x1600 at 60.00 Hz`, scale `2`) |

## SEP Boot Attestation (`boot-attestation` -> `partial`)

Read-only live `/dev/sep-attest` (`ABI 1`) and `PNON` queries on the default Omarchy boot (`apple_sep 242400000.sep` ready, 12 endpoints, key store open, `failed_units=0`):

- **`ATTEST_INFO_CMD`:** `version=1`, `sks_ready=1`, `pnon_avail=1`, `refkey=1`, `handoff=0`, `csr_locked=0`, `mbl_len=0` (Aura `1.0.0b21` does not seal `AURMBL01` yet; advisory boot without `/dev/tpm0` or Apple `dcrt` chain).
- **`ATTEST_PNON_RO_CMD` (`hrPB` frames):**
  - `op=0x26`: `4132 B` (`hrPB`)
  - `op=0x36`: `16420 B` (`hrPB`)
  - `op=0x3e`: `36 B` (`hrPB`)
- **Fresh live `ATTEST_OSKA_DAK_CMD` challenges (verified offline with `openssl dgst -sha384 -verify` against the embedded `secp384r1` DAK SPKI):**

| Challenge | Elapsed | Blob size | Chip / Board / `AONSecurity` | Outer + Inner Nonce | `illb` / `tbpm` / `sepi` | Outer P-384 ECDSA |
| --- | ---: | ---: | --- | --- | --- | --- |
| Fresh 32 B | `0.555 s` | `1121 B` | `0x8103` / `0x26` / `0x2f` | Match | Match / Match / Present | `Verified OK` |
| Fresh 16 B | `0.550 s` | `1106 B` | `0x8103` / `0x26` / `0x2f` | Match | Match / Match / Present | `Verified OK` |

Status is `partial`: live `/dev/sep-attest` DAK quoting, P-384 ECDSA signature verification, and read-only `PNON` frames pass, while sealed Stage 2 `AURMBL01` handoff (`handoff=0` on Aura `1.0.0b21`), `/dev/tpm0`, and enforcing remote verification remain open.

## Desktop Frame Pacing & Cursor Planes (`desktop-smooth` -> `partial`)

Live DRM plane enumeration (`modetest -M apple -p`) and kernel `dcp:iomfb_swap_complete` frame pacing on `eDP-1` (`2560x1600 at 60.00 Hz`) under Hyprland `0.57.2-33` / Aquamarine `0.16.0-2.4` (`0` DCP/GPU kernel warnings, `failed_units=0`):

- **DRM planes (`apple-drm`):** `CRTC 47` (`eDP-1`) exposes `Plane 35` (`Primary`) and `Plane 41` (`Overlay`), and **`0` DRM cursor planes** (software cursor composited on the primary plane on `7.3.0-22-1-ARCH`).
- **Successive `dcp:iomfb_swap_complete` intervals (`>1.5` refresh periods = `>25.0 ms` at `60.00 Hz`) during fullscreen 60 fps Wayland animation (`mpv --vo=gpu`):**

| Phase | Intervals | Measured Hz | p50 (ms) | p90 (ms) | p99 (ms) | max (ms) | Gaps `>25 ms` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Control 60 Hz animation | 359 | `60.00 Hz` | `16.668` | `16.700` | `17.949` | `19.332` | `0` |
| Pointer motion (`233` live cursor moves via Hyprland socket) | 360 | `60.00 Hz` | `16.667` | `16.689` | `16.765` | `17.224` | `0` |

Status is `partial`: steady `60.00 Hz` frame pacing (`0` missed refreshes) is verified under Hyprland Wayland with and without continuous cursor motion, while `0` hardware DRM cursor planes are exposed on `7.3.0-22-1-ARCH` and native GNOME / KDE Wayland sessions were not tested on Omarchy.

## Hardware JPEG & Scaler V4L2 M2M Refresh (`jpeg`, `scaler`)

Direct V4L2 multiplanar M2M tests on `06e433eff824` (`0` JPEG/scaler/DART faults in `dmesg`):

- **Hardware JPEG (`jpeg`, `apple-jpeg` `HWREV 0xd2013`):**
  - Engine 0 (`/dev/video10` encode -> `/dev/video11` decode): `1920x1080 NV12 -> 52793 B` baseline JPEG (valid `SOI`/`EOI`) -> `1920x1088 NV12`, `Y-PSNR = 51.61 dB` (`PASS`).
  - Engine 1 (`/dev/video14` encode -> `/dev/video15` decode): `1920x1080 NV12 -> 52793 B` baseline JPEG (valid `SOI`/`EOI`) -> `1920x1088 NV12`, `Y-PSNR = 51.61 dB` (`PASS`).
- **Hardware Scaler (`scaler`, `apple-scaler` `/dev/video13`):**
  - `1:1` (`640x480 NV12 -> 640x480 BA24`, `1,228,800 B`, stride `2560`): exact center and corner pixel `[197, 139, 80, 255]` (`PASS`).
  - `2x downscale` (`640x480 NV12 -> 320x240 BA24`, `307,200 B`, stride `1280`): exact center and corner pixel `[197, 139, 80, 255]` (`PASS`).
  - `upscale` (`640x480 NV12 -> 1280x720 BA24`, `3,686,400 B`, stride `5120`): exact center and corner pixel `[197, 139, 80, 255]` (`PASS`).

## Hardware Parts Read Live from J313 ADT & Device Tree (`m1-8c7g`)

Read directly from this J313's live `adt` MTD partition (`/dev/mtd2`, `376,832 B`) and Linux device tree:

- **Memory (`memory-hynix`):** `device-tree/chosen/dram-vendor = "Hynix"`, `dram-vendor-id = 0x06`, `dram-type = "LPDDR4"`, `dram-size = 0x400000000` (16 GiB).
- **Panel controller (`dp855`):** `device-tree/arm-io/spi4/dp855` `compatible = "parade,DP855"`, `firmware-ver = 0x1201` (with `lcd-pmic`, `lcd-eeprom`, `tcon-registers`).
- **Touch ID sensor (`touch-id-13138`):** `device-tree/arm-io/spi2/mesa` `compatible = "biosensor,mesa"`, `mesaType = 1`, and Linux DT `spi1.0` `compatible = "apple,mesa-fingerprint"`, `firmware-name = "apple/mesacal-j313.bin"`.

## Note on `wake-on-lan` (Left `untested`)

Controlled `s2idle` testing on stock `7.3.0-22-1-ARCH` (`iw phy9 wowlan enable magic-packet` with both `0000:00:00.0` and `0000:01:00.0` `power/wakeup=enabled`) slept the full 60 s to the RTC fallback (`pm_wakeup_irq=68`) without waking on LAN magic packets, consistent with `t8103-j313.dtb` awaiting `aurora-silicon/linux#6641`. Row `wake-on-lan` therefore remains `untested`.
