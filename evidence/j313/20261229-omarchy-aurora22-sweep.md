# J313 (MacBook Air 13" M1, T8103) — Omarchy `7.3.0.aurora22-1` Hardware Validation Sweep

Sanitized live bare-metal sweep (no usernames, hostnames, serial numbers, MAC addresses, UUIDs, local paths, or per-unit voltage tables).

## Identity & Environment

| Item | Value |
| --- | --- |
| Date (UTC) | 2026-12-29 |
| Board | MacBook Air 13" M1 (2020), `apple,j313` / `apple,t8103`, 16 GiB RAM, 8-core CPU (4x Icestorm + 4x Firestorm), 7-core GPU (`m1-8c7g`, `Apple M1 (G13G B1)`) |
| Firmware | System fw `27.2` (`mBoot-20457.41.3`), OS fw `13.5` stub (`iBoot-8422.141.2`) |
| Bootloader | Aura Stage 1 `v1.6.1-dirty`, Stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`), U-Boot `2026.07-g84382f65f672-dirty` (`uboot-aurora 2026.07.aurora12-1`) |
| Kernel | `7.3.0-22-1-ARCH` (`linux-aurora 7.3.0.aurora22-1`, base `06e433eff82483c8dfcc2b41e2780637d8b3050c`), default installed boot & DTBs |
| Userspace / Graphics | Arch Linux ARM (Omarchy dev `4.6.0.r9961.gef1aa4b-1`, `omarchy-mac 0.2.14-6`, Hyprland `0.57.2-33`, Aquamarine `0.16.0-2.4`), `mesa-aurora` / `vulkan-aurora` / `opencl-aurora` `1:27.0.0_devel.20261220.243657.d3ab9bb2a08-3`, `avd-fw 0.2.aurora4-1`, `ffmpeg 2:9.1-4` |

## Hardware Parts Read Live on This J313 (`m1-8c7g`)

- **NVRAM NOR flash (`nor-c22537`):** `spi0.0` (`spi-nor`) `manufacturer=macronix`, `partname=mx25u6435f`, `jedec_id=c22537` (8 MiB, 4 KiB erase block; MTD partitions `nvram` `1048576` B, `firmware` `7340032` B, `adt` `376832` B, `aura_stage2.log` `16384` B).
- **Internal storage (`ssd-ap0256q`):** `APPLE SSD AP0256Q`, firmware `591.40.3`, `apple-nvme` (`233.8G`, `DISC-GRAN=4K`, `DISC-MAX=2T`).
- **Speaker amplifiers (`tas5770`):** `0-0034` and `2-0031` (`ti,tas5770l`, `ti,tas2770`) bound to `tas2770`.
- **Headphone codec (`cs42l83`):** `0-0048` (`cirrus,cs42l83`) bound to `cs42l83` (`Cirrus Logic CS42L83, Revision: B0`).
- **Wi-Fi & Bluetooth (`bcm4378`):** PCI `01:00.0` Broadcom `BCM4378` 802.11ax `[14e4:4425]` (rev 03, `brcmfmac`) and `01:00.1` `BRCM4378` Bluetooth `[14e4:5f69]` (rev 03, `hci_bcm4377`).
- **USB-C controllers (`cd3217`):** `1-0038` and `1-003f` (`apple,cd321x`) bound to `tps6598x`.
- **NFC (`stockholm`):** `apple-stockholm 1-0c` (`NCI 1.0 controller, manufacturer 0x04, firmware ba0102b2, 5 RF interfaces; parked off`).
- **Camera sensor (`imx248-1820_01`):** `apple-isp 22a000000.isp: ch 0: sensor 0x248, 1 configs, platform 0x1, setfile apple/isp_1820_01XX.dat`.

## Boot & Reboot (`boot`, `reboot`)

Clean 62-package system upgrade followed by `systemctl reboot` completed in 16 s into `7.3.0-22-1-ARCH` (`taint=4` KVM non-architectural vgic only, `failed_units=0`, `0` kernel oops/BUG/WARN):

```text
Linux 7.3.0-22-1-ARCH #1 SMP PREEMPT_DYNAMIC Thu, 24 Dec 2026 04:46:34 +0000 aarch64 GNU/Linux
asahi,system-fw-version: 27.2
asahi,os-fw-version: 13.5
asahi,iboot1-version: mBoot-20457.41.3
asahi,iboot2-version: iBoot-8422.141.2
asahi,m1n1-stage2-version: 1.0.0b21-gb31fa7f6
failed_units=0
```

## Internal Display, Backlight & Keyboard Backlight (`display`, `kbd-backlight`)

```text
card1-eDP-1: status=connected enabled=enabled modes=2560x1600 5120x3200 4268x2668
apple-panel-bl: orig=126 max=394 set100=100 restored=126
kbd_backlight: orig=0 max=255 set64=64 restored=0
```

## GPU Full Clocks, GL / Vulkan / OpenCL & Benchmarks (`gpu`, `bench-cpu`, `bench-gpu`)

- **GPU OPP table (`206400000.gpu`):** 6 active states (`396`, `528`, `720`, `924`, `1128`, `1278` MHz), `7` active cores.
- **OpenGL / GLES (Mesa `27.0.0-devel`, `git-d3ab9bb2a0`):**
  - `EGL 1.5`, `OpenGL ES 3.2`: `Apple M1 (G13G B1)` offscreen FBO clear `(0.25, 0.5, 0.75, 1.0)` readback `[64, 128, 191, 255]` (`PASS`).
  - Desktop `OpenGL 4.6 (Compatibility Profile)`: `Apple M1 (G13G B1)`.
- **Vulkan (`vulkan-aurora`):** `Apple M1 (G13G B1)`, API `1.4.370`, `vendor=0x10005`, `dev=0x8103`.
- **OpenCL (`opencl-aurora`, Rusticl):** `rusticl (OpenCL 3.1)`, `Apple M1 (G13G B1)`, `CU=7`, `1278 MHz`.
- **Geekbench 6.7.1 Preview (Linux/AArch64, on AC `100% Full`, `performance` profile, quiet idle soak before CPU and thermal cooldown between GPU runs, `0` GPU/MMU/DART faults):**
  - **CPU (`bench-cpu`):** `32/32` workloads completed (`rc=0`): https://browser.geekbench.com/v6/cpu/19652826
  - **GPU Vulkan (`bench-gpu`):** `8/8` workloads completed (`rc=0`): https://browser.geekbench.com/v6/compute/7031805
  - **GPU OpenCL Rusticl (`bench-gpu`):** `8/8` workloads completed (`rc=0`): https://browser.geekbench.com/v6/compute/7031810

## CPU Identification, Scaling, Idle, Power Profiles & PMU (`cpu-info`, `cpufreq`, `cpuidle`, `power-profiles`, `perf-pmu`)

```text
Architecture: aarch64, 8 CPUs online (0-7)
policy0 (cpus 0-3, Icestorm-M1): apple-cpufreq schedutil 600000..2064000 kHz; idle=600000 kHz, burst=2064000 kHz
policy4 (cpus 4-7, Firestorm-M1): apple-cpufreq schedutil 600000..3204000 kHz; idle=600000..1056000 kHz, burst=3204000 kHz
powerprofilesctl: performance (3204 MHz), balanced (schedutil 3204 MHz), power-saver (schedutil max 2988 MHz); restored balanced
```

`cpuidle` (`apple_idle`) WFI and CPU PD residency active across all 8 cores:

```text
cpu0: WFI=51906(3s) CPU PD=40830(64s)
cpu1: WFI=22833(1s) CPU PD=28218(67s)
cpu2: WFI=24242(1s) CPU PD=26611(66s)
cpu3: WFI=22862(1s) CPU PD=25976(66s)
cpu4: WFI=38196(2s) CPU PD=27196(64s)
cpu5: WFI=38484(2s) CPU PD=26538(66s)
cpu6: WFI=35136(2s) CPU PD=27617(66s)
cpu7: WFI=31354(1s) CPU PD=25020(67s)
```

Direct `perf_event_open(2)` user-space `cycles` and `instructions` verified on all 8 cores (`apple_icestorm_pmu` type 10, `apple_firestorm_pmu` type 11):

```text
cpu0 (apple_icestorm_pmu, type=10): cycles=792826744 instructions=2749767540 ipc=3.47 PASS
cpu1 (apple_icestorm_pmu, type=10): cycles=839569389 instructions=2767348817 ipc=3.30 PASS
cpu2 (apple_icestorm_pmu, type=10): cycles=840605965 instructions=2767346708 ipc=3.29 PASS
cpu3 (apple_icestorm_pmu, type=10): cycles=839344664 instructions=2767346693 ipc=3.30 PASS
cpu4 (apple_firestorm_pmu, type=11): cycles=444405895 instructions=2767346140 ipc=6.23 PASS
cpu5 (apple_firestorm_pmu, type=11): cycles=446564170 instructions=2767346149 ipc=6.20 PASS
cpu6 (apple_firestorm_pmu, type=11): cycles=441241576 instructions=2767346123 ipc=6.27 PASS
cpu7 (apple_firestorm_pmu, type=11): cycles=444027978 instructions=2767346124 ipc=6.23 PASS
```

## Microphones, Camera & Video Decode (`mics`, `camera`, `video`)

- **Microphones (`mics`):** `AppleJ313Mic` `hw:0,0` (`hpai`) 3-channel `FLOAT_LE` 48 kHz live 1 s capture:
  `ch0: 31956/48000 nonzero (RMS 0.000077)`, `ch1: 31956/48000 nonzero (RMS 0.000077)`, `ch2: 31963/48000 nonzero (RMS 0.000077)`.
- **Camera (`camera`):** `apple-isp` `/dev/video0` 1280x720 NV12 -> 5-frame RGB24 capture via `ffmpeg` (`13,824,000 B`, `min=0 max=255 mean=2.28`, `7,113,373/13,824,000` non-zero bytes, `0` ISP/DART faults).
- **Hardware Video Decode (`video`):** `apple-avd` (`/dev/video12`) via `libva-v4l2request` + `ffmpeg` decoded 30/30 640x480@30 frames (`13,824,000 B` I420) bit-exact against software decode for all 3 codecs (`0` AVD/DART faults):
  - H.264: `PASS` (`sha256` prefix `48341a7771f4314e`)
  - HEVC: `PASS` (`sha256` prefix `929974d02f1beb70`)
  - VP9: `PASS` (`sha256` prefix `4a0df021fdb09917`)

## Wi-Fi, Bluetooth, NFC, Crypto AES, USB & Sensors (`wifi`, `bluetooth`, `nfc`, `crypto-aes`, `usb`, `sensors-aop`)

- **Wi-Fi (`wifi`):** `brcmfmac` `wlan0` (`BCM4378/3`, FW `18.20.383.15.7.8.150`), `5260 MHz`, `-38 dBm`, `1080.8 MBit/s` rx/tx, serving SSH cleanly across boot, 3x `s2idle`, and 3x `deep-sleep`.
- **Bluetooth (`bluetooth`):** `hci_bcm4377` `hci0` `Powered: yes`, `bluetoothctl` LE scan started cleanly (`SetDiscoveryFilter success`, `Discovery started`), survives 3x `s2idle` and 3x `deep-sleep`.
- **Input (`input`):** `spi-hid-apple-of` bound `Apple SPI Keyboard`, `Apple SPI Trackpad`, and `Apple SPI Trackpad Force Click` in live Hyprland Wayland session.
- **NFC (`nfc`):** `apple-stockholm 1-0c` bound (`NCI 1.0`, manufacturer `0x04`, firmware `ba0102b2`, 5 RF interfaces, parked off).
- **Hardware AES (`crypto-aes`):** `apple_aes` SIO AES drivers (`ctr-aes-apple-sio`, `cbc-aes-apple-sio`, `ecb-aes-apple-sio`, priority `150`) `selftest: passed` in `/proc/crypto`.
- **USB / Thunderbolt (`usb`):** `dwc3-apple` + `phy-apple-atc`, 2 Type-C ports (`port0` `usb_power_delivery` 20V/1.5A PD rev 2.0, `port1` PD rev 2.0), 2 Thunderbolt/USB4 domains (`domain0`/`0-0`, `domain1`/`1-0`).
- **AOP Sensors (`sensors-aop`):** `iio:device0` (`aop-sensors-als`) live readings: `in_colortemp_input=3216.99`, `in_illuminance_input=7.09`, RGBC raw `(18, 15, 6, 41)`.

## SMC, Battery & NVMe (`smc`, `battery`, `nvme`)

- **SMC (`smc`):** 9 `hwmon` devices (`macsmc_hwmon` 27 temp / 9 power channels, `macsmc_soc_die`, `macsmc_battery`, `macsmc_ac`, `nvme`, 2x `tas2770`, 2x `tps6598x`), fanless, `Apple SMC power/lid events`, `macsmc-rtc` (`rtc0`) and `apple-pmu-rtc` (`rtc1`, verified across 6 RTC wakes).
- **Battery (`battery`):** `macsmc-battery` (`bq20z451`) `100% Full`, `199` cycles, `44.37 / 49.95 Wh`, `charge_behaviour=[auto]`, `charge_control_{start,end}_threshold=100`, `macsmc-ac` `online=1`.
- **NVMe (`nvme`):** `APPLE SSD AP0256Q` (fw `591.40.3`, `DISC-GRAN=4K`, `DISC-MAX=2T`), 4 MiB write/`fsync`/readback SHA-256 match `PASS`, intact across 3x `s2idle` and 3x `deep-sleep`.

## Secure Enclave & Sleep Sanity (`sep`, plus 3x `s2idle` / 3x `deep-sleep` check)

- **s2idle (`s2idle`):** 3/3 consecutive `rtcwake -d rtc1 -m freeze -s 6` cycles passed (`7.62 s`, `6.95 s`, `6.99 s`; `suspend_stats/success 0->3`, `fail=0`; Wi-Fi, BT, display, NVMe healthy, `failed_units=0`).
- **SEP (`sep`):** `apple_sep 242400000.sep` (`T8103/J313`) ready in `3542 ms`, 12 endpoints (`cntl sbio scrd sse hdcp xars sks xarm hibe pnon skdl stac`), key store open, APFS-resolved xART `.gl` extent (`170` slots, `13` live records, writes ENABLED), `/dev/sep-{attest,bio,bio-rearm,key,pnon}` present, `hw_random=apple-sep` (`quality=1024`, 32-byte `/dev/hwrng` read succeeded).
- **Deep Sleep (`deep-sleep`):** 3/3 consecutive committed `deep` sleeps (`rtcwake -d rtc1 -m mem -s 10`, `SEP power state 0x1000230f at the commit (gate wait 0)`, `boot object resumes 0 -> 1 -> 2 -> 3`, `11.30 s` / `12.01 s` / `11.99 s`, Wi-Fi, BT, GPU warm restart, NVMe, display back cleanly, `failed_units=0`, `0` kernel errors).

## Notes on Unchanged Rows

- Prior verified rows with stronger stress/physical coverage or 27.2 OS stub testing remain untouched (`stub-272` because this machine boots the 13.5 OS stub on 27.2 system fw; `s2idle` and `deep-sleep` which keep the 52/52 and 59/59 + 12h54m overnight 27.2-stub stress runs; `input` which keeps physical 59-contact / 30-palm trackpad coverage; plus `ext-display`, `speakers` speakerguardd-v2, `headphones`, `mic-lid-disconnect`, `capture-privacy-overlay`, `touchid-internal`, `touchid-lid-disable`, `secure-boot` partial, `device-security`, `usb-pd` 2-port simultaneous, `nvram` watchdog, `ane` smoke, `video-enc` AVE 22G74 fix pending newer kernel package, `jpeg`/`scaler` GStreamer plugins, `tb-p2p`, `cam-privacy-led`, `boot-kbd-internal`).
