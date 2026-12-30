# K116s: restart into macOS once, and back

29 December 2026, MacBook Pro 16-inch M5 Pro (`Mac17,12`), Arch Linux ARM Minimal with Hyprland 0.57.2.

- Kernel `7.4.0-aurora27` (`ec75a78e4884`), Stage 2 `1.0.0b23.2-2-gf9939cd4`, OS firmware 27.2
- `aurora-bless` 0.4.4.aurora7-10, macOS 27.3.1 (`26C91`)

Aurora was the normal startup disk before the test and was not changed. The keyboard and power button were left alone during both restarts.

| Time | Step | Result |
|---|---|---|
| 21:30 | `aurora-bless --next --set-boot-macos` in Aurora, then a restart | macOS started by itself, without the startup options |
| 21:30 to 21:43 | In macOS | `boot-volume` still pointed to the Aurora volume |
| 21:43 | Apple menu > Restart in macOS | Aurora started by itself, without the startup options |

So the choice for one start was used once, and the normal startup disk stayed as it was.

Not tested: changing the normal startup disk, and starting Recovery from Linux.
