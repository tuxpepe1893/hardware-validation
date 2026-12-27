# J413 (MacBook Air 13-inch, M2, 2022, T8112) — External USB-C Display Visual Check

- **Date:** 2026-12-26
- **Board:** `j413` (MacBook Air 13-inch, M2, 2022, `T8112`)
- **Kernel:** `7.3.0-12-aurora` (`1ce5def3908e`, includes `linux#4716` Type-C HDR fix)
- **Bootloader:** Aura `1.0.0b23.2` (27.2 stub)

## Verified Results

- External HDMI monitor attached via USB-C on `card1-DP-2` alongside built-in `eDP-1` (`2560x1664@60 Hz`).
- `apple-dcp 271c00000.dcp` brought up `DP-2` at **`1920x1080@120 Hz`** (`sRGB`, `DSC=NO`, `VRR=NO`, `HPDMonitor: off -> on: isPlug:1`).
- Hands-on eyes-on visual check confirmed the picture on the external monitor is clean and properly exposed (no overexposed/washed-out HDR).
- DPMS off/on cycle on `DP-2` (`swaymsg output DP-2 dpms off` → `dpms on`) recovered cleanly (`card1-DP-2: connected`, active in Sway).
- PipeWire enumerated `DisplayPort USB-C DisplayPort Output [Apple USB-C DisplayPort] (Stereo)`.
