# J414s Omarchy (Arch Linux ARM) kernel 7.3.0.aurora1-92 sweep 3 delta report

Follow-up zero-reboot delta hardware validation report for a 14-inch MacBook Pro M2 Pro (`j414s`, `Mac14,9`, SoC `t6020`) running Arch Linux ARM / Omarchy with Hyprland Wayland on `linux-aurora 7.3.0-1-92-ARCH` and the `27.2` stub.

This sweep-3 update records only 2 validation rows in `status/j414s.yml` (`nvram` and `capture-privacy-overlay`), verified read-only on the running boot with no reboot and no audio playback. All other rows in `status/j414s.yml` are left untouched (`ane` remains untested because ANE firmware is not installed on this host yet).

## Environment

| Field | Value |
| --- | --- |
| Board | MacBook Pro 14-inch M2 Pro (`apple,j414s`, `apple,t6020`), 10-core CPU, 16-core G14S B1 GPU, 32 GB RAM, APPLE SSD AP1024Z (`931.8G`) |
| Distribution | Omarchy Arch Linux ARM (`aarch64`), Hyprland Wayland |
| Kernel | `linux-aurora 7.3.0-1-92-ARCH` (`aurora-silicon/linux` commit `ecade607cd56`), default cmdline |
| Boot / Firmware | OS fw `27.2` (`mBoot-20457.61.4`), Aura `1.0.0b23.1` |
| Scope | Read-only live bare-metal verification on the running boot (no reboot, no audio playback) |
| Date / Tester | `2026-12-26` / `JJRPF` |

## Delta rows updated in `status/j414s.yml`

| Feature | State | Summary |
| --- | --- | --- |
| `nvram` | `partial` | Kernel `spi0.0` MTD `nvram` partition (`0x000000700000-0x000000800000`, `mtd3`, `1048576 B`, `nor`) and `mtd0`..`mtd4` live on running boot; startup-disk write and reboot-to-macOS/recovery test deferred (no-reboot session) |
| `capture-privacy-overlay` | `partial` | Kernel `capture_privacy` module (`mode=0`, `style=auto`, `panel_off=revoke`, `camera=auto`), `/sys/class/misc/capture-privacy`, and ISP `capture_active` (`0`) verified live; GNOME Settings / fullscreen visual overlay test not run on Omarchy/Hyprland |

### Boot NVRAM (`nvram`, `partial`)

- Kernel `spi0.0` MTD partition live on the running boot:
  - `0x000000700000-0x000000800000 : "nvram"`
- `/sys/class/mtd/mtd0`..`mtd4` inventory:
  - `mtd0`: `aura_stage1.log` (`16384 B`, `ram`)
  - `mtd1`: `aura_stage2.log` (`16384 B`, `ram`)
  - `mtd2`: `adt` (`507904 B`, `ram`)
  - `mtd3`: `nvram` (`1048576 B`, `nor`)
  - `mtd4`: `firmware` (`7340032 B`, `nor`)
- Known gap (`nvram` marked `partial`): read-only MTD/NVRAM partition presence verified on the running system; startup-disk write and reboot-to-macOS/recovery test deferred (no-reboot session).

### On-screen camera and microphone privacy indicator (`capture-privacy-overlay`, `partial`)

- Kernel boot log:
  - `capture_privacy: mode 0 (off: desktops show their own indicator), style auto, panel off: revoke, camera: auto`
- Live sysfs and misc device nodes verified read-only:
  - `/sys/class/misc/capture-privacy` present
  - `/sys/module/capture_privacy/parameters/`: `camera=auto`, `mode=0`, `panel_off=revoke`, `position=0,0`, `style=auto`, `uncovered=0`
  - `/sys/devices/platform/soc/384000000.isp/capture_active` reads `0`
- Known gap (`capture-privacy-overlay` marked `partial`): kernel `capture_privacy` module, misc device, and ISP `capture_active` sysfs verified live; GNOME Settings / fullscreen visual overlay test not run on Omarchy/Hyprland.
