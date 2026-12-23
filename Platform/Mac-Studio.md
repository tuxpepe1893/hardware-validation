# Mac Studio

[Back to the board](../README.md) · [All features](../Features.md)

Target pin (27.2 stable gate — pending kernel pin lock): kernel `TBD` · Aura [`v1.0.0b21.1`](https://github.com/aurora-silicon/aura/releases/tag/v1.0.0b21.1) · firmware `27.2` ([`pin.yml`](../pin.yml))

✅ working on target pin · ✅⏳ stale working (older/other kernel or Aura) · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

| Feature | Mac Studio M1 Max<br>`j375c` T6001 | Mac Studio M1 Ultra<br>`j375d` T6002 | Mac Studio M2 Max<br>`j475c` T6021 | Mac Studio M2 Ultra<br>`j475d` T6022 | Mac Studio M3 Ultra<br>`j575d` T6032 | Mac Studio M4 Max<br>`j575c` T6041 | Mac Studio M5 Max<br>`j775c` T6050 | Mac Studio M5 Ultra<br>`j775d` T6050 |
|---|---|---|---|---|---|---|---|---|
| Boot to desktop (default cmdline) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/4361#issuecomment-7425973448) | [⚠️](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| On the 27.2 stub (stub + system firmware upgraded) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/2866) |
| External display (USB-C/TB/HDMI) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/3682#issuecomment-7326725139) | [⚠️](https://github.com/aurora-silicon/aura/pull/471#issuecomment-7454668147) |
| Multiple external displays at Apple's maximum count (2 / 3 / 4 / 5 / 8 at once) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| HDMI port: native output (mode set, hot-plug) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/3682#issuecomment-7326725139) | ⬜ |
| HDMI 8K 60 Hz / 4K 240 Hz / VRR (48 Gbps HDMI 2.1) | ➖ | ➖ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Audio over HDMI / DisplayPort (incl. multichannel) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| HDCP 2.2 on external outputs (DRM Content Protection reaches Enabled; Type 1 where the sink supports it) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| GPU full clocks + GL/Vulkan | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/4366) | [✅⏳](https://github.com/aurora-silicon/linux/pull/2866) |
| GPU hardware ray tracing + mesh shading (Vulkan ray query / mesh shader) | ➖ | ➖ | ➖ | ➖ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/4366) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| GPU Neural Accelerators (per-core matrix units, compute) | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| Speakers (speakerguardd v2) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Headphone jack | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/3848) | [⚠️](https://github.com/aurora-silicon/linux/pull/2890) |
| High-impedance headphones (auto 1.25 / 3 V RMS output) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Wi-Fi | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/linux/pull/2884) |
| Wi-Fi 6 GHz band (Wi-Fi 6E / 7) | ➖ | ➖ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/2884) |
| Wi-Fi 7 (320 MHz, MLO) on Apple N1 | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ⬜ | ⬜ |
| Bluetooth | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| Thread radio (802.15.4) on Apple N1 | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | ⬜ | ⬜ |
| Keyboard, trackpad, Force Touch | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Touch ID on an external Magic Keyboard with Touch ID | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Secure Enclave: mailbox, secure storage, TRNG | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261207-sep-nfc.log) |
| Secure boot chain: signed Stage 2 + UEFI Secure Boot + signed UKI + lockdown (unsigned or tampered pieces refused) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Device Security reporting in GNOME Settings (individual fwupd checks) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Remote boot attestation on saved Linux (monitor TPM, SEP keys, measured log and verified quote) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| SMC: sensors/thermals, fans, AC adapter, lid + power button, RTC wake | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| USB-C power delivery: charge from any USB-C port, fast charge, power to devices | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [⚠️](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| Power profiles (low power / balanced / performance, macOS-like budgets) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/4374#issuecomment-7431026628) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261207-power-profiles.log) |
| CPU frequency scaling (all clusters reach max, idle down) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/3853#issuecomment-7330907744) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| CPU idle states (deep idle, residency) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| CPU performance counters (perf on every core type) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| Arm SME matrix unit (M4 / A18 Pro and later) | ➖ | ➖ | ➖ | ➖ | ➖ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| Memory tagging (EMTE / Memory Integrity Enforcement, M5 and later) | ➖ | ➖ | ➖ | ➖ | ➖ | ➖ | [✅⏳](https://github.com/aurora-silicon/linux/pull/4361#issuecomment-7425973448) | ⬜ |
| Sleep (s2idle) + wake | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/4361#issuecomment-7425973448) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-batch1.log) |
| Deep sleep (SoC off) + wake | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Reboot, power off, watchdog | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/linux/pull/3029) |
| Boot NVRAM: set startup disk, reboot to macOS / recovery | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/linux/pull/3099) |
| Internal NVMe storage (ANS): throughput, TRIM, flush across sleep | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| Neural Engine | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/4361#issuecomment-7425973448) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-ane.log) |
| Video decode (AVD: H.264/HEVC/VP9; AV1 on its own row) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/3832) | [✅⏳](https://github.com/aurora-silicon/linux/pull/2278#issuecomment-7084262551) |
| AV1 hardware decode (M3 / A18 Pro and later) | ➖ | ➖ | ➖ | ➖ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/linux/pull/2278#issuecomment-7084262551) |
| Video encode (AVE: H.264/HEVC) + MCTF pre-filter | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/3837) | [✅⏳](https://github.com/aurora-silicon/linux/pull/2882) |
| JPEG encode + decode (hardware) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/3832) | [⚠️](https://github.com/aurora-silicon/linux/pull/2278#issuecomment-7084262551) |
| ProRes encode + decode (hardware) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/3832) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-batch1.log) |
| Hardware scaler / colour converter (M2M) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/4376) | [✅⏳](https://github.com/aurora-silicon/linux/pull/4732#issuecomment-7454667600) |
| USB-C data, USB4/Thunderbolt | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/4267) | [⚠️](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| Thunderbolt / USB4 peer-to-peer networking (thunderbolt-net) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Thunderbolt / USB4 PCIe tunnelling (docks, NVMe enclosures) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| External GPU acceleration over Thunderbolt / USB4 (every Mac with Thunderbolt) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Thunderbolt/USB4 tunnelled displays (DP over TB docks / eGPU passthrough) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Thunderbolt 5 (80 Gb/s, 120 Gb/s Bandwidth Boost) | ➖ | ➖ | ➖ | ➖ | ⬜ | ⬜ | ⬜ | ⬜ |
| USB-A ports | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| HDMI-CEC (/dev/cec0) | ➖ | ➖ | ➖ | ➖ | ⬜ | ⬜ | ⬜ | ⬜ |
| SDXC card reader | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Wired Ethernet (1 / 2.5 / 10 GbE) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/aura/pull/361#issuecomment-7454667871) |
| Wake on LAN / WLAN (magic packet over Ethernet, or Wi-Fi on Macs without Ethernet) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261207-wol.log) |
| Hardware AES crypto engine (apple-aes) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/linux/pull/4440#issuecomment-7462086220) |
| NFC (Stockholm, Apple Pay controller on SPMI) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261207-sep-nfc.log) |
| CPU identification (CPU-X, the Linux CPU-Z): cores, clusters, max clocks | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775c/20261204-checks.log) | [✅⏳](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log) |
| Geekbench 6 CPU (single / multi) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://browser.geekbench.com/v6/cpu/19558526) | [✅⏳](https://browser.geekbench.com/v6/cpu/19567436) |
| Geekbench 6 GPU (Vulkan + OpenCL) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | [✅⏳](https://browser.geekbench.com/v6/compute/7003351) | [✅⏳](https://browser.geekbench.com/v6/compute/7007710) |
| Bootloader keyboard: USB (U-Boot and GRUB, direct and via dock) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |
| Desktop frame pacing and hardware cursor (GNOME and KDE Wayland) | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |

0 of 455 applicable cells working on target pin (65 stale working, 0 not applicable).

## Not working / partial

- ⚠️ **j775d** Boot to desktop (default cmdline): 27.2 sys / 27.2 stub: boots headless ALARM to SSH with 0 failed units and 0 oops; current main still needs PR #3989 (disabled ps_auss) and arm64.nomte, and no monitor is attached for desktop verification (https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log)
- ⚠️ **j775d** External display (USB-C/TB/HDMI): Exact Stage 2 author trial on a headless J775D. dcpext0 handed off outside usable RAM and Linux apple-dcp initialized it without display or memory errors. This row covers handoff and probe. (https://github.com/aurora-silicon/aura/pull/471#issuecomment-7454668147)
- ⚠️ **j775d** Headphone jack: 27.2 stub: AppleJ775D sound card registers via AOP RTKit mailbox with Headphone Jack and Headset Mic Jack controls (0 AOP errors); physical plug detect and playback untested (headless lab) (https://github.com/aurora-silicon/linux/pull/2890)
- ⚠️ **j775d** USB-C power delivery: charge from any USB-C port, fast charge, power to devices: 27.2 sys / 27.2 stub: 5 SN201202x/TPS6598x Type-C controllers (/sys/class/typec/port0..4 + source_psy hwmon) active with partner detection on port0 and port2; PD power sourcing under load untested (https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log)
- ⚠️ **j775d** JPEG encode + decode (hardware): 27.0/27.2 stub: hardware JPEG encode verified on both engines (/dev/video10, /dev/video13, HWREV 0x110010, byte-identical output matching libjpeg-turbo PSNR); hardware JPEG decode untested (https://github.com/aurora-silicon/linux/pull/2278#issuecomment-7084262551)
- ⚠️ **j775d** USB-C data, USB4/Thunderbolt: 27.2 sys / 27.2 stub: USB-C xHCI controllers (usb3/usb4) active with live USB-C device enumeration; USB4/Thunderbolt peripherals untested in lab (https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j775d/20261206-checks.log)

## Versions

The table above is per model. A start counts only for the version it was made on ([all chips and variants](../Variants.md)):

| Mac | Version | Start |
|---|---|---|
| [Mac Studio (M1 Max, 2022)](../Boards/j375c.md#versions-of-this-mac) `j375c` | 10 CPU / 24 GPU cores | ❔ the model has started, this version wasn't recorded |
| [Mac Studio (M1 Max, 2022)](../Boards/j375c.md#versions-of-this-mac) `j375c` | 10 CPU / 32 GPU cores | ❔ the model has started, this version wasn't recorded |
| [Mac Studio (M1 Ultra, 2022)](../Boards/j375d.md#versions-of-this-mac) `j375d` | 20 CPU / 48 GPU cores | ⬜ no start recorded |
| [Mac Studio (M1 Ultra, 2022)](../Boards/j375d.md#versions-of-this-mac) `j375d` | 20 CPU / 64 GPU cores | ⬜ no start recorded |
| [Mac Studio (M2 Max, 2023)](../Boards/j475c.md#versions-of-this-mac) `j475c` | 12 CPU / 30 GPU cores | ❔ the model has started, this version wasn't recorded |
| [Mac Studio (M2 Max, 2023)](../Boards/j475c.md#versions-of-this-mac) `j475c` | 12 CPU / 38 GPU cores | ❔ the model has started, this version wasn't recorded |
| [Mac Studio (M2 Ultra, 2023)](../Boards/j475d.md#versions-of-this-mac) `j475d` | 24 CPU / 60 GPU cores | ❔ the model has started, this version wasn't recorded |
| [Mac Studio (M2 Ultra, 2023)](../Boards/j475d.md#versions-of-this-mac) `j475d` | 24 CPU / 76 GPU cores | ❔ the model has started, this version wasn't recorded |
| [Mac Studio (M3 Ultra, 2025)](../Boards/j575d.md#versions-of-this-mac) `j575d` | 28 CPU / 60 GPU cores | ⬜ no start recorded |
| [Mac Studio (M3 Ultra, 2025)](../Boards/j575d.md#versions-of-this-mac) `j575d` | 32 CPU / 80 GPU cores | ⬜ no start recorded |
| [Mac Studio (M4 Max, 2025)](../Boards/j575c.md#versions-of-this-mac) `j575c` | 14 CPU / 32 GPU cores | ❔ the model has started, this version wasn't recorded |
| [Mac Studio (M4 Max, 2025)](../Boards/j575c.md#versions-of-this-mac) `j575c` | 16 CPU / 40 GPU cores | ❔ the model has started, this version wasn't recorded |
| [Mac Studio (M5 Max, 2026)](../Boards/j775c.md#versions-of-this-mac) `j775c` | 18 CPU / 32 GPU cores | ❔ the model has started, this version wasn't recorded |
| [Mac Studio (M5 Max, 2026)](../Boards/j775c.md#versions-of-this-mac) `j775c` | 18 CPU / 40 GPU cores | ✅ [started (outside tester)](https://github.com/aurora-silicon/mesa/pull/1279) |
| [Mac Studio (M5 Ultra, 2026)](../Boards/j775d.md#versions-of-this-mac) `j775d` | 30 CPU / 64 GPU cores | ⚠️ [ran, start only partly shown (outside tester, kernel `bcbb6346cc04`)](../evidence/j775d/20261206-checks.log) |
| [Mac Studio (M5 Ultra, 2026)](../Boards/j775d.md#versions-of-this-mac) `j775d` | 36 CPU / 80 GPU cores | ⚠️ [ran, start only partly shown (outside tester)](https://github.com/aurora-silicon/linux/pull/4952) |

✅ started · ⚠️ ran, start only partly shown · ❔ the model has started, but nobody recorded which version · ⬜ no start recorded, which doesn't mean it can't work.

