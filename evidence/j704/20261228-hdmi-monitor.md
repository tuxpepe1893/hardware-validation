# J704 (Apple MacBook Pro 14" M5, T8142) — HDMI external display probe on 28 December 2026

system firmware: 27.2

Kernel `7.3.0-1-100-ARCH` + Aura `1.0.0b23.2`, apple-drm (DCP). Session is TTY — connector/mode enumeration only, no modeset performed.

## Connector state

- `card1-HDMI-A-1`: **connected**, 31 modes exposed, preferred `1920x1080@100.05`
- `card1-DP-1/2/3`: disconnected (USB-C DP outputs idle)
- `card1-eDP-1`: connected (internal)

## Monitor EDID summary

- Native 1920x1080@60; DTDs additionally offer 1080p@75 and **1080p@100** (all exposed by the driver — max TMDS clock 230 MHz, HDMI 2.0-class link)
- No 4K/8K modes, no VRR/Adaptive-Sync block → this monitor **cannot exercise `hdmi-hfr`** (needs 4K240/8K60/VRR-class modes per the feature definition)
- `ext-display-max` needs multiple simultaneous externals — one monitor only shows the topology works (eDP-1 + HDMI-A-1 both connected)

## Conclusion

`hdmi-out` re-verified on the current build (connector live, full mode list incl. 100 Hz). `hdmi-hfr` and `ext-display-max` remain untested — they need a high-refresh/4K monitor and/or a second/third display respectively.
