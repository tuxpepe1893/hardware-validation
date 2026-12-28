# J414s Omarchy Beta 4 (`7.4.0-aurora22`) variant start, board parts, and ANE

Hardware validation report for a 14-inch MacBook Pro M2 Pro (`apple,j414s`, `Mac14,9`, SoC `T6020`, `m2-pro-10c16g` 10-core CPU / 16-core G14S B1 GPU) running Arch Linux ARM / Omarchy Beta 4 on kernel `7.4.0-aurora22` (`de3d42b76e4f`), Aura `1.0.0b23.2-1`, and OS firmware `27.2`.

## Environment

| Field | Value |
| --- | --- |
| Board | MacBook Pro 14-inch M2 Pro (`apple,j414s`, `apple,t6020`, `Mac14,9`), 10-core CPU / 16-core G14S B1 GPU (`m2-pro-10c16g`), 32 GB RAM |
| Distribution | Arch Linux ARM / Omarchy Beta 4 (`aarch64`), Hyprland Wayland |
| Kernel | `7.4.0-aurora22` (`aurora-silicon/linux` commit `de3d42b76e4f`), default cmdline |
| Aura | `1.0.0b23.2-1` |
| Firmware | OS fw `27.2` |
| System health | 0 failed systemd units, 2-minute deep sleep verified, display/brightness/Wi-Fi/GPU clean |
| Date / Tester | `2026-12-26` / `JJRPF` |

## Variant start (`m2-pro-10c16g`)

- Clean Omarchy Beta 4 boot on `j414s` `m2-pro-10c16g` (10 CPU cores, 16-core G14S B1 GPU) with kernel `7.4.0-aurora22` (`de3d42b76e4f`), Aura `1.0.0b23.2-1`, and OS firmware `27.2`.
- 0 failed systemd units; internal display and brightness, Wi-Fi, and GPU clean; 2-minute deep sleep verified.

## Board parts read live

New parts read directly from live sysfs/PCI/driver state on Beta 4 `7.4.0-aurora22` (distinct from the 512 GB `ssd-ap0512z` unit already recorded on `j414s`):

| Role | Part id | Observed live |
| --- | --- | --- |
| Internal storage | `ssd-ap1024z` | `APPLE SSD AP1024Z` (1 TB variant, fw `591.40.3`, 3 namespaces: `nvme0n1`–`nvme0n3`) |
| NVRAM chip (NOR flash) | `nor-macronix-8m` | `spi0.0` Macronix 8 MiB SPI NOR: `manufacturer=macronix`, sysfs `jedec_id=c2`, SFDP rev `1.6` (8 MiB, 4 KiB erase block), `mtd3=nvram` (1 MiB) + `mtd4=firmware` (7 MiB); full 3-byte JEDEC ID not exposed by `spi-nor` sysfs |

## Status row updated in `status/j414s.yml`

### Neural Engine (`ane`, `partial`)

- `284000000.ane` binds cleanly to `ane_t6021` together with its IOMMU and power domains, with zero kernel errors.
- Known gap: T602x currently only has the H14 `request_firmware()` path (`13.5` selene) and has no `27.2` preload path wired yet. On stub `27.2`, no `/dev/accel/accel0` device node is created, `omarchy-ane-firmware-fetch` refuses on stub `27.2`, and `omarchy-ane-smoke` fails `0/20`.
