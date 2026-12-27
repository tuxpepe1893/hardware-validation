# J614s NixOS receipt: sleep, benchmarks, NVMe, CPU, 2026-12-26 and 2026-12-27

MacBook Pro 14" M4 Pro (`j614s`, 12-core CPU / 16-core GPU, 48 GB).
Sanitized: addresses, serials, network names and local paths are left out.

## Identity

| Item | Value |
| --- | --- |
| System | NixOS 27.05, KDE Plasma on Wayland |
| Kernel | `7.3.0-1ce5def3908e` = linux `1ce5def3908e`, built 2026-12-24 |
| Aura | stage 1 `1.0.0b23`, stage 2 `1.0.0b23.2` |
| Firmware | os-fw stub 27.2, U-Boot 2026.07 |
| CPU | Apple M4 Pro, 12 CPUs online: 8 P cores (1260-4512 MHz), 4 E cores (1020-2592 MHz) |
| GPU | Apple G16S B1, 16 cores (kernel GPU core mask has 16 bits set, OpenCL reports 16 compute units) |
| RAM / SSD | 48 GB, Apple SSD AP0512Z (512 GB) |
| Mesa | `27.0.0-devel (git-6e98bc6c87)`: OpenGL 4.6 and GLES 3.2 accelerated, Vulkan 1.4.370 (Borealis), OpenCL via rusticl |

Kernel command line, without store paths and root arguments:
`user4k=on earlycon console=tty0 boot.shell_on_fail nvme_apple.flush_interval=0 plymouth.ignore-serial-consoles firmware_class.path=/run/aurora-firmware/vendorfw quiet loglevel=3 systemd.show_status=auto splash lsm=landlock,yama,bpf`.
`nvme_apple.flush_interval=0` comes from the NixOS configuration, not from this test.
The NVMe results below are for that setting.

Power: the benchmark runs were on a 65 W USB-C charger (PD 20 V / 3.25 A negotiated, `macsmc-ac` input limit 65 W).
The sleep runs on 2026-12-27 were on battery.

## CPU identification (cpu-info)

CPU-X is not packaged for aarch64 in nixpkgs, so this is the documented fallback: `lscpu` plus `cpuinfo_max_freq` of every cpufreq policy.

| Policy | CPUs | Min | Max | Driver / governor |
| --- | --- | --- | --- | --- |
| policy0 | 0 5 6 7 (P) | 1260 MHz | 4512 MHz | apple-cpufreq / schedutil |
| policy8 | 8 9 10 11 (P) | 1260 MHz | 4512 MHz | apple-cpufreq / schedutil |
| policy1 | 1 2 3 4 (E) | 1020 MHz | 2592 MHz | apple-cpufreq / schedutil |

`lscpu`: 12 CPUs online (0-11), L2 36 MiB in 3 instances, Apple M4 Pro.

## CPU frequency scaling

`scaling_cur_freq` of the three policies was read while `yes` loops were pinned to cores.

| Load | policy0 (P) | policy1 (E) | policy8 (P) |
| --- | --- | --- | --- |
| idle | 1260 MHz | 1788 MHz | 1260 MHz |
| one busy P core (cpu0) | 4512 MHz | 1788 MHz | 1260 MHz |
| one busy E core (cpu1) | 1260 MHz | 2592 MHz | 1260 MHz |
| 12 busy CPUs at 3 s, 10 s, 20 s and 35 s | 4512 MHz | 2592 MHz | 4512 MHz |
| 5 s after the load | 1260 MHz | 1788 MHz | 1260 MHz |

All clusters reach their maximum and fall back at idle.
Temperatures were not recorded.

## Benchmarks

Geekbench 6.7.1 (Linux AArch64 preview), run after 2.5 minutes idle, Firefox closed, on the USB-C charger, balanced power profile, `schedutil` on all policies.

| Test | Score | Result |
| --- | --- | --- |
| CPU single-core | 3686 | https://browser.geekbench.com/v6/cpu/19643406 |
| CPU multi-core | 19194 | same |
| GPU Vulkan | 130567 | https://browser.geekbench.com/v6/compute/7028916 |
| GPU OpenCL (rusticl) | 43730 | https://browser.geekbench.com/v6/compute/7028918 |

The same Mac booted into macOS 27.3.1 (build 26C91), Geekbench 6 for macOS, same conditions (charger in, nothing else open):

| Test | macOS score | macOS result | Linux compared with macOS |
| --- | --- | --- | --- |
| CPU single-core | 3876 | https://browser.geekbench.com/v6/cpu/19645036 | 95 % (3686) |
| CPU multi-core | 21258 | same | 90 % (19194) |
| GPU Metal | 102424 | https://browser.geekbench.com/v6/compute/7029374 | not comparable with the Linux Vulkan score (130567) |
| GPU OpenCL | 62095 | https://browser.geekbench.com/v6/compute/7029377 | 70 % (43730, rusticl) |

An earlier run with a video playing in the background scored lower on the CPU multi-core and GPU tests (CPU 3611 / 18999, Vulkan 126142) and is not used.

## GPU

Commands: `glxinfo -B`, `vulkaninfo --summary`, `clinfo -l`, `vulkaninfo` feature dump.

Result: `Apple M4 Pro (G16S B1)`, OpenGL 4.6 compatibility profile and GLES 3.2 on Mesa 27.0.0-devel, accelerated yes.
Vulkan instance 1.4.363, device API 1.4.370, driver Borealis.
The device exposes `VK_KHR_ray_query`, `VK_KHR_ray_tracing_pipeline`, `VK_EXT_mesh_shader` with `rayQuery`, `accelerationStructure` and `meshShader` true.
No ray tracing or mesh shader workload was run.
The Geekbench GPU workloads above ran on this device through Vulkan and OpenCL.
GPU clocks were not measured.

## Wi-Fi

`wld0` associated on 5 GHz (5260 MHz, 80 MHz width), VHT-MCS 9, 2 spatial streams, 780 Mbit/s, signal -47 dBm.
After every resume in the sleep tests below it reassociated within 7 s.
The 6 GHz band was not tested.

## NVMe storage

| Check | Result |
| --- | --- |
| Device | Apple SSD AP0512Z, `nvme0` |
| Sequential write, 1 MiB, QD32, O_DIRECT, 4 GiB | 3810 MiB/s (3995 MB/s) |
| Sequential read, 1 MiB, QD32, O_DIRECT, 4 GiB | 5713 MiB/s (5990 MB/s) |
| Random read, 4 KiB, QD64, O_DIRECT, 15 s | 232k IOPS (907 MiB/s) |
| `fstrim -v /` | 16.9 GiB trimmed, no error |
| Data across sleep | a 256 MiB random file was written and synced, then 3 s after every resume the page cache was dropped and its SHA-256 was checked: it matched after all 7 deep-sleep cycles (5 of them full length) and all 3 s2idle cycles of the later runs |

Every resume logs `nvme-apple: ANS: on 138 ms after the run bit, resetting the controller before any I/O`.
No I/O errors were logged.
The first two runs (2026-12-26) checked the file without dropping the page cache, so only the later runs count.

## Sleep

Method: `rtcwake -d rtc1 -m mem -s 20` (deep) and `-m freeze` (s2idle) with `mem_sleep` at its default (`deep`).
Each cycle recorded `CLOCK_BOOTTIME - CLOCK_MONOTONIC` (time actually suspended), the SMC wake record, `suspend_stats` and the kernel log from the journal.
After each resume the script checked the panel connector, Wi-Fi, Bluetooth power, input device nodes and the NVMe file.
The person at the machine typed the next command on the internal keyboard after every run.
No SD card, external display or Thunderbolt/USB4 device was attached.

### Deep sleep results

| Run | Bluetooth | Cycles | Suspended per cycle | Wake record |
| --- | --- | --- | --- | --- |
| 2026-12-26 23:30 | powered on | 3 | 20.8 s, 0.0 s, 21.3 s | `MBSE 0x10650` on the full ones, `MBSE 0x10050 MBSW 00 20` on the 0.0 s one |
| 2026-12-27 07:41 | powered on | 3 | 0.3 s, 20.5 s, 0.3 s | same two records |
| 2026-12-27 07:55 | powered off with `bluetoothctl power off` | 4 | 20.4 s, 20.8 s, 20.8 s, 20.9 s | `MBSE 0x10650` on all four |

The immediate wakes are tracked in linux#8782.
The cycles that returned at once had wake record `MBSE 0x10050, MBSW 00 20 ...`.
`MBSW 00 20` is the `wifibt` wake source (the same record is named in linux#7374 on a J714s).
No cycle failed: `suspend_stats` ended at 32 successes and 0 failures.

Over the whole boot the journal shows 27 deep suspends:

| Wake record | Count | Meaning |
| --- | --- | --- |
| `MBSE 0x10050, MBSW 00 20` | 19 | immediate wake, 0 to 6 s after entry |
| `MBSE 0x10650, MBSW 00 00` | 7 | full sleep, ended by the 20 s RTC alarm (the same record also came with a key press wake, see below) |
| `MBSE 0x10050, MBSW 00 01` | 1 | lid open |

15 of the 19 immediate wakes were a loop between 23:47:04 and 23:50:40: 15 suspend requests by PowerDevil, one about every 12 s, each woken at once.
The 16th request, at 23:51:06, slept until the lid was opened at 07:38:47: 28060 s (7 h 47 min) in deep sleep.
The kernel logged `lid open ... in sleep, MSLD=0: wakeup` and the battery was still at 99-100 % after a full charge before going to bed.
All 4 RTC deep suspends with Bluetooth powered off slept the full 20 s.
With Bluetooth powered on, 19 of the 23 deep suspends of that boot woke at once.
Which Bluetooth device (if any) was connected during the runs with Bluetooth on is not known.
The lid tests below, also with Bluetooth powered on, did not reproduce the immediate wake, so Bluetooth being powered is not enough on its own to explain it.

### Lid tests (after a reboot, 2026-12-27 08:29 to 08:34)

KDE Power Management was set to sleep when the lid closes, with no external display, dock or USB device attached.
Each test closed the lid for about 60 s and opened it by lifting it.

| Test | Power | Bluetooth | Lid closed | Suspend entry | Suspended | Wake record |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | MagSafe charger | powered on | 08:29:57 | 08:29:58 (deep) | 68 s | `MBSW 00 01`, lid open |
| 2 | battery | powered on | 08:31:37 | 08:31:39 (deep) | 67 s | `MBSW 00 01`, lid open |
| 3 | MagSafe charger | powered off | 08:33:15 | 08:33:15 (deep) | 71 s | `MBSW 00 01`, lid open |

The suspend was requested by PowerDevil in the same second as the lid close.
The kernel logged `lid open ... in sleep, MSLD=0: wakeup` each time.
Wi-Fi reassociated 7 s after every wake and the user saw nothing odd on resume.
After test 2 `bluetoothd` logged one `HIDP GET_REPORT request timed out` for a paired Bluetooth input device.
PowerDevil logs `Unable to open sysfs directory /sys/class/drm/card1-HDMI-A-1/ddc/i2c-dev` at each lid close.

### Wake sources (second boot, 2026-12-27 08:41 to 08:47)

`rtcwake -d rtc1 -m mem -s 120` with the RTC alarm far away, so any wake before 120 s came from something else.
`rtc0` (`macsmc-rtc`) has no `wakealarm`, so `rtc1` (the PMIC RTC) is the only alarm RTC; the SMC still reports the wake.

| Run | Bluetooth | Action | Suspended | Wake record |
| --- | --- | --- | --- | --- |
| 1 | powered on | none (the person did not press anything) | 0.2 s | `MBSE 0x10050, MBSW 00 20` (wifibt), woke at once |
| 2 | powered off | power button pressed about 20 s in | 24.3 s | `MBSE 0x10050, MBSW 01 00`, logged by the kernel as `pwrbtn` |
| 3 | powered off | one letter key pressed about 20 s in | 22.0 s | `MBSE 0x10650, MBSW 00 00` |

The key from run 3 was delivered to the terminal after the resume, so the key press itself ended the sleep.
The record of a key wake is the same as the one of an RTC alarm wake, so these two cannot be told apart by the record, only by the time.

### Isolation runs (second boot, 08:54 to 09:07)

Same method (`rtcwake -d rtc1 -m mem -s 20`), only the radio state changed.

| Run | Bluetooth | Connected Bluetooth devices | Wi-Fi radio | Suspended per cycle |
| --- | --- | --- | --- | --- |
| sd | powered off | 0 | on | 20.6 s, 21.0 s, 21.3 s |
| bt-on | powered on | 1 (a Bluetooth trackpad) | on | 0.1 s, 21.3 s, 0.1 s, 21.2 s |
| wifi-off | powered on | 0 (trackpad switched off) | off | 21.3 s, 20.9 s, 20.8 s, 20.8 s |
| bt-nodev | powered on | 0 (trackpad switched off) | on | 21.0 s, 21.1 s, 21.1 s, 21.0 s |

The immediate wakes had `MBSW 00 20` and the full ones `MBSE 0x10650`.
With a Bluetooth device connected and Wi-Fi on, the cycles alternated between an immediate wake and a full sleep.
With the Bluetooth radio off (sd run), with Wi-Fi off and no device (wifi-off run) and with the radio on but no device connected and Wi-Fi on (bt-nodev run), all 11 cycles slept the full time.
So in these runs only a connected Bluetooth device was followed by immediate wakes.
Not run: a device connected with Wi-Fi off.

### SD card across sleep

A 15 GB SD card (two partitions, the 15 GB one mounted) in the built-in reader (`sdhci-pci 0000:02:00.0`).
Before the 3 deep sleep cycles above (sd run) a 64 MiB random file was written to the card and synced.
After every resume the page cache was dropped and the SHA-256 of the file matched, with the card still mounted on the same device.
No mmc or I/O errors were logged.
The card was not removed and reinserted, and speed was not measured.

### s2idle results

| Run | Bluetooth | Cycles | Suspended per cycle |
| --- | --- | --- | --- |
| 2026-12-26 23:29 | powered on | 1 | 0.0 s |
| 2026-12-27 07:58 | powered on | 3 | 20.6 s, 21.0 s, 21.1 s |

s2idle has no SMC wake record.
The first cycle returned within a second with no logged wake source.

### Kernel log during the sleep cycles

The only lines that match error, fail or warn patterns are the same two on every cycle: an RTKit syslog message from the DCP (`IOAVVideoInterface open failed` and `power_down_M3: request mode change: Auto`).
Both also appear on the cycles that slept the full time and no display problem followed.
On deep sleep the Wi-Fi driver also logs `WoWLAN wakes only from suspend-to-idle here, sleeping without it` (open as linux#6376).

## HDMI output

Display: Lenovo ThinkVision P27q-20 (EDID 1.3, native 2560x1440 at 59.95 Hz, range 50-76 Hz, no HDR, KDE reports VRR and HDR incapable), connected to the Mac's own HDMI port.
The kernel logs the port as `DP2HDMI` (DP to HDMI converter, HBR3 link).
The display was set as the primary display in KDE.

| Check | Result |
| --- | --- |
| Detection | connector `HDMI-A-1` connected and enabled, 22 modes, native mode 2560x1440 at 59.95 Hz set by default, `dpms` on |
| Mode switching with `kscreen-doctor` | 2560x1440 -> 1920x1080 -> 1280x720 -> 2560x1440, each applied, connector stayed connected |
| Hot-plug | cable removed at the monitor end and replugged 3 times (09:17:59, 09:20:12 to 09:20:35, 09:24:00 to 09:24:22): the monitor went black and came back each time, windows moved to the internal panel and back, the monitor was primary again after the replug |

Kernel log: every unplug logs `apple-dcp: audiosrv: close failed: -110, answered 0x0`.
Every mode switch logs two DCP firmware messages (`IOMFB updateFrequencies EDT ERROR: getClockFrequency(0) (0) < videoClock ...` and `read_pmu_data_sync: pmu ram read error`) while the picture was fine.
No hang, no DRM error, no GPU error.
On the first replug (09:17:59) the connector flapped (disconnected then connected within the same second) and settled.

### Sleep with the monitor attached (lid open)

`rtcwake -d rtc1 -m mem -s 20` x3 with Bluetooth powered off: 20.5 s, 21.0 s, 21.0 s, wake record `MBSE 0x10650` each time.
`HDMI-A-1` was `connected enabled` after every resume and the person saw the picture, the Plasma panel, the windows and the cursor on the monitor each time.
Every resume logs the same two DCP firmware messages as the mode switches, for the HDMI DCP.

### Closed lid with the monitor attached

KDE power management was set to sleep on lid close, also with an external monitor, with a Bluetooth keyboard and a Bluetooth mouse connected.

| Time | Event |
| --- | --- |
| 09:42:18 | lid closed, PowerDevil requests a suspend |
| 09:42:19 to 09:43:59 | 8 deep suspends in a row, each ended after 1 to 13 s by `MBSW 00 20` (wifibt), about 12 s apart; the monitor flashed on and off |
| about 09:44 | the person switched the Bluetooth mouse and then the keyboard off |
| 09:44:10 | suspend lasts 52 s, ended by wake record `USB-C_plug` |
| 09:45:14 | suspend lasts 17 s, ended by `USB-C_plug` again |
| 09:45:42 | suspend, ended 5 s later by the lid being opened (`MBSW 00 01`) |

The two `USB-C_plug` wakes are possibly, according to the person, the MagSafe cable being pulled out by accident and plugged back in (the journal has no AC event to confirm it).
After the lid was opened the internal panel, the internal keyboard and the internal trackpad worked and the monitor showed the correct desktop (primary display, panel, windows).
The failure seen earlier on this Mac (internal keyboard and trackpad dead after a closed-lid sleep with a monitor attached, kernel not recorded) did not reproduce.

### Clamshell and dock

Clamshell: KDE set not to sleep on lid close when a monitor is connected, monitor on the Mac's own HDMI port, MagSafe charger in, Bluetooth keyboard and trackpad connected.
The lid was closed at 10:22:09 and opened at 10:25:48.
The Mac stayed awake (no suspend in the journal), the monitor kept its picture with all windows moved over from the internal panel, the Bluetooth keyboard and trackpad worked while the lid was closed, and nothing was logged by the display driver except one `opaque X property 0x4f set` line when the lid opened.
After opening the lid the internal panel came back with the windows restored, and the internal keyboard and trackpad worked.

Dock: the same monitor on the HDMI output of the USB-C dock, with the Mac's own HDMI cable unplugged.
The picture came up at 2560x1440 at 60 Hz through DisplayPort alt mode (log: `DP PHY pin D: two lanes, USB3 retained`).
The first attempt logged `DPTXPort: firmware reports link fault 22` and `24` and `dcp_dptx_connect: timed out waiting for port 0 link configuration`; a second attempt connected within about 4 s.
The mode set line `mode 2560x1440@60: 241500 kHz against one engine's 1438000000 Hz: one engine` was logged about 40 times within one second.
The dock's hub, SD card reader and Ethernet adapter enumerated; no SD card and no network cable were attached.
KDE needed the monitor set as primary again after the move.
linux#6159 (hard hang on an external modeset while the lid is closed) is closed.
It describes booting or logging in with the lid closed and a monitor attached, in some runs but not all.

### Boot and login with the lid closed

`systemctl reboot` with the monitor on the Mac's own HDMI port, a USB keyboard and trackpad plugged in, Bluetooth devices connected and the charger in.
The disk password was typed with the lid open and the lid was closed right after it.
The graphical splash did not show on the monitor and it stayed black for a few seconds, then the login screen appeared on it (greeter session at 10:33:13, user session at 10:33:25).
The USB keyboard and trackpad worked at the login screen and the login completed.
Afterwards `eDP-1` was `connected disabled` and `HDMI-A-1` was `connected enabled`, with no DCP or DPTX fault, timeout or error in the kernel log of that boot.
This was one run, so it does not rule out the race described in linux#6159.
The journal has no lid event for it because the lid was closed before logind started.
The kernel was the same `7.3.0-1ce5def3908e`.

Not tested here: HDMI audio (the monitor has a headphone jack but no cable was at hand yet), 4K/8K or high refresh modes (this display cannot), VRR, HDR, HDCP, multiple displays.

## Camera

There is no camera on this installation.
It never worked here, including on the original install before the user's own NixOS configuration (libcamera `cam` listed nothing and Cheese did not work), while the camera works in macOS on this Mac.

| Check | Result |
| --- | --- |
| V4L2 devices | only `/dev/video10` to `/dev/video19` (AVD, AVE, MCTF, JPEG, ProRes, scaler), no `/dev/video0` |
| PipeWire | no video source |
| `apple-isp` driver | module present (`modinfo` shows a `t6041-isp` alias), no platform device, not bound, no `isp` or camera line in the kernel log |
| Live device tree | `reserved-memory/isp-firmware-text`, `isp-firmware-data` and `isp-heap` exist, no `isp` node and no `isp_j614_*` regions |

`t6040-j614s.dts` at this kernel commit defines an `&isp` node with `isp_j614_*` memory regions that the loader is meant to reserve before enabling the camera.
Tracked in linux#8785.

## Rows re-run on this kernel

### AOP sensors

All six IIO devices are present: `aop-sensors-als`, `aop-sensors-las`, `aop-sensors-devmotion6`, `aop-sensors-als-temp`, `aop-sensors-accel` and `aop-sensors-gyro`.
Values read from sysfs (raw times scale), laptop open on a desk:

| Sensor | Value |
| --- | --- |
| ambient light | 34.6 lux, colour temperature 4007 K |
| lid angle (`las`) | 128 deg (raw 128, scale 0.017453293 rad) |
| accelerometer | x -0.09, y -6.18, z -7.65 m/s^2, magnitude 9.83 m/s^2 (gravity) |
| gyroscope at rest | x 0.0085, y -0.0021, z -0.0011 rad/s, 50 Hz |
| ambient light sensor temperature | 22.2 C |

The `devmotion6` quaternion raw values are present, its scale reads 0.

### CPU performance counters

`/sys/bus/event_source/devices` lists `apple_t6040_pmu`.
`perf stat` (user space only, `perf_event_paranoid` is 2) counted the same Python loop pinned to one core of each type:

| Core | Cycles | Instructions | Branches | Branch misses |
| --- | --- | --- | --- | --- |
| cpu0 (P) | 932,949,749 | 6,480,475,461 | 1,042,614,097 | 1,887,665 |
| cpu1 (E) | 1,582,895,644 | 6,675,434,422 | 1,087,603,227 | 3,740,093 |

### Arm SME

SME is off by default on this kernel.
`/proc/cpuinfo` lists no `sme` or `sve` feature, `AT_HWCAP2` is `0x3a6181` with the SME and SME2 bits clear, and the kernel log has `CPU features: SYS_ID_AA64PFR1_EL1[27:24]: forced to 0` and four `SYS_ID_AA64SMFR0_EL1[...]: forced to 0` lines.
The older receipt on this board (kernel `84734bd09c79`) had SME and SME2 enabled, so the default changed.
Opt-in: after adding `id_aa64pfr1.sme=2` to the kernel command line and rebooting, the same kernel reports `SYS_ID_AA64PFR1_EL1[27:24]: already set to 2`, `CPU features: detected: SME2` and `SME: minimum / maximum / default available vector length 64 bytes per vector`.
`/proc/cpuinfo` then lists `sme`, `sme2` and the sub-features `smei16i64 smef64f64 smei8i32 smef16f32 smeb16f32 smef32f32 smei16i32 smebi32i32`, and `AT_HWCAP2` is `0x1a03fba6181` with SME and SME2 set.
A small C program executing `smstart`, `rdsvl`, `zero {za}` and `smstop` exited 0 and reported a streaming vector length of 64 bytes (512 bits).
No SIGILL or crash was logged in the first minutes of that boot, which only had the desktop session running.
linux#6775 (merged) removes the implicit mask, but this kernel build still has it.

### Hardware AES engine

`/proc/crypto` lists `ctr-aes-apple-sio`, `cbc-aes-apple-sio` and `ecb-aes-apple-sio` (module `apple_aes`, priority 150, selftest passed).
The engine was not exercised: the userspace crypto interface (`AF_ALG`) is not available on this system, `bind` returns `ENOENT` even for `cbc(aes)`.

### Internal display

The internal panel is a secondary display here (the monitor is primary).
Default mode 3024x1890 at 120 Hz; the 3024x1964 mode that the older receipt listed is not offered, so the desktop ends below the notch.
`kscreen-doctor` switched it 120 Hz -> 60 Hz -> 120 Hz, the connector stayed `connected` and `enabled`, there was a short flicker on the internal panel at the switch (the person only saw the end of it) and no error in the kernel log.
Backlight `apple-panel-bl` (maximum 600): set from 116 to 300 through logind, read back 300, restored to 116, and the person saw the panel get brighter.
According to the person, fullscreen and moved windows use the top of the desktop where there would be a panel, and with a larger resolution the notch would show and cover part of the window decorations.

### Keyboard backlight

`apple::kbd_backlight` (maximum 255, at 44): set to 255 through logind for 5 s, read back 255, restored to 44.
The person did not notice that 5 s change, but saw the effect when adjusting the brightness with the desktop controls right afterwards.

### Touch ID

`fprintd-list` shows two enrolled fingers (right thumb and right index finger) on the `Apple secure enclave fingerprint sensor (press)`.
`fprintd-verify` returned `verify-match` for the right thumb.
`sudo` is configured with `pam_fprintd` (`auth sufficient`).
A `sudo -k; sudo true` showed no prompt text; the journal does not say whether the fingerprint or the password authorised it, so sudo and the lock screen were not confirmed here.
No new enrolment was run on this kernel.

### Microphones

`pw-record --target sgv2.mic.j614` (the default `MacBook Pro Microphone` source) for 8 s at 48 kHz mono, per second:

| Second | RMS | Peak | Content |
| --- | --- | --- | --- |
| 0 | -60.9 dBFS | -36.5 dBFS | quiet room |
| 1 to 7 | -25.9 to -34.3 dBFS | -11.4 to -19.7 dBFS | the person counting aloud |

So the voice sits about 25 to 35 dB above the room.
The low-power microphone was not looked at.

### Speakers

A 3 s 440 Hz tone (amplitude 0.15, volume 0.5) was played to the `MacBook Pro Speakers` sink (`sgv2.voicing.j614`).
The kernel logged `Speaker protection granted` at the start and `withdrawn: released by the owner` 8 s later, and `speakerguardd` logged `protection granted` with `report=ok`.
No error was logged.

## Input (observation by the person at the machine)

`/proc/bus/input/devices` lists `Apple MTP keyboard`, `Apple MTP multi-touch` and `Apple MTP multi-touch Force Click`.
The internal keyboard types normally and the trackpad moves the pointer and clicks.
Force Touch: a normal click makes a click sound, and a harder press makes a second click sound.
Multi-finger gestures work.
The keyboard and trackpad also worked after every deep sleep resume, after the lid reopening and after the closed-lid sleep with a monitor attached.
No numbers were measured.

## Reboot

`sudo reboot` from the desktop at 08:23.
The previous boot's journal ends with `Finished System Reboot` and `Reached target System Reboot`, the kernel logs `watchdog0: watchdog did not stop!` while systemd hands the hardware watchdog over, and the next boot started 17 s later on the same kernel.
There was no reset and no recovery boot.
`systemctl poweroff` later the same day: the journal of that boot ends with `Finished System Power Off`, `Reached target System Power Off` and `Journal stopped`, with no watchdog message and no reset on the next boot (which went to macOS and back).
The hardware watchdog resetting a hung machine was not exercised.

## Observations that are not rows

- Dock on USB-C: an 8K 30 Hz USB-C dock enumerated a USB 3 hub, an SD card reader, a gigabit Ethernet adapter and a `Billboard` device. It is a USB 3 dock, not a USB4 or Thunderbolt device. Its display output is described in the next section.
- `/sys/bus/thunderbolt/devices` showed only the three domains and root switches with the dock and a USB-C Magic Trackpad attached. Neither is a USB4 or Thunderbolt device, so the "with a USB4 partner" sleep cycles were not run.

## Not tested

Sleep with a USB4/Thunderbolt partner, more than one boot with the lid closed, HDMI audio, SD card removal and reinsertion, GPU clocks, Wi-Fi 6 GHz, Wi-Fi WoWLAN.
