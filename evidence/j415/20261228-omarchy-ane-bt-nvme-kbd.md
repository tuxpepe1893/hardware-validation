# J415 (MacBook Air 15-inch, M2) — ANE, Bluetooth, NVMe, and Keyboard Backlight Verification

- **Date:** 2026-12-28
- **Board:** `apple,j415` (`apple,t8112`) — MacBook Air 15-inch (M2, 2023)
- **Kernel:** `7.3.0-22-1-ARCH` (`omacom/linux-aurora` `06e433eff824`, `linux-aurora 7.3.0.aurora22-1`)
- **Aura stage 2:** `1.0.0b21-gb31fa7f6`
- **Firmware:** OS stub `13.5`, system firmware `27.3 beta`
- **Userspace:** Arch Linux ARM (Omarchy dev)

## Neural Engine (`ane`)

Installed the pin-checked H14 ANE firmware (`apple/ane/h14_ane_fw_bia_j4xx.macho`, 4,938,552 bytes, SHA-256 `af587dfa96b1e01d2b2e0f9f776e5dbefebb44c7968b86fff7d2b19c4cbef0dd`) via `omarchy-ane-firmware-fetch` (`omarchy-ane` commit `7a8963096b49`) and bound `ane_t6021` on `26a000000.ane`:

```text
ane_t6021 26a000000.ane: fwload: chip revision 0x11 (fuse 0x23d2c8060: 48300000 00000002)
ane_t6021 26a000000.ane: BOOT-PHASE sequence returned 0000000000000000 (cpu_started=1 fw_alive=1 booted=1) CPU_STATUS=0x2c
ane_t6021 26a000000.ane: chman: table VALIDATED (mismatch mask 0x0)
[drm] Initialized ane 2.0.0 for 26a000000.ane on minor 0
ane_t6021 26a000000.ane: loaded ane_t6021 (DRM major 2 minor 0; ABI 2; legacy_only=1 chman_ok=1 booted=1; state HELD; BO cap 12288 MiB)
```

Ran `omarchy-ane-smoke` (`add-fixture`, H14 `fixtures/h14-anec/add/program-0.anec`, golden SHA-256 `94041b7cc10a66dfd76ecfd469728ad9d66f68b508f4a9744ce41208d6a4de0b`) for 3 consecutive runs (60/60 calls bit-exact, 0 errors):

```text
--- ANE smoke run 1 ---
omarchy-ane-smoke: add-fixture on t8112: 20/20 calls bit-exact, min 0.172 ms, median 0.199 ms
--- ANE smoke run 2 ---
omarchy-ane-smoke: add-fixture on t8112: 20/20 calls bit-exact, min 0.169 ms, median 0.223 ms
--- ANE smoke run 3 ---
omarchy-ane-smoke: add-fixture on t8112: 20/20 calls bit-exact, min 0.282 ms, median 0.327 ms
```

Sustained 15,000-call burst via `ane-run`:

```text
exec ms over 15000 calls: min 0.085 p10 0.092 p25 0.095 median 0.097 p75 0.122 p90 0.193 p99 0.203 max 3.264 mean 0.1139
```

Note: on `7.3.0-22` (ABI 2, `state HELD`), ANE stays powered once loaded; deep-sleep resume was not exercised in this run.

## Bluetooth (`bluetooth`)

Controller `0000:01:00.1` (`hci_bcm4377`, Broadcom BCM4387 `14e4:5f71`) exposed `/sys/class/bluetooth/hci0`. Unblocked `bluetooth` via `rfkill`, powered on via `bluetoothctl power on`, and verified LE discovery starts cleanly (controller MAC redacted):

```text
Controller XX:XX:XX:XX:XX:XX (public)
	Powered: yes
	Discovering: no
Discovery started
```

Powered off cleanly (`bluetoothctl power off` + `rfkill block bluetooth`) with 0 kernel errors.

## Internal NVMe Storage (`nvme`)

`APPLE SSD AP0512Z` (465.9 GiB) on `apple-nvme` (`27bcc0000.nvme`) with discard/TRIM granularity reported (`4K` / `2T`) and verified 4 MiB `dd conv=fsync` write + `sha256sum` read-back match on the encrypted btrfs root filesystem (`/var/tmp`):

```text
NAME    MODEL               SIZE DISC-GRAN DISC-MAX
nvme0n1 APPLE SSD AP0512Z 465.9G        4K       2T
NVMe (/var/tmp btrfs) 4MiB write/fsync/readback sha256 match: PASS (c85775c2b5e769ca5ff92d3ba75ac435e34fcd53954c8267f5ea4ce644708e7d)
```

Note: flush across deep sleep was not separately exercised on this 13.5 stub.

## Keyboard Backlight (`kbd-backlight`)

`/sys/class/leds/kbd_backlight` (`max_brightness=255`, PWM `fpwm1`) online; verified live sysfs brightness write (`0 -> 1 -> 0`) and read-back:

```text
kbd_backlight: orig=0 max=255 set1=1 restored=0
```
