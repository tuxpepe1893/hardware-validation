# K116s: headphone jack plugging and unplugging

29 December 2026, MacBook Pro 16-inch M5 Pro (`Mac17,12`), Arch Linux ARM Minimal with Hyprland 0.57.2, PipeWire.

- Kernel `7.4.0-aurora27` (`ec75a78e4884`), Stage 2 `1.0.0b23.2-2-gf9939cd4`, OS firmware 27.2
- Wired headphones in the 3.5 mm jack, AirPods connected over Bluetooth. A silent stream ran the whole time to show where sound goes

| Step | `Headphone Jack` | Default output | The running stream |
|---|---|---|---|
| Start | off | Bluetooth | Bluetooth |
| Plugged in, twice | on | headphone jack | moved to the jack at once |
| Unplugged, twice | off | Bluetooth | moved back within 0.2 s and kept running |

- The headphones were not detected as a headset (`Headset Mic Jack` stayed off).
- Falling back to the built-in speakers was not tested, because Bluetooth was connected.
- The sound itself was checked [earlier](20261229-arch-minimal.md#headphone-jack).
