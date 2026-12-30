# J716s NixOS receipt: boot, display, GPU, CPU, sensors, SEP and storage, 2026-12-29

MacBook Pro 16" M5 Pro (`j716s`, Mac17,8, chip T6050, 48 GB RAM, APPLE SSD
AP1024Z). Sanitized: names, serials, addresses, SSIDs, host names and local
paths are left out.

## Identity

| Item | Value |
| --- | --- |
| System | NixOS 26.11 (nixos-unstable), i3 on X11; booted kernel from the installer-provisioned generation |
| Kernel | `7.4.0-aurora22` = linux `de3d42b76e4f3aaf6b47159955504a79853859b9`, built 2026-12-26 |
| Aura | stage 1 `1.0.0b23`, stage 2 `1.0.0b23.2-2-gf9939cd4` (`f9939cd423201bb1011af23fb8be1e38338fd360`) |
| Boot firmware | U-Boot 2026.07; DMI BIOS `aura 1.0.0b23.2-2-gf9939cd4 / U-Boot 2026.07 07/01/2026` |
| OS firmware | 27.2 stub (`26B123`) |
| Mesa | `27.0.0-devel (git-6e98bc6c87)` |
| Command line | `user4k=on earlycon console=tty0 boot.shell_on_fail nvme_apple.flush_interval=0 firmware_class.path=/run/aurora-firmware/vendorfw quiet rd.udev.log_level=3 udev.log_level=3 systemd.show_status=auto root=fstab loglevel=3 lsm=landlock,yama,bpf systemd.debug-shell=1` |

The kernel, Aura and OS firmware belong to the installer-provisioned NixOS
generation booted on 2026-12-29 18:08 CET. The active userspace was switched to
the host's own NixOS 26.11 configuration (nixos-unstable with the decoupled
Aurora hardware module, Mesa 27.0.0-devel git-6e98bc6c87, i3 on X11). A newer
generation with linux-aurora 7.4.0-aurora27 was built afterwards but not booted
for these tests.

## Boot to desktop

- `systemctl is-system-running` returned `running`; `systemctl --failed`
  loaded 0 units.
- An i3 X11 session was active and stable for 2 h 43 min at capture, with no
  oops, panic or BUG in the kernel log.
- Active Aurora services: `speakerguardd-v2.service`,
  `aurora-kbd-light.service`, `aurora-m5-sleep-policy.service`,
  `aurora-power-defaults.service`, `aurora-gpu-ready.service`,
  `bluetooth.service` and `wpa_supplicant.service`. PipeWire, WirePlumber and
  PipeWire-Pulse user units were active.

## Stub and firmware

- `stub_info.json`: `ProductVersion 27.2`, `ProductUserVisibleVersion 27.2
  (stub)`, `ProductBuildVersion 26B123`, `board_id 0x0C`, `chip_id 0x6050`,
  `device_class j716sap`, `variant macOS Customer`.
- U-Boot reports 2026.07. The iBoot/system firmware version was not read.

## Display, refresh and notch

- `card1-eDP-1`: status `connected`, enabled, DPMS `On`.
- Current mode: `3456x2160@120.00` with `notch=hidden`; full mode
  `3456x2234@120.00` is offered with `notch=shown`. Both switched with
  `xrandr`; the connector stayed connected/enabled and no kernel error
  followed. The mode was restored to `3456x2160@120` and `notch=hidden`.
- `/sys/class/drm/card1-eDP-1/panel_geometry`: `panel_width 3456`,
  `panel_height 2234`, `width_mm 345`, `height_mm 223`, `adj_height_mm 216`,
  `ppi 254`, `corner_radius 39 39 0 0`, `notch_rows 74`,
  `safe_area 0 74 3456 2160`, `cutout 1544 0 368 63 0 20 10 10`,
  `scanout_offset_y 74`. Kernel log: `Detected display with notch of 74 pixel
  (shown)`.
- Refresh switching on `3456x2160`: `120.00 -> 60.00 -> 120.00` Hz. The mode
  marked current followed the switch each time and no DCP crash or oops was
  logged.
- Backlight `apple-panel-bl` has max 600: set 210 -> 300 (50%) -> 210 through
  `brightnessctl`; sysfs readback matched each step.
- The kernel log says `HDR on the built-in panel isn't offered: not checked on
  this Mac and firmware yet`; HDR was not tested.
- `DP-1`..`DP-9` and `HDMI-A-1` were all disconnected; no external display was
  tested.

## GPU

- `drm_aurora` probe: `Apple G17S (M5 Pro) (board J714, ID variant 3, 1
  die(s)): 2 clusters x 10 cores, 20 of 20 cores enabled, revision 0x11`;
  `probe [5/5] ready (tier=3, hal=300, asids=5..=62, firmware profile 27.2.0)`.
- `vulkaninfo --summary`: GPU0 `Apple M5 Pro (G17S B1)`, deviceType
  `PHYSICAL_DEVICE_TYPE_INTEGRATED_GPU`, apiVersion 1.4.370, driverName
  `Borealis`, driverInfo `Mesa 27.0.0-devel (git-6e98bc6c87)`, vendorID
  `0x106b`, deviceID `0x6050`.
- `vkcube --c 30` exited 0 on the X11 display and selected GPU 0 `Apple M5 Pro
  (G17S B1)`.
- `vulkaninfo` reports `rayQuery = true`, `meshShader = true`,
  `accelerationStructure = true`, `shaderFloat16 = true` and `shaderInt8 =
  true`. No ray-tracing or mesh-shader workload was run.
- `glxinfo -B`: renderer `Apple M5 Pro (G17S B1)`, OpenGL 4.6 Core and
  Compatibility, GLES 3.2, Mesa `27.0.0-devel (git-6e98bc6c87)`, accelerated.
- GPU clocks were not measured.

## CPU

- `lscpu`: Apple M5 Pro, 18 CPUs online (0-17), 1 thread per core.
- Three `apple-cpufreq` policies, governor `schedutil`, min 300 MHz:

  | Policy | CPUs | Max |
  | --- | --- | --- |
  | policy0 | 0-5 | 4380 MHz |
  | policy6 | 6-11 | 4380 MHz |
  | policy12 | 12-17 | 4608 MHz |

- With 18 `taskset`-pinned busy loops, `scaling_cur_freq` read 4380 MHz
  (policy0), 4380 MHz (policy6) and 4608 MHz (policy12) at 1 s, 2 s and 3 s.
  After the loops stopped and 3 s idle, the same policies read 1344 MHz,
  2964 MHz and 300 MHz.
- `cpuidle` driver `apple_idle` with two WFI states, both enabled. At capture
  cpu12 state1 had usage 3,936,314 and time 8,583,090,369 us; state0 had usage
  9,881 and time 332,863 us. cpu0 and cpu6 showed the same pattern.
- CPU-X is not packaged for aarch64 in nixpkgs, so this is the documented
  `lscpu` plus `cpuinfo_max_freq` fallback.

## Performance counters

- `/sys/bus/event_source/devices/apple_t6050_pmu` is registered (type 10);
  `apple_mcc` type 11 is also present. `/proc/sys/kernel/perf_event_paranoid`
  is 2.
- `perf_event_open` for `PERF_COUNT_HW_CPU_CYCLES` (user-space only) on a
  process pinned to cpu0, cpu6 and cpu12 counted 482,111,783, 481,153,109 and
  393,535,163 cycles for the same 2,000,000-iteration loop.
- The kernel log shows `CPU features: SYS_ID_AA64SMFR0_EL1[...]` lines forcing
  all SME feature bits to 0, and `/proc/cpuinfo` has no `sme` flag. SME was not
  enabled or tested.

## AOP sensors

All 6 IIO devices are present:

| Device | Readings |
| --- | --- |
| `aop-sensors-als` | illuminance 71.74 lux, colour temperature 5677 K |
| `aop-sensors-als-temp` | 27.77 C |
| `aop-sensors-las` | lid angle 122 deg (`in_angl_raw` 122, scale 0.017453293) |
| `aop-sensors-accel` | raw 277, 1058, -64656; magnitude 9.68 m/s^2 |
| `aop-sensors-gyro` | raw 4000, 0, 8000; scale 0.000000266 |
| `aop-sensors-devmotion6` | quaternion raw present; scale reads 0 |

## Input

- `/proc/bus/input/devices` has `Apple MTP keyboard`, `Apple MTP multi-touch
  Force Click`, `Apple MTP multi-touch`, `Apple SMC power/lid events` and the
  `MacBook Pro J716 Headphone Jack` input.
- `dockchannel-hid` reports interfaces keyboard, stm, actuator, tp-accel and
  multi-touch ready. The internal keyboard and trackpad were in active use
  during the 2 h 43 min session. Force Click click stages and multi-finger
  gestures were not separately recorded.
- `/sys/class/leds/kbd_backlight` max 255: brightness set 0 -> 50 -> 0 with
  readback matched; `aurora-kbd-light.service` is active.

## Secure Enclave

- `apple_sep 502600000.sep: ready in 827 ms: 12 endpoints (cntl sbio scrd sse
  hdcp xars sks xarm hibe pnon skdl stac), key store open`.
- `xART: APFS-resolved .gl extent; 170 slots, 12 live records, max revision
  4589, 0 malformed, 0 duplicate, 0 repaired; writes ENABLED`; trusted-key type
  `trusted` registered; a 16-byte read from `/dev/hwrng` succeeded.
- Touch ID sensor `apple,mesa-fingerprint` is bound to `apple-mesa` on
  `spi0.0`. The kernel logged `no fingerprints enrolled yet; Touch ID matching
  starts after the first enrolment`. No fingerprint was enrolled and Touch ID
  verify was not tested.

## Battery, power and SMC

- `macsmc-battery`: status `Full`, capacity 100%, cycle_count 40, energy_full
  95,976,600 uWh (95.98 Wh) of 97,800,600 uWh (97.80 Wh) design = 98.1%,
  voltage 13.034 V, charge_control_end_threshold 100, model `bq40z651`.
- `macsmc-ac`: online, power_now 14,668,402 uW (14.67 W), input current
  525 mA. `tps6598x-source-psy-1-08`: online, 20 V / 4.69 A USB-PD source; the
  other three tps6598x supplies were offline. The connector type (MagSafe or
  USB-C) was not recorded; charging, threshold changes and power-out were not
  tested because the battery was full.
- `hwmon`: 15 hwmon devices; `macsmc_hwmon` exposes 268 temperature inputs.
  Thermal zones: `macsmc-battery` 31.7 C, `soc-die-thermal` 51.98 C,
  `macsmc_soc_die` 51.98 C, `macsmc_fans` 51.98 C. `fan1` 0 RPM (min 1350,
  max 5349), `fan2` 0 RPM (min 1350, max 5777), targets present. Some tas2764
  amplifier temperature channels read `FAULT`.
- `Apple SMC power/lid events` input device and `rtc1` (`apple-pmu-rtc`,
  wakealarm present) exist; `rtc0` (`macsmc-rtc`) has no wakealarm. Lid-close
  suspend, power-button wake and RTC wake were not tested in this boot.

## NVMe storage

- `APPLE SSD AP1024Z` (`nvme0n1`); root is dm-crypt `aes-xts-plain64` over
  `nvme0n1p6` with btrfs (`compress=zstd`); discard granularity 4K, max 2T.
- `fstrim -v /` trimmed 223.2 GiB with no error.
- A 512 MiB random file was written with `conv=fsync`, read back with
  `iflag=direct` and removed; no I/O errors were logged.
- `dd if=/dev/nvme0n1 of=/dev/null bs=1M count=1024 iflag=direct` read 1 GiB in
  0.438 s = 2.5 GB/s (single queue `dd`, not comparable to fio QD32).
- `nvme_apple.flush_interval=0` is on the kernel command line. Data integrity
  across sleep was not tested.

## Sleep (s2idle)

`mem_sleep` is `[s2idle]`; deep sleep is not offered. Cycles used
`rtcwake -d rtc1 -m freeze -s 8|10`. `suspend_stats` went from 0/0 to 8
successes and 0 failures.

| Cycles | Bluetooth | Alarm | Wall time | Result |
| --- | --- | --- | --- | --- |
| 3 | powered on, 0 paired/connected | 10 s | 0 s, 0 s, 8 s | first two returned immediately (`PM: suspend entry` and `exit` in the same second; `bluetoothd: Controller resume with wake event 0x0`); third slept to the alarm |
| 2 | powered off | 8 s | 9 s, 9 s | both slept to the alarm |
| 3 | powered on, 0 paired/connected | 8 s | 9 s, 9 s, 9 s | all slept to the alarm |

So 6 of 8 cycles reached the alarm; the two immediate wakes happened in the
first three cycles and were not reproduced afterwards (5 of 5 full cycles
after them). The wake cause was not isolated.

After the cycles: eDP-1 was connected/enabled/DPMS On, a public IPv4 ping had
0% loss, Bluetooth was powered on, `vkcube --c 30` exited 0, `systemctl
--failed` had 0 units and the kernel log had 0 oops/panic/BUG. A 128 MiB random
file written before the cycles had the same SHA-256 after the cycles with the
page cache dropped.

## Boot NVRAM

- `aurora-bless --list-volumes` listed `Macintosh HD` and `Aurora NixOS`;
  `aurora-bless --get-boot` returned `Aurora NixOS`.
- No boot target was changed; setting the next boot to macOS/recovery and
  rebooting were not tested.

## Wi-Fi and Bluetooth

- Wi-Fi: driver `apple_centauri_t6050`, `wlp1s0f0` up, `/proc/net/wireless`
  quality 47 / level -63 dBm; a public IPv4 ping had 0% loss; `wpa_supplicant`
  active. 6 GHz, Wi-Fi 7, WPA2-Enterprise, roaming/rekey and after-sleep were
  not tested.
- Bluetooth: `hci0` UP RUNNING, Apple manufacturer `0x004c`, HCI version `0x11`
  (17), powered on. A 5 s scan discovered nearby devices (addresses and names
  omitted). Pairing, audio and after-sleep were not tested.

## Audio

- PipeWire/WirePlumber active. Default sink `sgv2.voicing.j716` (float32le 8ch
  48 kHz); default source `sgv2.mic.j716` (float32le 1ch 48 kHz). Only the HQ
  source is exposed; no low-power source was listed.
- A 1.0 s 440 Hz stereo 48 kHz s16 tone (peak 0.15 FS) was played with `paplay
  --volume=19660` (~30%) to the default sink. `speakerguardd-v2` logged
  `protection granted`, `wake: the first 24000 frames (500.0 ms) held until
  the amps played; 30614 frames over capacity since start`, and `nothing
  plays: protection released` after the stream stopped. The tone's audibility
  was not independently confirmed by the tester.
- `pw-record --target sgv2.mic.j716 --rate 48000 --channels 1 --format s16`
  recorded 3.96 s (189,952 frames): RMS -57.4 dBFS, peak -43.7 dBFS, with
  part of the 440 Hz tone playing during the capture. No spoken-word test was
  made.

## Camera

- `apple-isp` on `/dev/video0`: `VIDIOC_ENUM_FMT` Video Capture `NV12`
  1920x1080, intervals 0.033 s (30 fps), 0.040 s (25), 0.042 s (24), 0.050 s
  (20), 0.067 s (15).
- `v4l2-ctl -d /dev/video0 --set-fmt-video=width=1920,height=1080,pixelformat=NV12
  --stream-mmap --stream-count=3 --stream-to=...` wrote 9,331,200 bytes = 3
  NV12 frames. Luma plane: frame 0 startup dark (mean 18.8, std 1.1); frames
  1-2 mean 67.4 / 67.1, std 13.5, min 0, max 231. Camera privacy LED,
  Center Stage and Desk View were not tested.

## Kernel log

- 0 oops, panic or BUG; `systemctl --failed` 0 units.
- 56 warning-severity lines at boot. Notable entries: CPU feature override
  lines force SME registers to 0; `macsmc ... DT missing apple,wake-reasons;
  using legacy fallback wake table`; `apple-clpc ... DT missing
  apple,power-key-id; falling back to PHPC`; `apple-spmi ... fault 0x6a100f00
  (1 so far)`; `apple-dcp` RTKit messages `IOMFB LACS_ERROR: DCP took too
  long to respond to LAS stats`, `IOMFB init_power_lut: failed to read
  power-lut-data-x`, `IOMFB:create_default_fb_surface: Creating default FB
  surface failed - width = 3456, height = 2234` and `panel charge parity
  violation [0xc66f5]` at boot. None caused a visible display or system
  failure.

## Not tested

External displays/HDMI/display audio/HDCP/CEC, SD card, USB data, Thunderbolt/
USB4/eGPU, Wi-Fi 6 GHz/Wi-Fi 7/enterprise, Bluetooth pairing/audio/Thread,
headphones, spoken-word mic test, Center Stage/privacy overlay, Touch ID
enrolment and verify, deep sleep (`mem_sleep` is `s2idle` only), reboot/
power-off/watchdog, battery charge limit/charging and power-out, GPU ray
tracing/mesh/OpenCL workloads and clocks, video/JPEG/ProRes/scaler/ANE,
Secure Boot/boot attestation/device security, SME enablement, MTE and NFC.
