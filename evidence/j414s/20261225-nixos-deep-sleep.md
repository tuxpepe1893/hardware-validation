# J414s Aurora NixOS kernel 7.3.0-1ce5def3908e: deep sleep

Four deep sleeps during normal use on 25 December 2026. All four woke on the same boot they started on. The results come from the system journal, not from a planned test.

## Environment

| Field | Value |
| --- | --- |
| Board | `apple,j414s` (`apple,t6020`), 16 GB |
| Distribution | Aurora NixOS 27.05, testing channel, KDE Plasma on Wayland |
| Kernel | `7.3.0-1ce5def3908e` (Linux commit `1ce5def3908e`), default command line, `mem_sleep` is `s2idle [deep]` |
| Aura Stage 1 / Stage 2 | `1.0.0b23` / `1.0.0b23.2` |
| OS firmware | `27.2` |
| Display | internal panel only |

## deep-sleep: working

| Boot | Slept (CET) | Duration | `boot object resumes` | GPU firmware back |
| --- | --- | ---: | --- | ---: |
| A | 11:23:42 to 11:27:19 | 3 min 37 s | 0 -> 1 | 3.19 ms |
| B | 11:40:32 to 12:06:44 | 26 min 12 s | 0 -> 1 | 3.18 ms |
| B | 12:53:48 to 13:39:56 | 46 min 8 s | 1 -> 2 | 3.16 ms |
| B | 13:50:37 to 14:39:50 | 49 min 13 s | 2 -> 3 | 3.15 ms |

- Every entry is `PM: suspend entry (deep)`, and every wake reports `held stuck 0`, `clusters stuck 0x0` and wake source `MTP.DOCK.CHANNELS.AP0.IRQ`. The second sleep was a lid close and open.
- No GPU fault, timeout or lost device was logged in the minute after any wake.
- Each wake logs `Unable to change power state from D3hot to D0, device inaccessible` for Wi-Fi, Bluetooth and the SD card reader. [#84](https://github.com/aurora-silicon/hardware-validation/issues/84) reports similar lines on this model.

## Not covered

- Battery drain during sleep, and sleep with an external display.
- A fifth deep sleep on this kernel also woke, but the GPU had already failed before it (aurora-silicon/linux#7122), so it is not counted.
