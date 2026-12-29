# J704 (Apple MacBook Pro 14" M5, T8142) — capture-privacy-overlay on 28 December 2026

system firmware: 27.2

**Working** (core matrix). Kernel `capture_privacy` on `7.3.0-1-100-ARCH` + Aura `1.0.0b23.2`. Session is TTY (no graphical compositor) — DPMS-off revoke leg not exercised.

## Results

| Check | Result |
|---|---|
| Baseline params | `mode=0 camera=auto style=auto panel_off=revoke uncovered=0 position=0,0`; all indicators `none` |
| After `mode=1 camera=on` | `card1-eDP-1`, `video0` (apple-isp), `pcmC0D0c` → `capture_privacy_indicator=kernel` |
| Ratchets | `mode=0` write refused, `camera=auto` write refused (rc=1) — values stay `1`/`on` until reboot |
| Mic only (`arecord -D hw:0,0 -f FLOAT_LE -c 3 -r 48000`) | `capture_indicator = mic 1505 25 14 14 dot` |
| Camera only (`v4l2-ctl -d /dev/video0 --stream-mmap`, ~29.85 fps) | `capture_indicator = camera 1505 25 14 14 dot` |
| Mic + camera simultaneous | `capture_indicator = both 1505 25 14 14 dot` |
| Idle after release | `off 0 0 0 0 none` |

Notes: j704 exposes a single capture PCM (`pcmC0D0c`, hpai 3ch FLOAT_LE 48 kHz) — no `pcmC0D1c` unlike j313. Indicator position/size `1505 25 14 14` differs from j313's bar style (`1120 0 320 32 bar`) — `style=auto` picked `dot` on this panel. DPMS-off revocation untested (no Wayland/X session on this boot; `panel_off=revoke` is set).
