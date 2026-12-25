# MacBook Pro 14" M5 Pro OLED (`k114s`): Beta 4 final media, mics, and Geekbench 6 (`7.4.0-aurora18` + `1.0.0b23.3`), 25 Dec 2026

Guarded one-shot boot on installed Ubuntu 26.04.1 LTS with Beta 4 final kernel `7.4.0-aurora18` (`302ed355f062`, matched `t6050-k114s.dtb`), Aura Stage 2 `1.0.0b23.3`, U-Boot `2026.07-aurora-src.20261223153824-ge42101402032`, stub firmware `27.2`. Night mode enforced throughout (dark, muted, zero audio playback).

| Cell | Result |
| --- | --- |
| `video` | 1080p60 H.264 (`v4l2slh264dec`) and 1080p60 HEVC (`v4l2slh265dec`) hardware decode PASS via V4L2 Request API |
| `av1` | 1080p60 AV1 (`v4l2slav1dec`) hardware decode PASS via V4L2 Request API |
| `video-enc` | Ubuntu `gstreamer1.0-plugins-good 1.28.2-2ubuntu0.7+aurora1` (`ubuntu-aurora#75` fix): 30 frames each at `640x360` (non-mod-16) and `640x480` H.264 (`430,083` / `468,277` B) and HEVC (`434,620` / `479,755` B) encoded via `v4l2h264enc`/`v4l2h265enc` and decoded clean by `ffmpeg` |
| `mics` | Silent 2 s 3-channel 48 kHz `S32_LE` capture from `AppleK114Mic` (`hpai`, `Internal Mic Jack = on`): `96,000` frames, `916,829 / 1,152,000` non-zero bytes, zero playback |
| `bench-cpu` | Geekbench 6.7.1 CPU: https://browser.geekbench.com/v6/cpu/19634825 |
| `bench-gpu` | Geekbench 6.7.1 Vulkan (`Apple M5 Pro (G17S B1)`): https://browser.geekbench.com/v6/compute/7026343 |

Kernel log during the run: `0` faults/warnings (`WARNING:`/`BUG:`/`Oops:`), clean reboot back to saved `7.3.0-10-aurora` (`0` failed units).
