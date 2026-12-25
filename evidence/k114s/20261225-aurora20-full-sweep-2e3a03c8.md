# MacBook Pro 14" M5 Pro OLED (`k114s`): Beta 4 `7.4.0-aurora20` full sweep (`2e3a03c8` + `1.0.0b23.3`), 25 Dec 2026

Guarded one-shot boot on installed Ubuntu 26.04.1 LTS with Beta 4 kernel `7.4.0-aurora20` (`2e3a03c89cf5`, matched `t6050-k114s.dtb`, default cmdline with no `xe` override), Aura Stage 2 `1.0.0b23.3` (Stage 1 `1.0.0b23`), U-Boot `2026.07-aurora-src.20261223153824-ge42101402032`, stub firmware `27.2`. Night mode enforced throughout (panel off via Mutter `PowerSaveMode=3`, keyboard backlight `0`, sinks muted at `0.03`, zero audio playback).

| Area | Result |
| --- | --- |
| Boot & stub | `os_fw=27.2`, `sys_fw=27.2`, `stage1=1.0.0b23`, `stage2=1.0.0b23.3`, `uboot=ge42101402032`, `failed_units=0`, clean reboot back to saved `7.3.0-10-aurora` |
| CPU / PMU / MTE / cpufreq / cpuidle | 18 CPUs online (`0-17`, Apple M5 Pro T6050 @ 4.6 GHz), 3 cpufreq policies (`300-4380` / `300-4608` MHz, `schedutil`), cpuidle `state0 state1`, `apple_t6050_pmu`, `PR_GET_TAGGED_ADDR_CTRL=0x0`, SME default off (opt-in verified in `20261225-aurora20-sme-2e3a03c8.md`) |
| Internal display | `card1-eDP-1` connected, 26 modes including `3024x1986` @ `120 Hz`, `vrr_capable=1`, notch `96 pixel (shown)`, `capture_privacy` mode 0 initialized |
| GPU | Vulkan 1.4.370 on `Apple M5 Pro (G17S B1)`, 204 extensions including `VK_KHR_ray_tracing_pipeline`, `VK_KHR_acceleration_structure`, `VK_KHR_ray_query`, `VK_EXT_mesh_shader`, `VK_KHR_cooperative_matrix` |
| ANE & camera | `/dev/accel/accel0` (`508000000.neural-processor`) opened; `apple-isp` (`/dev/video0`) streamed 10 frames via `v4l2-ctl` |
| Video decode (`video`, `av1`) | 1080p60 H.264 (`v4l2slh264dec`), HEVC (`v4l2slh265dec`), and AV1 (`v4l2slav1dec`) hardware decode PASS via V4L2 Request API |
| Video encode (`video-enc`) | Ubuntu `gstreamer1.0-plugins-good 1.28.2-2ubuntu0.7+aurora1`: 30 frames each at `640x360` (non-mod-16) and `640x480` H.264 (`430,083` / `468,277` B) and HEVC (`434,620` / `479,755` B) encoded via `v4l2h264enc`/`v4l2h265enc` and decoded clean by `ffmpeg` |
| Media engines (`scaler`, `jpeg`, `prores`) | `v4l2convert` scaler (`1280x720 -> 640x360`); JPEG enc (`19,927` B, PSNR `39.50 dB`) + dec (`460,800` B, PSNR `72.53 dB`); ProRes dec (`614,400` B, PSNR `64.63 dB`) + 1080p30 HQ enc (`11,530,696` B, decoded clean) |
| Microphones (`mics`) | Silent 2 s 3-channel 48 kHz `S32_LE` capture from `AppleK114Mic` (`Internal Mic Jack = on`): `96,000` frames, `911,881 / 1,152,000` non-zero bytes, zero playback |
| Storage / NVRAM / crypto | NVMe 64 MiB random write/sync/read SHA-256 verified; `aurora-nvram read` (44 vars); `aes-apple-sio` + `aes-ce` present |
| USB / USB4 PCIe | 5 USB devices; Thunderbolt 5 Barlow Ridge hub (`0003:01:00.0`, `JHL9480`) + tunneled PCIe GPU (`0003:05:00.0`, Intel DG2 Arc A380) enumerated |
| SMC / battery / MagSafe / USB-PD / power profiles | 15 hwmon devices, `apple-pmu-rtc` (`rtc1`), battery `100% Full`, MagSafe AC online `1`, 6 Type-C ports, `powerprofilesctl` `power-saver`/`balanced`/`performance` roundtrip |
| Wireless / NFC | Wi-Fi `wlp1s0f0` up (`5785 MHz`, `-39 dBm`, ping OK), 52 6 GHz channels, Bluetooth `hci0` powered, `apple-stockholm` NCI 1.0 (`fw 41010160`) |
| Input / touchscreen / SEP / Touch ID / lid | MTP keyboard, trackpad, Force Click, touchscreen present; SEP `/dev/hwrng` 64 B; `fwupdmgr security` 17 HSI attributes; `/dev/sep-bio*` + `fprintd` device present; emulated `SW_LID` toggled Internal Mic Jack (`on -> off -> on`) and `fprintd` device (`1 -> 0 -> 1`) |
| Sensors / kbd backlight | 5 AOP IIO sensors (`als-temp`, `als`, `accel`, `devmotion6`, `gyro`); keyboard backlight `max_brightness=255` (kept at `0`) |
| Benchmarks (`bench-cpu`, `bench-gpu`) | Geekbench 6.7.1 CPU: https://browser.geekbench.com/v6/cpu/19635626 ; Vulkan GPU (`Apple M5 Pro (G17S B1)`): https://browser.geekbench.com/v6/compute/7026580 |
| Sleep | `s2idle` (`rtcwake -d rtc1 -m freeze -s 12`, Wi-Fi back) and `deep-sleep` (`rtcwake -d rtc1 -m mem -s 18`, Wi-Fi back) executed after media + Geekbench 6 workload; `speakerguardd-v2` active (0 s audible); `0` kernel faults/warnings (`WARNING:`/`BUG:`/`Oops:`) |

Not covered in this run: SD card (no card inserted), external displays (none connected), speakers/headphones (night quiet rules).
