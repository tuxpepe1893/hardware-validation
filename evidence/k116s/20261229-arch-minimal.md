# K116s: Arch Linux ARM Minimal, hands-on results

- Mac: MacBook Pro 16-inch M5 Pro (OLED), `Mac17,12`, board `k116s`
- Date: 2026-12-29
- Install: Aurora Installer 0.2.0 Beta 4.1, Arch Linux ARM, Minimal, next to macOS
- Kernel: `7.4.0-aurora27` (`ec75a78e4884`, tag `dist-release-7.4.0-aurora27`)
- Aura: Stage 2 `1.0.0b23.2-2-gf9939cd4`
- OS firmware: 27.2. System firmware: not reported by the tool.
- No desktop installed. Default boot options and kernel.

## `aurora-diag suite`

61 pass, 3 warn, 14 skip, 3 fail, run before any hands-on test. Full output: [20261229-arch-minimal-suite.txt](20261229-arch-minimal-suite.txt). The rows that did not pass, or need an explanation:

| Check | Level | Output |
|---|---|---|
| `audio.speakerguardd_v2` | FAIL | speakerguardd-v2 is inactive while internal speaker hardware is present |
| `sensors.hwmon` | FAIL | out-of-range temperature (>=110 C): TNSz=1024.0 C. Summary row: 272 temp channels (peak 46.25 C), 2 fans |
| `cpu.pmu` | FAIL | no hardware CPU PMU under /sys/bus/event_source/devices |
| `boot.gpu_ready` | WARN | aurora-gpu-ready.service inactive, disabled (no desktop installed) |
| `camera.center-stage` | WARN | libaurora-camera-framing.so missing |
| `security.stub_fw` | WARN | os=27.2 sys=unknown |

`boot.oops`: 0 kernel oops/BUG/panic or WARNING traces. 0 failed units, taint=4.

- `cpu.pmu`: `t6050-k116s.dts` on `main` sets `&cpu_pmu` to `disabled` until it has been tried on this board.
- `input.touchscreen`: skipped as "no touchscreen hardware", but this Mac has one. The same file sets the `kiwi` node to `disabled`, because its GPIO functions are not described yet. The touchscreen therefore does not work on this kernel.
- `cpu.sme`: not in `/proc/cpuinfo`. The kernel hides SME by default on Apple chips without SVE ([linux#6008](https://github.com/aurora-silicon/linux/pull/6008)). Not tried with it switched on.

## Speakers

`aurora-speaker-upgrade --check` (silent, nothing switched on):

- identity: pass, k116s, AID50
- acquire: pass, tuning from macOS 26B8125
- compile: refused, "no protected playback row (loud step, thermal ramp) is on record for this speaker yet, so it stays muted"
- microphone: 3 microphones, 48000 Hz, compiled

No sound was played.

## Built-in display

- Picture clean, no flicker or odd colors seen.
- `brightnessctl` moves the backlight from 50 to 1000 of 1000, and the screen gets visibly brighter.
- Dimming back down: confirmed later with the brightness keys in Hyprland.
- Brightness keys send codes 224 and 225 but do nothing in the text console. They work in Hyprland, see below.

## Keyboard

`showkey` codes, all as expected:

- F1 to F12: 224, 225, 120, 217, 248, 591, 165, 164, 163, 113, 114, 115
- Fn + F1 to F12: 59 to 68, 87, 88
- Left Shift 42, right Shift 54, Fn 464, left Control 29, left Option 56, left Command 125, right Command 126, right Option 100

Trackpad: see Hyprland below.

## Restart and boot menu

- `sudo reboot` restarts and Linux starts by itself.
- The boot menu (Limine; an earlier version of this file said GRUB) is hidden by default. Esc on the built-in keyboard opens it, and Enter starts Linux.
- Arrow keys on the built-in keyboard: up, down, left and right move the cursor in the menu's editor (`e`). The menu has only one entry, so moving between entries could not be tried.
- `sudo poweroff` turns the Mac off. The MagSafe light goes off briefly while it powers off.
- Menu entry and arrow keys were tried after a full power off, Enter after a restart.

## Wi-Fi

- Downloaded 1.27 GB over Wi-Fi at about 19 MB/s. It finished, with no stall reported.
- Link: RX 960.8 Mbit/s, TX 720.6 Mbit/s, 80 MHz, HE-MCS 7, HE-NSS 2 (Wi-Fi 6).
- 6 GHz and Wi-Fi 7: not tested.

## Internal storage

- Copied the 1.27 GB file and compared both copies with `cmp`: identical.
- Throughput, TRIM and flush across sleep: not tested.

## Battery and MagSafe

- On the MagSafe charger: `Charging`, 88. Unplugged: `Discharging`. Plugged back in: `Charging`.
- MagSafe light: amber while charging, green while the charge limit held charging off at 94%, and amber again after the limit went back to 100. With the limit at 100 it turned green by itself at the end of charging; the battery then read 100%, `Charging`.
- Charge limit, tested later under Hyprland: with the battery at 94% and charging, `charge_control_end_threshold` was set to 80. Charging stopped: `Not charging` at 0 mA over 30 seconds, still on the charger. The start threshold moved to 75 by itself. The battery was above the limit already, so stopping at 80 on the way up, and holding it over a restart, were not tested.
- Unplugging MagSafe with the external display connected: both screens stayed on without flicker. The display (Dell AW2725DF) did not power the Mac; the battery discharged at about 0.6 A.
- USB-C charging: a USB-C charger was recognized at 20 V and 2.25 A, 45 W in the left port next to MagSafe (`tps6598x-source-psy-1-0c`, USB Power Delivery). The battery was full, so it read `Full` at 0 mA and the Mac ran from the charger. Charging a battery that is not full this way, the right port, and powering a phone from the Mac: not tested yet.
- The same charger in the other left port (`tps6598x-source-psy-1-0a`): also 20 V and 2.25 A, 45 W.

## Sleep

Charger connected, no desktop. Default sleep mode: `deep`. Output of the two timed runs: [s2idle](20261229-arch-minimal-sleep-s2idle.txt), [deep](20261229-arch-minimal-sleep-deep.txt).

- `aurora-diag suite sleep --sleep` (s2idle): woke by itself, all checks pass. Wi-Fi afterwards: 3 of 3 pings, 0% loss.
- `aurora-diag suite sleep --sleep --sleep-mode deep`: woke by itself, all checks pass. Wi-Fi afterwards: 3 of 3 pings, 0% loss.
- Lid closed for about 30 seconds, then opened: the screen came back by itself. `/sys/power/suspend_stats/success` read 3, so the lid did put it to sleep (deep, the default). Keyboard and Wi-Fi worked afterwards.
- Later, under Hyprland with AirPods connected and no external display: lid closed for 32 seconds (`PM: suspend entry (deep)` to `suspend exit`, 0 failures). On opening it, the screen came back by itself at 120 Hz, the keyboard and trackpad worked, and Wi-Fi was connected with no packet loss in a short ping.
- Sound after waking: the AirPods reconnected by themselves, and the left and right voice test at 10% was clear and on the correct sides. The headphone jack after waking: not tested yet.

## Keyboard backlight

- `brightnessctl -d '*kbd*' set 0%` turns it dark, `set 100%` makes it bright.
- Touching the trackpad turns the backlight back on.

## External display

One 2560x1440 monitor over USB-C, text console only, MagSafe connected.

- Picture on all three USB-C ports (right, and both left ones), next to the built-in screen (`eDP-1`). On the right port it is `card1-DP-3`.
- Unplugged and plugged back in on the right port: the picture comes back and the built-in screen keeps working.
- `modes` lists 2560x1440 three times.
- In the text console the last lines run off the bottom of the monitor. The built-in screen shows them. In Hyprland nothing is cut off, see below.
- HDMI, refresh rates and sound over the monitor: not tested yet.

## Headphone jack

PipeWire 1.6.12, wired headphones in the 3.5 mm jack, text console.

- Plug noticed: "External Headphones" is listed as its own output and is the default, apart from "MacBook Pro Speakers".
- `speaker-test -D pipewire -c 2 -t wav -l 1`: "Front Left" and "Front Right" heard, good sound at 10% volume. No side problem reported.
- Sometimes a very faint crackle, only right as playback starts. The same file played twice can have it once and not the other time, so it is not in the file. Possibly the output waking up; not confirmed.
- Headphones moved from the jack to a USB-C converter: sound switched to the converter by itself. Switching back to the speakers was not tested.

## Microphones

- Recorded speech with `pw-record` from the default source (`sgv2.mic.k116`, built-in microphones) and played it back over the jack: voice heard.
- The recording is quiet: 30% playback volume was comfortable, against 10% for the test voice.
- Recording level measured later under Hyprland, 5.5 seconds of normal speech at default settings: peak -22.8 dBFS, loudest 0.1 seconds -31.2 dBFS RMS. This matches the quiet recording above.
- That recording was made with the kernel's privacy indicator switched on, so the microphones do deliver sound with it.

## USB-C devices

- USB-C to 3.5 mm headphone converter ("KT USB Audio") in the left port next to MagSafe: found, and became the default output by itself.
- The test voice plays through it, and its volume control works.
- Storage drives, USB 3 speeds, the other two ports and both plug directions: not tested.

## Hyprland

Installed after everything above, from the Arch Linux ARM repository, with its default configuration. Version 0.57.2 (package `hyprland 0.57.2-6`), same kernel and Aura as above.

- `start-hyprland` starts the desktop from the text login. The terminal opens with Command + Q.
- Trackpad: two-finger scrolling works, and it feels good in use.
- Brightness keys work from lowest to highest, no flicker reported. The lowest setting is dim but not black; the default key binding tells `brightnessctl` not to go below 2 of 1000.
- `hyprctl monitors`: `eDP-1` at 3472x2266, 120 Hz, scale 2. Adaptive sync is reported as supported and is off. It also lists 60, 59.94, 50, 48 and 47.95 Hz at this resolution.
- Notch area: not kept clear by Hyprland's default setup. The 3472x2266 mode includes the 96-pixel camera strip (`apple,notch-height`), and `hyprctl monitors` reserves nothing for it.
  - The 125 reserved at the top (250 pixels at scale 2) belongs to Hyprland's "autogenerated config" warning, seen in a screenshot. While it shows, tiled windows start below the camera only because of it.
  - A full-screen window covers the whole panel from 0,0, so its top 96 pixels share the strip with the camera. The warning also covers the top of full-screen windows.
  - A screenshot cannot show the camera housing itself.
  - Changed afterwards: warning removed, and `reserved_area = { top = 48 }` set for `eDP-1` (96 pixels at scale 2). Hyprland then reserves exactly that strip and tiled windows start below the camera, confirmed by eye. Later lowered to 32, because the default 20-point window gap comes on top; window borders then start at 52, still below the 48-point strip.
- Two-finger click acts as a right click.
- Force Touch: pressing firmly gives a second click that can be felt. Unlike on macOS, the person feels both clicks again on release, where macOS gives one.
- Refresh rates: switched 120, 60, 59.94, 50, 48, 47.95 and back to 120 Hz, about 10 seconds each. `hyprctl monitors` showed the requested rate each time, with no kernel messages. No flicker, odd colors or black screen seen at any rate.

## Video, JPEG, ProRes and scaler

Run under Hyprland with `ffmpeg` and `v4l2-ctl`, on battery. Source: ffmpeg's `testsrc2` pattern, 1920x1080, 30 fps, 150 frames, no sound. Short synthetic clips only; no real footage, long playback, 4K or 10-bit H.264/HEVC/VP9.

| Block | Job | Result |
|---|---|---|
| Decoder (`avd`, through VA-API) | H.264, HEVC and VP9, 150 frames each | MD5 of all decoded frames is identical to software decoding, 0 decode errors |
| Encoder (`apple-ave`) | H.264 and HEVC at 8 Mbit/s | 150 of 150 frames, about 7 times real time. PSNR against the source: 44.9 dB and 45.9 dB |
| JPEG encoder | 150 frames | PSNR against the source: 42.1 dB |
| JPEG decoder | 1 frame | PSNR against software decoding: 77.0 dB |
| ProRes encoder | 150 frames, 4:2:2, Standard profile | PSNR against the source: 50.1 dB |
| ProRes decoder | the same 150 frames | PSNR against software decoding: 83.4 dB |
| Scaler | 1 frame, NV12, 1920x1080 to 1280x720 | Picture correct. PSNR against ffmpeg's software scaler, which filters differently: 41.3 dB |

AV1, tested later the same way with a clip made by `libaom-av1` (1920x1080, 150 frames, 8-bit): the hardware decoder's output through VA-API has the same MD5 as software decoding, 0 decode errors. 10-bit and film grain were not tested.

## Power modes

`powerprofilesctl` switches to power-saver, performance and back to balanced, and reads back the mode set each time. The effect on speed or power draw was not measured.

## Adaptive sync on the built-in display

- Hyprland's `misc.vrr = 1`, then a silent full-screen clip for 40 seconds: dark background with a moving bar at 24, 40, 60 and 120 fps, then uneven frame times.
- `hyprctl monitors` showed `vrr: true` throughout and `false` after switching it off. No kernel messages. The panel's real refresh rate was not measured.
- No flicker or brightness pulsing noticed, and nothing flashed or went black when the clip opened or closed.

## Camera

- `/dev/video0` (`apple-isp`), 1920x1080 NV12 at a requested 30 fps, 15 seconds through `ffmpeg`. The capture finished with no errors in the kernel log. Dropped frames were not counted.
- One still from it was checked: right way up, natural colors, face well exposed in indoor light. A lamp in the frame was blown out, and fine detail was a little soft. The still was deleted.
- Privacy indicator: none seen while the camera was recording, under Hyprland with default settings.
  - The PROLED MacBook Pros (K114/K116) have no camera light; the indicator is drawn on the screen ([linux#5295](https://github.com/aurora-silicon/linux/pull/5295)).
  - The kernel's own indicator is off by default here: `capture_privacy: mode 0 (off: desktops show their own indicator)`. `capture_privacy_indicator` reads `none` for both `card1-eDP-1` and `video0` (read after the capture).
  - Hyprland's default setup showed no indicator of its own, so nothing on the Mac showed that the camera was on.
  - With the kernel's indicator switched on (`capture_privacy` mode raised to 1 at runtime, style `auto`): a green outline appeared around the camera housing while the camera ran. 450 frames in 15 seconds, 30 fps, no kernel errors. Both `capture_privacy_indicator` files read `kernel`, and `uncovered` stayed 0.
  - The outline went away when the camera stopped.
  - With the style set to `dot`: a green dot to the right of the camera housing while the camera ran (360 frames in 12 seconds, 30 fps), and a red dot while the built-in microphones were recording. Each went away when its recording stopped. No kernel errors, `uncovered` stayed 0.
  - Not tried: camera and microphones together, a restart with the setting made permanent, and GNOME.
- Center Stage and full-resolution modes: not tested.

## Touch ID

- `sudo fprintd-enroll` with the right index finger: 6 stages passed, then `enroll-completed`.
- `fprintd-verify`, run as the normal user: `verify-match` with the enrolled finger, `verify-no-match` with a different finger.
- `fprintd-enroll` without `sudo` was refused with `PermissionDenied`. It needs a password, and this Hyprland setup has no polkit agent to ask for it. Not a sensor fault.
- `sudo`, as set up by Aurora: the enrolled finger is accepted without a password. A different finger is refused three times, then it asks for the password.
- `fprintd-enroll` gives no hint to move the finger between touches, so it is easy to enroll only the middle of the fingertip.
- After deep sleep under Hyprland: `fprintd-verify` still gives `verify-match` with the enrolled finger.
- Unlocking the screen and login: not tested yet.

## Light and motion sensors

Read from `/sys/bus/iio` under Hyprland:

- Light sensor: about 366 lux in the room, down to 29 lux with a hand over the camera area, and back above 350 lux when uncovered.
- `aurora-display-light` was running. The backlight stayed at 311 while the sensor was covered, then slid down to 287 over the seconds after it was uncovered. Automatic brightness was not tested further.
- Accelerometer and gyroscope, while tilting the Mac left, right, forward and back: all three axes of both followed. Accelerometer X -4.0 to 4.8, Y -11.8 to -4.6, Z -7.8 to 8.0 m/s². Gyroscope X -4.0 to 3.0, Y -1.0 to 1.3, Z -2.0 to 1.0 rad/s.
- Lid angle: `aurora-diag status` lists none. The lid switch works, see Sleep.

## Processor and graphics under load

Under Hyprland, on the MagSafe charger, balanced power mode, fans on automatic. Temperatures leave out the faulty `TNSz` reading. The test was set to stop at 105 C.

- One busy core in each cluster: cpu0 and cpu6 reached 4.38 GHz, cpu12 reached 4.608 GHz. Each is the maximum that `cpufreq` lists.
- All 18 cores (`openssl speed`, AES-256-GCM):

| Time | Hottest sensor | SoC die | Fans (rpm) | Clocks (GHz) | Total system power |
|---|---|---|---|---|---|
| start | 71.8 C | 63.1 C | 0, 0 | 4.38, 4.38, 4.61 | 18 W |
| 5 s | 90.6 C | 87.3 C | 0, 0 | 4.38, 4.38, 4.61 | 99 W |
| 9 s | 99.1 C | 98.1 C | 0, 0 | 4.38, 4.38, 4.61 | 110 W |
| 13 s | 103.6 C | 102.0 C | 5979, 6369 | 4.31, 4.31, 4.51 | 112 W |
| under 24 s | 106.4 C (`TVDP`) | not logged | not logged | not logged | stopped by the test |

- The fans still read 0 at 98 C on the die, although the `macsmc_fans` thermal zone lists trip points from 65 to 92 C. The kernel then logged `fan guard: guard temperature reached, every fan at its maximum until below 90000 mC`, and released it at 72 C. Longer full load was not tested.
- Heard: silent, then suddenly very loud ("a jet engine").
- Settings read afterwards: `macsmc_fans` is enabled with the `step_wise` governor and ten fan steps, one per trip point from 65 to 92 C.
- Second all-core run, logged about twice a second from a cool start (46 C) with the fans stopped. It was cut off after 7.3 seconds, at 98 C on the hottest sensor:

| Time | Hottest sensor | SoC die | `macsmc_fans` zone | Fan 1 target (rpm) | Fan 1, fan 2 (rpm) |
|---|---|---|---|---|---|
| 1.9 s | 80.0 C | 64.8 C | 52.4 C | 0 | 0, 0 |
| 3.4 s | 87.6 C | 80.0 C | 67.4 C | 0 | 0, 0 |
| 5.3 s | 94.3 C | 91.4 C | 84.1 C | 1350 | 0, 0 |
| 7.3 s, load stopped | 98.0 C | 96.2 C | 96.2 C | 3025 | 0, 0 |
| 9.2 s | 81.7 C | 81.7 C | 81.7 C | 5191 | 0, 0 |
| 10.2 s | 65.9 C | 65.9 C | 65.9 C | 5118 | 1515, 1513 |
| 11.2 s | 59.5 C | 59.5 C | 59.5 C | 4858 | 5152, 5947 |

- So the fan control works, but slower than the chip heats up. The zone temperature trails the die by up to about 15 C, the first fan request came about 2 seconds after the zone passed 65 C, and the fans read 0 for about another 5 seconds after that. The fan guard was not triggered in this run.
- Afterwards the fans slowed down step by step. Still not tested: load lasting minutes, and load starting with the fans already turning.
- Possibly related: [linux#8029](https://github.com/aurora-silicon/linux/pull/8029) (open draft) compares the kernel and firmware fan curves on the K114s, with peaks of 105 C under full load both ways.
- After the load stopped, the die was back at about 50 C within about a minute, and the fans slowed down by themselves.
- GPU (`ffmpeg` with `nlmeans_vulkan` on "Apple M5 Pro (G17S B1)", 18 seconds): 99% busy at 1620 MHz, falling to 1470 MHz by the end. 660 frames without errors, up to 67.5 C, about 52 W total system power, fans at 0. No GPU errors in the kernel log. The picture was not checked, and no 3D program was run.

## Bluetooth

- AirPods Pro 3: found by a 12-second scan, paired and connected with `bluetoothctl` at the first try. They became the default sound output and microphone in PipeWire by themselves.
- Playback at 10% volume over A2DP with the AAC codec: "Front Left" heard in the left ear and "Front Right" in the right, at the loudness expected for 10%. No problem reported. A few seconds only.
- After deep sleep they reconnected by themselves and played correctly, see Sleep.
- Their microphone, longer playback, range, and reconnecting after a restart: not tested yet.

## External display in Hyprland

Under Hyprland 0.57.2: a Dell AW2725DF over USB-C (`DP-3`), MagSafe connected.

- Hot-plugged: the picture appears by itself at 2560x1440 and 239.97 Hz, scale 1. The built-in screen stays on at 120 Hz. Nothing is cut off at the edges.
- **The pointer is invisible on the external display with Hyprland's default setting.** It does move there, but nothing is drawn. It is visible on the built-in screen.
  - Default: `cursor.no_hardware_cursors = 2` (auto), and `hyprctl monitors` shows `hardwareCursorsInUse: true` for both screens. The log shows the cursor buffers being imported without an error, and no cursor message in the kernel log.
  - With `cursor.no_hardware_cursors = 1`, so that Hyprland draws the pointer into the picture: visible and smooth on both screens, no flicker or trails.
  - Cause: the display driver offers one cursor plane, and only the built-in screen can use it (plane 41, `possible_crtcs` 0x1). The other four outputs have a primary and an overlay plane each. Same as [linux#9053](https://github.com/aurora-silicon/linux/issues/9053) on the J813, where a newer Aquamarine package (0.16.0-2.4) made Hyprland fall back to a drawn pointer. This Mac has Aquamarine 0.16.0-2.
- Refresh rates: 143.91, 120 and 59.95 Hz, about 8 seconds each, then back to 239.97 Hz. `hyprctl monitors` showed the requested rate each time. Clean picture at every rate. A white flash, then black for a moment, at the switches.
- Unplugged with terminal windows open on it: they moved to the built-in screen, on another workspace. Plugged back in: the picture and those windows returned to the external display.
- The external display's DCP logs `IOMFB updateFrequencies EDT ERROR: getClockFrequency(0) (0) < videoClock ...! Giving up on frequencies` when it is plugged in and at each rate change (`videoClock` 528375008 at 239.97 Hz). The picture was fine.
- Adaptive sync, HDR and sound on this display: not tested yet.
