# Mac mini M6 J873g platform profile verification

Tested on December 24, 2026, after rebooting into a local Omarchy kernel package built with the upstream CLPC profile fix.

- Board: Apple Mac mini (M6), `apple,j873g`, T8152
- OS: Omarchy `4.6.1-1.216`, Hyprland Wayland session
- Aura: `1.0.0b23.2-1`; macOS boot stub: `27.2`
- Kernel: `7.3.0-1-99.1-ARCH`, local package `linux-aurora 7.3.0.aurora1-99.1`
- Kernel source: [release -99 base](https://github.com/aurora-silicon/linux/commit/ecd83d78d58a70bf88fe002b3defbcd6675d9f55) plus [CLPC profile backport](https://github.com/aurora-silicon/linux/commit/0a323bb91b74a78e452384afcbc418dc1d12f40a)
- Graphics: Apple M6 (G18G B1), Mesa build `6e98bc6c876`; HDMI mode `2560×1440 @ 119.998 Hz`

The stock `-99` kernel on this machine exposed `low-power balanced` through the `apple-clpc` platform-profile handler. After booting the patched kernel, the same handler exposed `low-power balanced performance`.

Each transition was requested with `powerprofilesctl set` and read back from both `powerprofilesctl get` and the kernel platform-profile interface.

| Requested profile | CLI readback | Kernel readback |
| --- | --- | --- |
| `balanced` | `balanced` | `balanced` |
| `power-saver` | `power-saver` | `low-power` |
| `performance` | `performance` | `performance` |

`powerprofilesctl list` reported `PlatformDriver: platform_profile` and `Degraded: no` for `performance`. The original active profile was restored after testing. This run verifies desktop boot, profile enumeration, and profile switching on the cited local backport. Sustained performance and power consumption were outside this run's scope.

![Running Omarchy desktop system information and power profiles on the M6 Mac mini](20261224-omarchy-clpc-system-info.png)
