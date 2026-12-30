# J614s Wi-Fi WoWLAN magic-packet wake on Omarchy (Arch Linux ARM), 2026-12-29

MacBook Pro 14" M4 Pro (`j614s`, T6040). Sanitized: usernames, hostnames,
network names, IP and MAC addresses, serial numbers and local paths are left
out.

## Identity

| Item | Value |
| --- | --- |
| System | Arch Linux ARM with Omarchy Mac |
| Kernel | `linux-aurora 7.3.0.aurora22-1` = `06e433eff82483c8dfcc2b41e2780637d8b3050c`, `7.3.0-22-1-ARCH` |
| Aura | stage 1 `1.0.0b21`, stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`), U-Boot `2026.07-g84382f65f672-dirty` |
| Firmware | OS FW 26.6.2 |
| Wi-Fi | `brcmfmac` on `wlan0`, 5 GHz, connected to the same WLAN as the iPhone |

`iw phy0` reports WoWLAN support for `wake up on magic packet`.
`/sys/class/net/wlan0/device/power/wakeup` is `enabled`. WoWLAN was enabled at
runtime only for the test:

```
sudo iw phy0 wowlan enable magic-packet
iw phy0 wowlan show
```

`iw phy0 wowlan show` then reported `WoWLAN is enabled: * wake up on magic
packet`. The NetworkManager connection property stayed at
`802-11-wireless.wake-on-wlan: 0x1 (default)`; no persistent network, firewall,
kernel or cmdline change was made. UFW stayed active and logged the host-level
UDP port 9 packets as blocked; the Wi-Fi firmware still matched the magic
packet and woke the SoC.

The magic packets were sent from an iPhone 16 Pro on the same WLAN using a
WoL app configured with the Mac's Wi-Fi MAC and the broadcast address on UDP
port 9. Each packet had a 102-byte magic-packet payload (110 bytes UDP
length). The internal display was active, the lid was open, and no Ethernet or
Thunderbolt device was attached.

## Suspend and wake results

Two magic-packet trials and one no-packet RTC control were run in the same
boot (`mem_sleep` was `[s2idle] deep`).

| Run | Mechanism | Suspend entry to exit | Suspended | UDP port 9 packets | Input wake counter | Result |
| --- | --- | --- | --- | --- | --- | --- |
| Magic 1 | iPhone WoL app, `systemctl suspend` | 21:24:52 to 21:25:05 | ~13 s | 5 magic packets, 102 B payload | operator confirmed automatic wake; Touch ID used only to log in afterwards | woke early |
| Magic 2 | iPhone WoL app, `systemctl suspend` | 21:29:45 to 21:29:55 | 9.200 s (`CLOCK_BOOTTIME - CLOCK_MONOTONIC`) | 5 magic packets, 102 B payload | 4 to 4 (unchanged) | woke early |
| Control | RTC alarm, `rtcwake -d rtc1 -m freeze -s 20` | 21:30:39 to 21:31:00 | ~21 s | 0 | 4 to 4 (unchanged) | RTC wake |

All three cycles logged `PM: suspend entry (s2idle)` and `PM: suspend exit`,
and the boot ID was unchanged. `suspend_stats` ended at `success=4, fail=0`
with every `failed_*` counter at 0; `systemctl --failed` was empty. In the
control run the RTC wakeup source
`509014000.spmi:pmic@e:rtc` event count went from 0 to 2, and no magic packet
was sent. One extra suspend during setup was woken manually via input when no
packet was sent; it is not counted as a WoWLAN result.

On the magic-packet runs, the five UDP packets appeared in the kernel log at
the wake second with ports `SPT=53229, DPT=9` and UDP length 110 (102-byte
magic payload). The `macsmc-input` wakeup event counter did not change on the
instrumented run (4 to 4), confirming the wake was not from the keyboard,
lid or power button. `wlan0` reassociated and obtained its IPv4 and IPv6
addresses again within about 1 to 2 seconds after each resume; no kernel
error, Oops or failed unit was logged.

## Scope

Covered: Wi-Fi magic-packet wake from s2idle on the current Arch Linux ARM /
Omarchy Aura b21 stack, two magic-packet wakes and one 20 s RTC control,
with the built-in Wi-Fi and an iPhone on the same WLAN. Not covered: deep
sleep (the selected sleep mode was s2idle), wake after roaming or disconnect,
Ethernet wake (no Ethernet port on this Mac), and repeated multi-hour sleep.
