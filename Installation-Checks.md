# Installation integrity checks

[Back to the board](README.md) · [How to update](CONTRIBUTING.md)

This page tracks checks that verify how Aurora was installed, staged, or provisioned on a Mac rather than hardware bring-up features. Keeping them here instead of `features.yml` keeps the per-board hardware tables focused on hardware support.

## Boot ESP Hardware FactoryData cache

Moved off the per-board hardware feature tables on 2026-12-14 (previously tracked as `factory-data`).

- **What it checks:** the active boot ESP fallback archive (`all_firmware.tar.gz`) contains an exact SHA-256 copy of the Mac's internal `iBootSystemContainer` Hardware APFS `FactoryData` cache, separate from extracted ISP setfiles and camera streaming.
- **Tooling / tests:** [`tools/check-firmware-inventory.py`](https://github.com/aurora-silicon/aurora-installer/blob/main/tools/check-firmware-inventory.py) in `aurora-silicon/aurora-installer` (complete `FactoryData` and ISP comparison added in [aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399)).

### Recorded lab checks

| Board | State | Date | Kernel | Aura | Receipt | Notes |
|---|---|---|---|---|---|---|
| `j313` | ✅ | 2026-12-29 | `06e433eff824` | `1.0.0b21-gb31fa7f6` | [evidence/j313/20261229-omarchy-ane-privacy-ave-factorydata.md](evidence/j313/20261229-omarchy-ane-privacy-ave-factorydata.md) | Sys fw 27.2 / OS fw 13.5 (`22G74`) stub, saved Omarchy boot. Read-only comparison of active ESP `all_firmware.tar.gz` against internal `iBootSystemContainer` Hardware APFS volume (slot 2): 25/25 raw FactoryData files matched SHA-256 (`0` missing, `0` extra, `0` differing, `0` invalid, `0` `iCCl`). |
| `j413` | ✅ | 2026-12-12 | `38bfb6b2bd37` | `dev-b93a92cf49ae` | [aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399#issuecomment-7644502401) | 27.2 stub, saved boot. All 25 raw records matched this Mac's Hardware cache, including 0 iCCl. Separate ISP check against 26B123 matched 10/10. |
| `j473` | ✅ | 2026-12-14 | `735485e60c8c` | `dev-048369eb64c8` | [evidence/j473/20261214-edge-735485e6-sweep.md](evidence/j473/20261214-edge-735485e6-sweep.md) | 27.2 stub, saved boot. Read-only comparison of active ESP `all_firmware.tar.gz` against internal `iBootSystemContainer` Hardware APFS volume (slot 2): 12/12 raw FactoryData files matched SHA-256 (0 missing, 0 extra, 0 differing, 0 invalid, 0 iCCl). |
| `j615` | ✅ | 2026-12-12 | `923daa93ee74` | `dev-b93a92cf49ae` | [aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399#issuecomment-7644502401) | 27.2 stub, saved boot. All 27 raw records matched this Mac's Hardware cache, including 0 iCCl. Separate ISP check against 26B123 matched 6/10 (4 ISP files missing from that existing installation). |
| `j616s` | ✅ | 2026-12-12 | `876e1144deec` | `dev-b93a92cf49ae` | [aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399#issuecomment-7644502401) | 27.2 stub, saved boot. All 25 raw records matched this Mac's Hardware cache, including 1 iCCl. Separate ISP check against 26B123 matched 8/10 (2 ISP files missing from that existing installation). |
| `j713` | ✅ | 2026-12-14 | `7.3.0-735485e60c8c-49092825627.1-aurora-edge` | `dev-048369eb64c8` | [evidence/j713/20261214-edge-735485e6-full.md](evidence/j713/20261214-edge-735485e6-full.md) | Promoted EDGE `735485e60c8c`: 27.2 stub, 661-entry vendorfw manifest (10 ISP cal, `aop-als-cal`, `prores-t8132-init`), `mesacal`/`msrk-j713` and ESP archives intact. |
| `k114s` | ✅ | 2026-12-12 | `3d1b89eef820` | `dev-b93a92cf49ae` | [aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399#issuecomment-7644502401) | 27.2 stub, saved boot. All 37 raw records matched this Mac's Hardware cache, including 0 iCCl. Separate ISP check against 26B8125 matched 10/10. |
| `j316s` | ⬜ | 2026-12-13 | — | — | — | Pending saved-ESP FactoryData comparison ([aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399)). |
| `j700` | ⬜ | 2026-12-13 | — | — | — | Existing pre-#399 ESP lacked fallback archive on 2026-12-13 read-only check (`raw_archive=absent`, 0/28 local, 0/10 vendor vs 26B123); pending fresh [aurora-installer#399](https://github.com/aurora-silicon/aurora-installer/pull/399) ESP check. |

## Automated First-Boot QA Matrix

- **What it checks:** real distro payload kernel + initrd first-boot path (per-install root/boot/ESP ID changes via `aurora-initrd-root`, root grow, `aurora-firstboot`, Plymouth animation/messages, graphical DM or text OOBE readiness, Boot 2 idempotency, zero failed systemd units, read-only `speakerguardd` status, and VM power-cut recovery for `CHANGING_FSID_V2` and mid-firstboot).
- **Tooling / CI:** [`tools/aurora-firstboot-qa`](https://github.com/aurora-silicon/aurora-platform/pull/131) (`aurora-platform#131`), payload CI hook ([`aurora-distributions#122`](https://github.com/aurora-silicon/aurora-distributions/pull/122)), and full sweep receipt [evidence/firstboot-qa/20261220-firstboot-qa-matrix.md](evidence/firstboot-qa/20261220-firstboot-qa-matrix.md).

### Beta 3 images, 23 December 2026

**92 rows passed, 3 failed.** First and second boot time per Mac; a dash means not tested. J316s and J473 had no screen, so their passes do not cover the picture. [Notes and limits](evidence/firstboot-qa/20261223-firstboot-qa-matrix.md) · [Earlier images, 22 December](evidence/firstboot-qa/20261222-firstboot-qa-matrix.md)

| Image | J316s (M1 Pro) | J413 (M2) | J473 (M2) | J615 (M3) | J713 (M4) | J616s (M4 Pro) | K114s (M5 Pro) | J700 (A18 Pro) |
|---|---|---|---|---|---|---|---|---|
| `arch-gnome-50980736634` | 24 / 22 s | 15 / 12 s | 14 / 12 s | 14 / 12 s | 19 / 14 s | 14 / 12 s | **failed** (16 / 14 s) | 14 / 13 s |
| `arch-kde-50984137358` | 13 / 10 s | 11 / 10 s | 12 / 10 s | 12 / 10 s | 14 / 10 s | 13 / 10 s | 13 / 12 s | 12 / 10 s |
| `arch-minimal-50980752585` | 11 / 10 s | 10 / 10 s | 11 / 10 s | – | – | – | – | – |
| `debian-gnome-50980415626` | 24 / 22 s | 14 / 13 s | 16 / 12 s | 14 / 12 s | 17 / 17 s | 14 / 12 s | 15 / 14 s | 14 / 12 s |
| `debian-kde-50980430195` | 13 / 11 s | 12 / 10 s | 12 / 10 s | 12 / 10 s | 13 / 10 s | 12 / 10 s | 13 / 14 s | 12 / 10 s |
| `debian-minimal-50980516538` | – | 10 / 10 s | – | – | 11 / 10 s | – | – | – |
| `fedora-gnome-50980384784` | 20 / 23 s | 15 / 13 s | 19 / 18 s | 17 / 15 s | 19 / 17 s | 19 / 14 s | 20 / 19 s | 15 / 17 s |
| `fedora-kde-50987772586` | 20 / 15 s | 15 / 10 s | 24 / 22 s | 17 / 15 s | 21 / 15 s | 18 / 14 s | 20 / 18 s | 15 / 12 s |
| `fedora-minimal-50980500498` | – | 12 / 10 s | 12 / 11 s | – | – | – | – | – |
| `nixos-gnome-50980472252` | 25 / 23 s | 14 / 14 s | 14 / 14 s | 15 / 13 s | 21 / 17 s | 14 / 12 s | 14 / 14 s | 14 / 12 s |
| `nixos-kde-50980486401` | 13 / 11 s | 12 / 12 s | 12 / 10 s | 13 / 11 s | 17 / 13 s | 13 / 10 s | 12 / 12 s | 12 / 10 s |
| `nixos-minimal-50980545701` | 10 / 10 s | 10 / 10 s | 10 / 10 s | – | – | – | – | – |
| `omarchy-hyprland-50982352229` | – | 27 / 102 s | 27 / 104 s | 26 / 100 s | 30 / 100 s | 28 / 98 s | 28 / 92 s | **failed** (29 / 108 s) |
| `omarchy-hyprland-51124157815` | 30 / 104 s | – | 152 / 202 s | – | – | – | – | 81 / 117 s |
| `ubuntu-gnome-50980446638` | **failed** (25 / 23 s) | 16 / 15 s | 18 / 23 s | 14 / 13 s | 19 / 18 s | 16 / 13 s | 20 / 19 s | 18 / 17 s |
| `ubuntu-minimal-50980530833` | – | – | 11 / 10 s | – | 12 / 11 s | – | 13 / 12 s | – |

### Summary (2026-12-20 sweep)

| Target | Profiles Passed | Profiles Flagging Real Bugs / Pending | Receipt |
|---|---|---|---|
| `qemu-aarch64` (16K VM) | `debian-kde` (2/2 power-cuts), `arch-kde` post-#128 (2/2 power-cuts), `omarchy-hyprland` post-#128 (Boot 1/2 + `CHANGING_FSID_V2`) | `fedora-kde` (TCG `dracut` >360s budget; 0 failed units), `nixos-kde` (pre-#128 `0.1.13` initrd emergency) | [20261220-firstboot-qa-matrix.md](evidence/firstboot-qa/20261220-firstboot-qa-matrix.md) |
| `j316s` (M1 Pro) | `debian-minimal` post-#128 (17.3s / 10.0s) | — | [20261220-firstboot-qa-matrix.md](evidence/firstboot-qa/20261220-firstboot-qa-matrix.md) |
| `j413` (M2 Air) | `debian-kde` post-#128 (19.8s / 9.6s) | `arch-kde` post-#128 (`aurora-lib-guard.service` SIGTERM at `switch_root`) | [20261220-firstboot-qa-matrix.md](evidence/firstboot-qa/20261220-firstboot-qa-matrix.md) |
| `j473` (M2 mini) | `debian-kde` post-#128 (24.0s / 11.4s), `fedora-kde` (31.5s / 15.1s), `omarchy-hyprland` post-#128 Boot 1 (16.1s) | `arch-kde` & `omarchy-hyprland` Boot 2 (`aurora-lib-guard.service` SIGTERM at `switch_root`) | [20261220-firstboot-qa-matrix.md](evidence/firstboot-qa/20261220-firstboot-qa-matrix.md) |
| `j615` (M3 Air 15) | `debian-kde` post-#128 Boot 2 (10.5s) | `debian-kde` post-#128 Boot 1 (`aurora-stage2-commit.service` busy umount `/run/.system-efi`) | [20261220-firstboot-qa-matrix.md](evidence/firstboot-qa/20261220-firstboot-qa-matrix.md) |
| `j616s` (M4 Pro 16) | `fedora-kde` (30.0s / 15.8s) | `debian-kde` post-#128 & `arch-kde` post-#128 (early reboot before initrd attach; `arch-kde` boots into initrd with stripped `rhgb` cmdline) | [20261220-firstboot-qa-matrix.md](evidence/firstboot-qa/20261220-firstboot-qa-matrix.md) |
| `j713` (M4 Air) | `debian-kde` post-#128 (24.7s / 10.2s) | `nixos-kde` pre-#128 (`0.1.13` initrd hang) | [20261220-firstboot-qa-matrix.md](evidence/firstboot-qa/20261220-firstboot-qa-matrix.md) |
| `k114s` (M5 Pro) | Boot 1 & 2 reach DM (`fedora-kde` 28.2s/14.8s, `debian-kde` 19.2s/12.2s) | Both flag `speakerguardd-v2-provision.service` `status=2/INVALIDARGUMENT` before OOBE user creation | [20261220-firstboot-qa-matrix.md](evidence/firstboot-qa/20261220-firstboot-qa-matrix.md) |
| `j700` (MacBook Neo) | — | Skipped (unplugged at 12% battery during window) | [20261220-firstboot-qa-matrix.md](evidence/firstboot-qa/20261220-firstboot-qa-matrix.md) |

### EFI mount selection during first boot

[Installer #705](https://github.com/aurora-silicon/aurora-installer/pull/705#issuecomment-7893287295) fixes the busy unmount recorded above. The Wi-Fi helper now skips the temporary mount that the Stage 2 commit service owns. These checks cover the helper at `22db466d4702`, merged in [8d200571a430](https://github.com/aurora-silicon/aurora-installer/commit/8d200571a43064aa2e970727745671205d654729).

| Mac | Test | Result |
|---|---|---|
| J615 M3 Air | Debian KDE 50602324403 with the patched helper | On the first boot the helper used its own mount at `/run/aurora-wifi-firmware-esp`. Stage 2 commit finished on both boots. The second boot deferred the firmware download after a DNS error. |
| J316s M1 Pro | Saved Fedora 45, firmware 27.2, Linux `07adaadd88ab`, Aura `dev-8785b07e4bf4` | A read-only run of `find_esp` against the live device tree and mount table reused `/boot/efi`. One `findmnt` call, no new mount, same boot and zero failed units. |

The [first-boot matrix](evidence/firstboot-qa/20261220-firstboot-qa-matrix.md) retains the original failure for comparison. A distribution needs the updated helper before this fix applies to an unmodified installation.
