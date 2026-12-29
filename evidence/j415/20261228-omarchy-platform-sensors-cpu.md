# J415 (MacBook Air 15-inch, M2) — Platform, Sensors, CPU Scaling/PMU, SEP, NFC & Parts

- **Board:** `apple,j415` (`apple,t8112` / Apple M2, 8 CPU / 10 GPU cores, 24 GB RAM)
- **Kernel:** `7.3.0-22-1-ARCH` (`linux-aurora 7.3.0.aurora22-1`, pinning `omacom/linux-aurora` `06e433eff824`)
- **Firmware:** OS stub `13.5`, system firmware `27.3 beta`, Aura stage 2 `1.0.0b21-gb31fa7f6`, U-Boot `2026.07-g84382f65f672-dirty`
- **OS:** Arch Linux ARM (Omarchy dev, Hyprland Wayland)
- **Date:** 2026-12-28

All checks below ran live on the default Omarchy boot with zero failed systemd units (`systemctl --failed`: `0`).

## Hardware Parts Read on J415

- **NVRAM NOR flash (`nor-macronix-8m`):** `spi0.0` `manufacturer=macronix`, `jedec_id=c2`, MTD partitions `nvram` (`1048576` B, `erasesize=4096`) and `firmware` (`7340032` B, `erasesize=4096`, 8 MiB total).
- **Internal NVMe (`ssd-ap0512z`):** `APPLE SSD AP0512Z`, firmware `591.40.3`, `transport=apple-nvme`, `500277792768` B (`DISC-GRAN=4096`, `DISC-MAX=2199023255040`).
- **Wireless (`bcm4387`):** PCI `01:00.0` Broadcom `BCM4387` 802.11ax `[14e4:4433]` (rev 07) and `01:00.1` `BRCM4387` Bluetooth `[14e4:5f71]` (rev 07).

## Boot to Desktop (`boot`)

```text
Linux 7.3.0-22-1-ARCH #1 SMP PREEMPT_DYNAMIC aarch64 GNU/Linux
failed_units=0
```

## Internal Display & Backlight (`display`)

```text
/sys/class/drm/card*-eDP-1/status: connected
/sys/class/drm/card*-eDP-1/modes: 2880x1864 (native)
/sys/class/backlight/apple-panel-bl: cur=500 max=500
```

## Wi-Fi (`wifi`)

Driver `brcmfmac` (`brcmfmac_wcc`) bound on `wlan0` (`apple,snake`, PCI `BCM4387` `[14e4:4433]`):

```text
freq: 5240.0
signal: -53 dBm
rx bitrate: 866.6 MBit/s
tx bitrate: 650.0 MBit/s
```

## Keyboard, Trackpad & Force Touch (`input`)

Input devices active under `hid_magicmouse` and `hid_apple_mtp_haptic`, plus keyboard backlight LED (`kbd_backlight`, `max_brightness=255`):

```text
N: Name="Apple MTP keyboard"
N: Name="Apple MTP multi-touch"
N: Name="Apple MTP multi-touch Force Click"
```

## Secure Enclave (`sep`) & Built-in Touch ID (`touchid-internal`)

`apple_sep 25e400000.sep` ready in `3118 ms` with 12 endpoints, key store open, APFS-resolved xART `.gl` extent (`writes ENABLED`), character devices `/dev/sep-{attest,bio,bio-rearm,key,pnon}`, and `apple-sep` active as `hw_random` (`rng_quality=1024`, 32-byte `/dev/hwrng` read succeeded). Touch ID restored 1 enrolled identity surviving reboot, passed unlock preflight, and verified live (`match operation opened`, `match mode 0x88`):

```text
apple_sep 25e400000.sep: SEP platform profile: T8112/J415
apple_sep 25e400000.sep: xART: APFS-resolved .gl extent (base 0x4d4000); 170 slots, 13 live records, max revision 16764, 0 malformed, 0 duplicate, 0 repaired; writes ENABLED
apple_sep 25e400000.sep: ready in 3118 ms: 12 endpoints (cntl sbio scrd sse hdcp xars sks xarm hibe pnon skdl stac), key store open
apple_sep 25e400000.sep: Touch ID: restored 1 enrolled identity/identities; enrolment survived reboot
apple_sep 25e400000.sep: Touch ID: unlock preflight gate passed for user 1000
apple_sep 25e400000.sep: verify: match operation opened (OPERATION_DEVICE_LIST, 1 device(s))
rng_available=apple-sep none
rng_current=apple-sep
rng_quality=1024
dd if=/dev/hwrng bs=32 count=1 -> 32 bytes
```

## SMC (`smc`), Battery (`battery`), and Power Profiles (`power-profiles`)

14 `hwmon` devices bound (`macsmc_hwmon`, `macsmc_soc_die`, `macsmc_battery`, `macsmc_ac`, `nvme`, 6x `tas2764`, 3x `tps6598x`), `Apple SMC power/lid events` input device active, `macsmc-rtc` (`rtc0`) and `apple-pmu-rtc` (`rtc1`, `23d714000.spmi:pmic@e:rtc`) registered. (J415 is fanless; RTC wake was not separately exercised in this session.)

```text
battery.status=Charging
battery.capacity=22
battery.voltage_now=11320000
battery.current_now=176000
battery.power_now=1992000
battery.energy_full=55324200
battery.energy_full_design=65664000
battery.cycle_count=254
battery.charge_control_start_threshold=100
battery.charge_control_end_threshold=100
battery.charge_behaviour=[auto] inhibit-charge force-discharge auto-discharge
ac.online=1
```

`powerprofilesctl list` exposes `performance`, `balanced` (active), and `power-saver` (`CpuDriver: cpufreq`, `Degraded: no`).

## CPU Frequency Scaling (`cpufreq`)

`apple-cpufreq` (`schedutil`) active on both clusters; ambient 3 s sampling covered full idle-to-max range and single-core bursts hit exact hardware max on both clusters:

```text
policy0: driver=apple-cpufreq gov=schedutil min=600000 max=2424000 hwmax=2424000
policy4: driver=apple-cpufreq gov=schedutil min=660000 max=3504000 hwmax=3504000
ambient 3s samples: policy0 min=600000 max=2424000 kHz; policy4 min=660000 max=3504000 kHz
policy0 (cpu0) burst peak=2424000 kHz
policy4 (cpu4) burst peak=3504000 kHz
```

## CPU Performance Counters (`perf-pmu`)

Both hybrid PMUs registered (`apple_blizzard_pmu` type 10 on `cpu0-3`, `apple_avalanche_pmu` type 11 on `cpu4-7`). Direct `perf_event_open(2)` hardware `cycles` and `instructions` verified across all 8 cores:

```text
cpu0 (Blizzard-M2, pmu=10): PASS cycles=18002018 instructions=12000058 ipc=0.67
cpu1 (Blizzard-M2, pmu=10): PASS cycles=18002024 instructions=12000052 ipc=0.67
cpu2 (Blizzard-M2, pmu=10): PASS cycles=18001989 instructions=12000057 ipc=0.67
cpu3 (Blizzard-M2, pmu=10): PASS cycles=18002208 instructions=12000055 ipc=0.67
cpu4 (Avalanche-M2, pmu=11): PASS cycles=16158108 instructions=12000050 ipc=0.74
cpu5 (Avalanche-M2, pmu=11): PASS cycles=16145824 instructions=12000052 ipc=0.74
cpu6 (Avalanche-M2, pmu=11): PASS cycles=16161420 instructions=12000053 ipc=0.74
cpu7 (Avalanche-M2, pmu=11): PASS cycles=16173198 instructions=12000047 ipc=0.74
```

## AOP Sensors (`sensors-aop`)

All 6 AOP IIO sensor devices live and returning physical readings:

```text
iio:device0 name=aop-sensors-als (in_colortemp_input=2773.53, in_illuminance_input=44.37)
iio:device1 name=aop-sensors-als-temp (in_temp_input=24250)
iio:device2 name=aop-sensors-las (in_angl_raw=97)
iio:device3 name=aop-sensors-accel (x=-1502, y=25982, z=-60335)
iio:device4 name=aop-sensors-devmotion6 (quaternion=1051716032 -216100896 -10521065 -2161811)
iio:device5 name=aop-sensors-gyro (x=4000, y=20000, z=16000)
```

## NFC (`nfc`)

```text
apple-stockholm 3-08: NCI 1.0 controller, manufacturer 0x04, firmware 950102d2, 5 RF interfaces; parked off
```
