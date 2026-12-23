# J616s: deep sleep, restart and hardware cursor on the first Beta 3 kernel update (22 December 2026)

- **Mac:** MacBook Pro 16-inch, M4 Pro (J616s, T6040), firmware 27.2, Fedora 45, GNOME Shell 51.1
- **Kernel:** linux `601e830b`, a local build of the update candidate. It has the same tree (`7c9812d50882`) as the merged `release/7.3.0-neo` commit `461837dc`. Started once, not the saved default.
- **GPU driver:** `drm/aurora`. A USB-C hub with a monitor, a USB SSD and Ethernet was attached, wake settings as shipped, lid open.

> **Correction, 22 December:** the desktop and the GPU test on this Mac were drawing in software. Its Mesa (26.3.0-45) was too old for `drm/aurora`, so these runs don't show that the GPU draws after a deep sleep. The sleep, wake and restart results stand. A repeat on the real GPU follows.

## Deep sleep

| Test | Result |
| --- | --- |
| 30 s, woken by the clock | 13 of 13 |
| 30 s under load (on the processor, not the GPU) | 1 of 1 |
| USB-C unplug simulated from another Mac after 60 s | 1 of 1, woke at once, no reset |

After each wake, the internal display, Wi-Fi, Bluetooth, USB and sound card were back. The kernel log has no oops, warning or crash.

**Known problem:** a USB disk mounted through the same hub as the monitor is disconnected at each sleep ([linux#7436](https://github.com/aurora-silicon/linux/issues/7436)).

**Not tested here:** a closed lid, long sleeps, battery use, and a cable plugged in while the Mac is asleep.

## Restart

3 of 3 restarts from this kernel into itself, back in 31 to 32 s. Apple's crash counter read 0 on two of them; the third boot log had no counter line. No new entry in Apple's crash list, 0 failed units. This is the fix for [linux#7370](https://github.com/aurora-silicon/linux/issues/7370), merged in [linux#7372](https://github.com/aurora-silicon/linux/pull/7372).

With the power controller's restart command left out by a test module, the watchdog restarted the Mac instead, back in 35 s (1 of 1).

## Hardware cursor

The display driver now offers 3 cursor planes (18 and 21 December: 0). While a test pointer moved for 8 s, GNOME showed it on the cursor plane, 256x256, next to the desktop's 3456x2234 plane. A native KDE session was not tested.

## The packaged update kernel

Fedora package `kernel-aurora` 7.3.0-86.fc45, built from linux `461837dc`. Its files were started once from the RPMs, not installed with `dnf`.

| Test | Result |
| --- | --- |
| Start | 1 of 1, 0 failed units |
| Restart into itself | 1 of 1, 29 s, no new crash entry |
| Deep sleep, 30 s, woken by the clock | 1 of 1, everything back as above |

Arch package `linux-aurora` 7.3.0.aurora1-90, installed with `pacman` into a copy of the Beta 3 Arch KDE image: 1 start, 12.4 s, desktop, network and Bluetooth up, 0 failed units.

## Beta 3 images started on this Mac

| Image | Run | Start 1 | Start 2 |
| --- | --- | --- | --- |
| Fedora GNOME | 50980384784 | 18.6 s | 14.5 s |
| Arch KDE | 50984137358 | 13.2 s | 10.0 s |
| Omarchy | 50982352229 | passed | passed |

- Arch KDE, start 2: the test tool reported a still boot animation because it judged the external monitor, which was still black. The built-in screen showed the animation.
- Omarchy: the external monitor was listed as 0x0 under Hyprland ([omarchy-aurora#118](https://github.com/aurora-silicon/omarchy-aurora/issues/118)). The built-in screen ran at 3456x2234, 120 Hz.
