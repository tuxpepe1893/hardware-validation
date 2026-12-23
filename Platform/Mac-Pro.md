# Mac Pro

[Back to the board](../README.md) · [All features](../Features.md)

Target pin (27.2 stable gate — pending kernel pin lock): kernel `TBD` · Aura [`v1.0.0b21.1`](https://github.com/aurora-silicon/aura/releases/tag/v1.0.0b21.1) · firmware `27.2` ([`pin.yml`](../pin.yml))

✅ working on target pin · ✅⏳ stale working (older/other kernel or Aura) · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

| Feature | Mac Pro M2 Ultra<br>`j180d` T6022 |
|---|---|
| Boot to desktop (default cmdline) | ⬜ |
| On the 27.2 stub (stub + system firmware upgraded) | ⬜ |
| External display (USB-C/TB/HDMI) | ⬜ |
| Multiple external displays at Apple's maximum count (2 / 3 / 4 / 5 / 8 at once) | ⬜ |
| HDMI port: native output (mode set, hot-plug) | ⬜ |
| HDMI 8K 60 Hz / 4K 240 Hz / VRR (48 Gbps HDMI 2.1) | ⬜ |
| Audio over HDMI / DisplayPort (incl. multichannel) | ⬜ |
| HDCP 2.2 on external outputs (DRM Content Protection reaches Enabled; Type 1 where the sink supports it) | ⬜ |
| GPU full clocks + GL/Vulkan | ⬜ |
| Speakers (speakerguardd v2) | ⬜ |
| Headphone jack | ⬜ |
| High-impedance headphones (auto 1.25 / 3 V RMS output) | ⬜ |
| Wi-Fi | ⬜ |
| Wi-Fi 6 GHz band (Wi-Fi 6E / 7) | ⬜ |
| Bluetooth | ⬜ |
| Keyboard, trackpad, Force Touch | ⬜ |
| Touch ID on an external Magic Keyboard with Touch ID | ⬜ |
| Secure Enclave: mailbox, secure storage, TRNG | ⬜ |
| Secure boot chain: signed Stage 2 + UEFI Secure Boot + signed UKI + lockdown (unsigned or tampered pieces refused) | ⬜ |
| Device Security reporting in GNOME Settings (individual fwupd checks) | ⬜ |
| Remote boot attestation on saved Linux (monitor TPM, SEP keys, measured log and verified quote) | ⬜ |
| SMC: sensors/thermals, fans, AC adapter, lid + power button, RTC wake | ⬜ |
| USB-C power delivery: charge from any USB-C port, fast charge, power to devices | ⬜ |
| Power profiles (low power / balanced / performance, macOS-like budgets) | ⬜ |
| CPU frequency scaling (all clusters reach max, idle down) | ⬜ |
| CPU idle states (deep idle, residency) | ⬜ |
| CPU performance counters (perf on every core type) | ⬜ |
| Sleep (s2idle) + wake | ⬜ |
| Deep sleep (SoC off) + wake | ⬜ |
| Reboot, power off, watchdog | ⬜ |
| Boot NVRAM: set startup disk, reboot to macOS / recovery | ⬜ |
| Internal NVMe storage (ANS): throughput, TRIM, flush across sleep | ⬜ |
| Neural Engine | ⬜ |
| Video decode (AVD: H.264/HEVC/VP9; AV1 on its own row) | ⬜ |
| Video encode (AVE: H.264/HEVC) + MCTF pre-filter | ⬜ |
| JPEG encode + decode (hardware) | ⬜ |
| ProRes encode + decode (hardware) | ⬜ |
| Hardware scaler / colour converter (M2M) | ⬜ |
| USB-C data, USB4/Thunderbolt | ⬜ |
| Thunderbolt / USB4 peer-to-peer networking (thunderbolt-net) | ⬜ |
| Thunderbolt / USB4 PCIe tunnelling (docks, NVMe enclosures) | ⬜ |
| External GPU acceleration over Thunderbolt / USB4 (every Mac with Thunderbolt) | ⬜ |
| Thunderbolt/USB4 tunnelled displays (DP over TB docks / eGPU passthrough) | ⬜ |
| USB-A ports | ⬜ |
| Wired Ethernet (1 / 2.5 / 10 GbE) | ⬜ |
| Wake on LAN / WLAN (magic packet over Ethernet, or Wi-Fi on Macs without Ethernet) | ⬜ |
| Mac Pro PCIe Gen 4 slots (third-party cards) | ⬜ |
| Mac Pro internal SATA ports | ⬜ |
| Hardware AES crypto engine (apple-aes) | ⬜ |
| NFC (Stockholm, Apple Pay controller on SPMI) | ⬜ |
| CPU identification (CPU-X, the Linux CPU-Z): cores, clusters, max clocks | ⬜ |
| Geekbench 6 CPU (single / multi) | ⬜ |
| Geekbench 6 GPU (Vulkan + OpenCL) | ⬜ |
| Bootloader keyboard: USB (U-Boot and GRUB, direct and via dock) | ⬜ |
| Desktop frame pacing and hardware cursor (GNOME and KDE Wayland) | ⬜ |

0 of 55 applicable cells working on target pin (0 stale working, 0 not applicable).

## Versions

The table above is per model. A start counts only for the version it was made on ([all chips and variants](../Variants.md)):

| Mac | Version | Start |
|---|---|---|
| [Mac Pro (M2 Ultra, 2023)](../Boards/j180d.md#versions-of-this-mac) `j180d` | 24 CPU / 60 GPU cores | ⬜ no start recorded |
| [Mac Pro (M2 Ultra, 2023)](../Boards/j180d.md#versions-of-this-mac) `j180d` | 24 CPU / 76 GPU cores | ⬜ no start recorded |

✅ started · ⚠️ ran, start only partly shown · ❔ the model has started, but nobody recorded which version · ⬜ no start recorded, which doesn't mean it can't work.

