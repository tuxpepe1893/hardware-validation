# A18 Pro series

[Back to the board](../README.md) · [All features](../Features.md)

Target pin (27.2 stable gate — pending kernel pin lock): kernel `TBD` · Aura [`v1.0.0b21.1`](https://github.com/aurora-silicon/aura/releases/tag/v1.0.0b21.1) · firmware `27.2` ([`pin.yml`](../pin.yml))

✅ working on target pin · ✅⏳ stale working (older/other kernel or Aura) · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

| Feature | MacBook Neo<br>`j700` T8140 |
|---|---|
| Boot to desktop (default cmdline) | [✅⏳](https://github.com/aurora-silicon/aura/pull/983#issuecomment-7895574338) |
| On the 27.2 stub (stub + system firmware upgraded) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Internal display + brightness | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-c05d7b65-main74.md) |
| External display (USB-C/TB/HDMI) | [⚠️](https://github.com/aurora-silicon/linux/issues/7093) |
| Audio over HDMI / DisplayPort (incl. multichannel) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-edge-735485e6-msi-audio.md) |
| HDCP 2.2 on external outputs (DRM Content Protection reaches Enabled; Type 1 where the sink supports it) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-hdcp-msi-735485e6.md) |
| GPU full clocks + GL/Vulkan | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-7.3.0-82.md) |
| GPU hardware ray tracing + mesh shading (Vulkan ray query / mesh shader) | [⚠️](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-7.3.0-82.md) |
| Speakers (speakerguardd v2) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Headphone jack | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261224-neo-headphones-disk-load.md) |
| Microphones (HQ default, LP hidden) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-c05d7b65-main74.md) |
| Mic hardware disconnect on lid close (capture recovers on open) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Camera | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-c05d7b65-main74.md) |
| On-screen camera and microphone privacy indicator (GNOME) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Wi-Fi | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-c05d7b65-main74.md) |
| Wi-Fi 6 GHz band (Wi-Fi 6E / 7) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Bluetooth | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-c05d7b65-main74.md) |
| Keyboard, trackpad, Force Touch | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261223-neo-hands-on-7.3.0-87-and-7.4.md) |
| Touch ID, built-in sensor (enrol + unlock + sudo) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261223-neo-hands-on-7.3.0-87-and-7.4.md) |
| Touch ID on an external Magic Keyboard with Touch ID | ⬜ |
| Touch ID disabled while the lid is closed (clamshell; re-enabled on open) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Secure Enclave: mailbox, secure storage, TRNG | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Secure boot chain: signed Stage 2 + UEFI Secure Boot + signed UKI + lockdown (unsigned or tampered pieces refused) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261214-272-secure-boot-enforce.md) |
| Device Security reporting in GNOME Settings (individual fwupd checks) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Remote boot attestation on saved Linux (monitor TPM, SEP keys, measured log and verified quote) | [⚠️](https://github.com/aurora-silicon/aurora-platform/issues/57) |
| SMC: sensors/thermals, fans, AC adapter, lid + power button, RTC wake | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| SMC battery + charging (incl. charge limit) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| USB-C power delivery: charge from any USB-C port, fast charge, power to devices | [⚠️](https://github.com/aurora-silicon/linux/issues/7091) |
| Power profiles (low power / balanced / performance, macOS-like budgets) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| CPU frequency scaling (all clusters reach max, idle down) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| CPU idle states (deep idle, residency) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| CPU performance counters (perf on every core type) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Arm SME matrix unit (M4 / A18 Pro and later) | [⚠️](https://github.com/aurora-silicon/linux/pull/6775) |
| Sleep (s2idle) + wake | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-c05d7b65-main74.md) |
| Deep sleep (SoC off) + wake | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-7.3.0-82.md) |
| Reboot, power off, watchdog | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Boot NVRAM: set startup disk, reboot to macOS / recovery | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Internal NVMe storage (ANS): throughput, TRIM, flush across sleep | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261224-neo-headphones-disk-load.md) |
| Neural Engine | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Video decode (AVD: H.264/HEVC/VP9; AV1 on its own row) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-7.3.0-82.md) |
| AV1 hardware decode (M3 / A18 Pro and later) | [⚠️](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-7.3.0-82.md) |
| Video encode (AVE: H.264/HEVC) + MCTF pre-filter | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-7.3.0-82.md) |
| JPEG encode + decode (hardware) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| ProRes encode + decode (hardware) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-7.3.0-82.md) |
| Hardware scaler / colour converter (M2M) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| USB-C data, USB4/Thunderbolt | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261223-neo-hands-on-7.3.0-87-and-7.4.md) |
| Wake on LAN / WLAN (magic packet over Ethernet, or Wi-Fi on Macs without Ethernet) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| AOP sensors (ambient light / TrueTone, lid angle, accel/gyro) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-c05d7b65-main74.md) |
| Camera privacy indicator LED | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/f196744218948b3d9e724182752c18cd8ef9e890/evidence/fleet/20261213-linux-5295-panel-checks.md#j700-combined-kernel) |
| Hardware AES crypto engine (apple-aes) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| NFC (Stockholm, Apple Pay controller on SPMI) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| CPU identification (CPU-X, the Linux CPU-Z): cores, clusters, max clocks | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Geekbench 6 CPU (single / multi) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Geekbench 6 GPU (Vulkan + OpenCL) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261218-b1-sweep-b06c27f1.md) |
| Bootloader keyboard: internal (U-Boot and GRUB) | [⚠️](https://github.com/aurora-silicon/u-boot/pull/119) |
| Bootloader keyboard: USB (U-Boot and GRUB, direct and via dock) | ⬜ |
| Desktop frame pacing and hardware cursor (GNOME and KDE Wayland) | [⚠️](https://github.com/aurora-silicon/linux/pull/5668) |

0 of 57 applicable cells working on target pin (47 stale working, 0 not applicable).

## Not working / partial

- ⚠️ **j700** External display (USB-C/TB/HDMI): Plugged in while running: 2560x1440 at 144 Hz, seen by eye. Some starts missed the monitor (linux#7093), not seen since 21 Dec. After a re-plug at the start of a sleep it can stay off until plugged in again; fixed by linux#7449, not in a public 7.3 kernel yet. (https://github.com/aurora-silicon/linux/issues/7093)
- ⚠️ **j700** GPU hardware ray tracing + mesh shading (Vulkan ray query / mesh shader): 7.3.0-84, default GPU driver (drm/aurora): mesh shaders are available, Vulkan ray tracing is not. (https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-7.3.0-82.md)
- ⚠️ **j700** Remote boot attestation on saved Linux (monitor TPM, SEP keys, measured log and verified quote): /dev/sep-attest present with 5 boot-security measurements on b06c27f1 + CTXR aura 1.0.0b23; verifier rollout tracked in aurora-platform#57. (https://github.com/aurora-silicon/aurora-platform/issues/57)
- ⚠️ **j700** USB-C power delivery: charge from any USB-C port, fast charge, power to devices: The charger alone charges in both ports. With a USB-C monitor that supplies power it often doesn't charge, even with a charger connected too. Unplug the monitor to charge. (https://github.com/aurora-silicon/linux/issues/7091)
- ⚠️ **j700** Arm SME matrix unit (M4 / A18 Pro and later): SME-off default verified on rtb-1 b06c27f1 (no sme/sme2/sve/sve2 in /proc/cpuinfo); opt-in SME+SME2 tracked in linux#6775. (https://github.com/aurora-silicon/linux/pull/6775)
- ⚠️ **j700** AV1 hardware decode (M3 / A18 Pro and later): 7.3.0-84: hardware decode bit-exact, 8 and 10 bit. Clips with film grain lose a quarter of their frames (45 of 60). A newer video driver (libva-v4l2_request#26, not packaged yet) shows all frames, but without the grain. (https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j700/20261222-neo-7.3.0-82.md)
- ⚠️ **j700** Bootloader keyboard: internal (U-Boot and GRUB): U-Boot 2026.07-aurora-src.20261217203151-g2b7cca5bb0c8 booted cleanly with MTP keyboard+touchpad handoff and 0 DART faults; interactive menu keypresses require hands-on. (https://github.com/aurora-silicon/u-boot/pull/119)
- ⚠️ **j700** Desktop frame pacing and hardware cursor (GNOME and KDE Wayland): Stub 27.2, internal 60 Hz GNOME: animation 59.70-59.84 Hz, pointer 59.84 Hz (1000 moves, 1 >1.5p), overview 59.96-59.99 Hz, app_open 59.99 Hz, glmark2-wayland 10397 FPS (0.096 ms, Apple A18 Pro G17P B1 Borealis); 0 DRM cursor planes (dcp@412e00000 iomfb-surfaces=[0], camera-indicator=[1]). Window drag, native KDE, and HW cursor pending. (https://github.com/aurora-silicon/linux/pull/5668)

## Versions

The table above is per model. A start counts only for the version it was made on ([all chips and variants](../Variants.md)):

| Mac | Version | Start |
|---|---|---|
| [MacBook Neo](../Boards/j700.md#versions-of-this-mac) `j700` | 6 CPU / 5 GPU cores, without Touch ID reader | ✅ [started (team, kernel `c0afbd055f33`)](https://github.com/aurora-silicon/aura/pull/983#issuecomment-7895574338) |
| [MacBook Neo](../Boards/j700.md#versions-of-this-mac) `j700` | 6 CPU / 5 GPU cores, with Touch ID reader | ✅ [started (ours, kernel `b06c27f1b913`)](../evidence/j700/20261218-b1-sweep-b06c27f1.md) |

✅ started · ⚠️ ran, start only partly shown · ❔ the model has started, but nobody recorded which version · ⬜ no start recorded, which doesn't mean it can't work.

