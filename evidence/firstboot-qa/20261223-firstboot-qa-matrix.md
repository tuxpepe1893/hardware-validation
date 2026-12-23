# First-boot matrix, 23 December 2026

The Beta 3 images on eight lab Macs, plus the newer Omarchy image that replaced the first one the same morning. **92 rows passed, 3 failed.** Each cell shows the time to the login screen or setup for the first and the second boot. A dash means not tested on that Mac.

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

**How it was tested.** Each published image was started from a file on the Mac's own disk, then started a second time. The installed system was not changed. A pass needs all of this on both boots:

- the login screen or setup appears
- a network address within 90 seconds, and a Bluetooth adapter
- no failed services
- new disk IDs and a disk grown to its full size

## Failures

- **Ubuntu GNOME on J316s:** both starts reach the desktop, but speaker protection did not start, so the speakers stay off. Fixed by [speakerguardd#472](https://github.com/aurora-silicon/speakerguardd/pull/472), which is newer than this image.
- **Arch GNOME on K114s:** the same on the first start only; the second start passes. Fixed by [speakerguardd#477](https://github.com/aurora-silicon/speakerguardd/pull/477), also newer than this image.
- **Omarchy on J700 (MacBook Neo):** the desktop starts, but Wi-Fi does not connect with this image. Fixed by [omarchy-aurora#121](https://github.com/aurora-silicon/omarchy-aurora/pull/121); the newer image `omarchy-hyprland-51124157815` passes both starts and is the one offered now.

## Limits

- **J316s** has no working screen and **J473** had no monitor. A pass there means the system started, not that a picture was seen.
- **J473** uses Ethernet, so its passes do not cover Wi-Fi.
- **Omarchy** boots include extra checks, about 80 seconds in the second boot and more with the newer image. They are not login times.
- **5 rows were judged again.** The test itself had read NixOS settings or a second, still dark output wrongly. The saved logs of those rows show no fault in the image.
- **Not covered:** a real installation through the installer app, encrypted installs, audible sound, and M6 Macs. Sleep is tested separately.
