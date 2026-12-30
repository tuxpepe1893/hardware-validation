# J415 — Sleep (`s2idle`), USB-C Power Delivery (`usb-pd`), and Hardware Parts

- **Board:** MacBook Air 15-inch M2 (`J415` / `apple,j415`, `T8112`, 24 GB LPDDR5)
- **Date:** 2026-12-29
- **Environment:** OS firmware stub `13.5`, system firmware `27.3 beta`, Aura Stage 2 `1.0.0b21-gb31fa7f6`, kernel `7.3.0-22-1-ARCH` (`06e433eff824`, `linux-aurora 7.3.0.aurora22-1`)

## Sleep (`s2idle`) + wake (`s2idle`)

Ran three consecutive RTC-timed `s2idle` cycles (`rtcwake -d rtc1 -m freeze -s 4`):

```text
s2idle_cycle_1: 4.58s OK
s2idle_cycle_2: 5.00s OK
s2idle_cycle_3: 5.00s OK
failed_units=0
```

All three cycles suspended and woke cleanly with 0 failed systemd units and no kernel errors.

## USB-C power delivery (`usb-pd`)

All three `cd321x` USB-PD controllers (`0-0038`, `0-003a`, `0-003f`) bound to `tps6598x`, and all three Type-C ports (`port0..2`) enumerated under `/sys/class/typec/`. On active USB-PD charging:

```text
--- macsmc-ac ---
  type                       Mains
  online                     1
  power_now                  48538635
--- macsmc-battery ---
  type                       Battery
  status                     Charging
  voltage_now                12511000
  current_now                3321000
  power_now                  41549000
  capacity                   62
  model_name                 bq40z651
--- tps6598x-source-psy-0-0038 ---
  type                       USB
  online                     1
  voltage_now                20000000
  current_now                3600000
  usb_type                   C [PD]
--- port1 ---
  data_role                  host [device]
  power_role                 source [sink]
  power_operation_mode       usb_power_delivery
```

Battery charged cleanly from 53% to 62% under a negotiated `20.0 V / 3.6 A` USB-PD contract (`48.5 W` AC input, `41.5 W` battery charge).

## Hardware parts read on this Mac

Verified directly from live `/sys/firmware/apple/adt`, `dmesg`, and sysfs driver bindings on J415 (`m2-8c10g`):

- **Memory (`memory-hynix`):** ADT `/chosen/dram-vendor = "Hynix"` (`dram-vendor-id = 0x06`, `dram-type = "LPDDR5"`, `dram-size = 0x600000000` / 24 GiB).
- **Speaker amplifiers (`sn012776`):** `1-0038`, `1-0039`, `1-003a`, `3-003b`, `3-003c`, `3-003d` (`ti,sn012776`, `ti,tas2764`) all bound to `tas2764`.
- **Headphone codec (`cs42l84`):** `3-004b` (`cirrus,cs42l84`) bound to `cs42l84` (`Cirrus Logic CS42L84, Revision: 36`).
- **USB-C controllers (`cd3217`):** `0-0038`, `0-003a`, `0-003f` (`apple,cd321x`) bound to `tps6598x`.
- **NFC (`stockholm`):** `3-08` (`apple,t8112-stockholm-spmi`) bound to `apple-stockholm` (`NCI 1.0 controller, manufacturer 0x04, firmware 950102d2, 5 RF interfaces; parked off`).
- **Touch ID (`touch-id-13138`):** `spi2.0` (`apple,mesa-fingerprint`) bound to `apple-mesa`.
