# J700 (MacBook Neo, A18 Pro): hands-on with public Beta 3, and Linux 7.4 test kernels, 23 Dec 2026

## By hand: fresh Fedora 45 GNOME from the public Beta 3 installer, kernel 7.3.0-87 (linux ecade607)

| Check | Result |
|---|---|
| Touch ID | finger added in Settings, 5 of 5 unlocks |
| Typing, trackpad, volume and brightness keys | pass |
| Lid closed for 1 min | awake in 1 s, Wi-Fi back |
| USB-C drive | mounts by itself in both ports: 10 Gb/s in one, 480 Mb/s in the other (a USB 2 port) |
| Charger | charges in both ports |
| USB-C monitor plugged in while running | 2560x1440 at 144 Hz after 1 s |
| Restart into macOS and back | pass |
| Headphones | **failed**: no switch while the speakers played, and choosing them by hand crashed the desktop. A fix is public since (speakerguardd-v2 0.94); not yet tried by hand on the Neo |

## Charging with a USB-C monitor (linux#7091), by hand
27 W charger connected the whole time. With the monitor (35 W offer) connected too, the battery drains and no power comes in. Monitor unplugged: charging after 4 to 10 s, 2 of 2. Monitor plugged in again: draining within a second. The SMC picks the monitor's larger offer; no way to change that from Linux was found.

## USB-C monitor after a re-plug at the start of a deep sleep
Kernel 7.3.0-84 and the same with linux#7449, 15 rounds each: the picture came back in 4 of 15 without the fix and in 15 of 15 with it. Judged by the kernel's connection state, not by eye. The fix is not in a public 7.3 kernel yet; Linux 7.4 main has it (linux#7450).

## Linux 7.4 test kernels, one-time starts on the lab Fedora
| Check | 7.4.0-aurora6 (ff0a9b65) | 7.4.0-aurora9 (dae46dda) |
|---|---|---|
| Light and deep sleeps | 2 and 5, all woke | 2 and 1, all woke |
| Function checks before deep sleep | 20 of 20 | 20 of 20 |
| Function checks after deep sleep | 19 of 20: 3 of 20 Wi-Fi pings lost, see below | 20 of 20 |
| Hardware video, six formats, 300 frames each | pass | not run |
| Wi-Fi country changes, iwd and wpa_supplicant | 10 of 10 each | not run |
| glmark2 off-screen | not listed here | 17143 to 17210 |
| Failed units, kernel warnings | 0, 0 | 0, 0 |

Wi-Fi loses a few pings in gaps of 1 to 2 s: 7 of 3000 on 7.3.0-87, 6 of 3000 on aurora6. A MacBook Air beside it lost 1 of 7400. Cause unknown.

Not tested on 7.4: a USB-C monitor, a finger on Touch ID, audible sound.
