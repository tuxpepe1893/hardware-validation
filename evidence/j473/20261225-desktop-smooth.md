# Desktop frame pacing on the M2 Mac mini (J473)

25 December 2026 (17:44–17:48 AEDT), Fedora 45 aarch64, stub OS firmware `27.2`. Saved default kernel `7.3.0-86.fc45.aurora.aarch64`, Stage 2 `1.0.0b23.1-1-g839d6986`, default arguments, `boot_id` prefix `906809b1`. Mesa `mesa-aurora-dri-drivers-27.0.0-18.fc45.aurora.aarch64`. No reboot, no package changes, no sound.

## What ran

Native GNOME (`gnome-shell-51.2-1.fc45.aurora2`, `mutter-51.2-6.fc45.aurora`) on the lit external fixed-HDMI display (`HDMI-A-1` in DRM sysfs / `HDMI-1` in Wayland `wl_output`, `1920x1080` at `120.000 Hz`, GDK integer scale `1`) via `work/desktop-smooth/v2` (`control`, then `pointer`: Mutter RemoteDesktop relative horizontal motion over a static full-screen window, `1000` requests over `7.990 s`).

Live device tree and DRM plane enumeration:

- `dcp@231c00000`: `apple,iomfb-surfaces = [1, 1, 0, 1]`, `apple,camera-indicator-surface` absent
- `dcp@271c00000`: `apple,iomfb-surfaces = [1, 1, 0, 1]`, `apple,camera-indicator-surface` absent
- **0 DRM cursor planes** (`0/230` active samples in control, `0/497` in pointer, `0/174` during pointer motion, `0` cursor position changes). Mutter composites the pointer in software on the primary plane.

## Measurements

Successive `iomfb_swap_complete` intervals (`>1.5` refresh periods = `>12.5 ms` at `120 Hz`):

| Run / Phase | Intervals | Hz | p50 (ms) | p90 (ms) | p99 (ms) | max (ms) | Gaps >1.5p |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Control `overview0..2` | 23–26 each | 95.16–111.45 | 8.334–8.336 | 8.349–8.409 | 16.679–33.405 | 33.405 | 2, 2, 2 |
| Control `overview3` | 27 | 120.00 | 8.333 | 8.342 | 8.356 | 8.356 | 0 |
| Control `app_open` | 18 | 119.97 | 8.332 | 8.344 | 8.389 | 8.389 | 0 |
| Control `animation` DCP | 834 | 119.28 | 8.333 | 8.340 | 8.351 | 41.756 | 2 |
| Control GTK presented | 834 | 119.28 | 8.333 | 8.334 | 8.334 | 41.667 | 2 |
| Pointer `overview0,2` | 26–27 each | 108.03–111.45 | 8.331–8.333 | 8.405–8.409 | 16.683–16.723 | 16.723 | 2, 3 |
| Pointer `overview1,3` | 26 each | 119.98–120.00 | 8.334 | 8.342–8.349 | 8.361–11.416 | 11.416 | 0, 0 |
| Pointer `app_open` | 43 | 120.02 | 8.333 | 8.340 | 8.415 | 8.415 | 0 |
| Pointer `animation` DCP | 834 | 119.14 | 8.333 | 8.341 | 8.693 | 50.065 | 2 |
| Pointer GTK presented | 833 | 119.14 | 8.333 | 8.334 | 8.334 | 50.001 | 2 |
| Pointer motion DCP | 830 | 118.71 | 8.333 | 8.345 | 8.522 | 41.719 | 4 |

Pointer requests: `1000` in `7.990 s`, largest gap `41.3 ms`. Short overview transitions include idle time before the animation begins.

Zero DCP/GPU/display kernel warnings during either run (streamed `dmesg`), `SELinux=Enforcing`, `0` failed units, same `boot_id` before and after.

## Not measured

- GPU baseline: `glmark2-wayland` is not installed on the saved J473 install and the kit does not install benchmarks.
- Hardware cursor plane: needs cursor-plane kernel support in the saved default.
- Native KDE, window drag.
