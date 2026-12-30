# J614s s2idle sleep and wake on Omarchy (Arch Linux ARM), 2026-12-29

MacBook Pro 14" M4 Pro (`j614s`, 12-core CPU, 48 GB RAM). Sanitized: usernames,
hostnames, serial numbers and local paths are left out.

## Identity

| Item | Value |
| --- | --- |
| System | Arch Linux ARM with Omarchy (`omarchy-dev 4.6.0.r9917.g115a307-1`, `omarchy-mac 0.2.14-6`, `omarchy-mac-boot 20261219-1`) |
| Compositor | Hyprland 0.57.2 (upstream 0.57.2, commit `11cbc6c577b84ffb1edf4df3fc5b6128c3ae6947`) |
| Kernel | `linux-aurora 7.3.0.aurora22-1` = `06e433eff82483c8dfcc2b41e2780637d8b3050c`, `7.3.0-22-1-ARCH` |
| Aura | stage 1 `1.0.0b21`, stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`) |
| Firmware | OS FW 26.6.2 |
| Mesa | `mesa-aurora 1:27.0.0_devel.20261220.243657.d3ab9bb2a08-3` |

Default kernel cmdline; `mem_sleep` was `[s2idle] deep` and `/sys/power/state`
was `freeze mem`. Internal `eDP-1` (`3024x1964@120`) was active, a Dell U3421WE
was connected on `HDMI-A-1` (`3440x1440@59.973`), a SATECHI USB4 NVMe enclosure
carried a WD_BLACK SN850X 2000GB, and a 64 GB SD card was inserted. No kernel,
cmdline or config changes were made.

## s2idle results

Eight cycles of `rtcwake -d rtc1 -m freeze -s 20` in one boot. Each cycle
returned `rtcwake_rc=0` and the boot ID was unchanged before and after the run.
`suspend_stats` went from `success=9` to `success=17` with every `fail*` counter
at 0.

| Cycle | Suspended | Displays | USB4/NVMe SHA-256 | SD SHA-256 | Wi-Fi |
| --- | --- | --- | --- | --- | --- |
| 1 | 19.955 s | both on | match | match | back |
| 2 | 20.597 s | both on | match | match | back |
| 3 | 20.570 s | both on | match | match | back |
| 4 | 20.596 s | both on | match | match | back |
| 5 | 20.657 s | both on | match | match | back |
| 6 | 20.541 s | both on | match | match | back |
| 7 | 20.559 s | both on | match | match | back |
| 8 | 20.556 s | both on | match | match | back |

Suspended time is `CLOCK_BOOTTIME - CLOCK_MONOTONIC` across each `rtcwake`
call. The kernel log has eight `PM: suspend entry (s2idle)` and eight
`PM: suspend exit` lines.

### Displays after resume

On every resume:

- DRM: `card1-eDP-1` and `card1-HDMI-A-1` both `status=connected`,
  `enabled=enabled`, `dpms=On`.
- Hyprland: `eDP-1 3024x1964@120.00000 dpms=true disabled=false` and
  `HDMI-A-1 3440x1440@59.97300 dpms=true disabled=false`.
- `DP-1`, `DP-2`, `DP-3` and `USB-1` stayed disconnected/disabled.

### USB4 and NVMe after resume

Throughout the run the Thunderbolt devices listed the SATECHI `USB4 NVMe SSD
Pro Enclosure` (`vendor_name=Sariana LLC (dba SATECHI)`) authorized at
generation 4 with 2 RX and 2 TX lanes at 10.0 Gb/s. `nvme1n1` stayed a
`WD_BLACK SN850X 2000GB` with `3907029168` sectors. A 64 MiB direct read
(`dd bs=1M count=64 iflag=direct`) gave the same SHA-256 before the first
cycle and after every cycle:

```text
bf0a633361b2c51499bc9e86cd4326c79682488c448e4cbd137bc4d8189c0a46
```

No NVMe, Thunderbolt or USB4 errors were logged.

### SD card after resume

A 64 GB SD card (59.5 GiB; 200 MiB VFAT and 59.3 GiB exFAT partitions) was
mounted in the built-in reader. A 32 MiB random test file was written to the
mounted VFAT partition and synced. Before the first cycle and after every
resume the page cache was dropped and the file's SHA-256 was checked; all nine
checks matched:

```text
650a4e2d76e027c2f06b2480670c9c50b11239bebfd5023e9ab475e1fbe13b55
```

The test file was removed at the end. No mmc or I/O errors were logged.

### Wi-Fi and health

`wlan0` (`brcmfmac`) sampled `operstate=down` immediately after each wake, then
NetworkManager logged `Activation: successful` and a DHCP lease one to two
seconds later after every resume; the final state was `operstate=up`. No
Bluetooth device was connected. `systemctl --failed` reported 0 units and the
boot log had 0 Oops/WARN/BUG/Call Trace lines. No errors other than the DCP
RTKit syslog messages were logged during the cycles.

## Not tested

The OS lock screen was not exercised: `rtcwake -m freeze` writes to
`/sys/power/state` directly and bypasses `systemd-logind`. Lid-close s2idle,
audio and HDCP across resume were not tested. An earlier NixOS run on kernel
`1ce5def3908e` had one immediate wake in four s2idle cycles; that was not
reproduced in these eight cycles.
