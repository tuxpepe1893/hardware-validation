# J415 — Apple Type-C Retimer (`atcrt`) Live Hardware Read

- **Board:** MacBook Air 15-inch M2 (`J415` / `apple,j415`, `T8112`, 24 GB LPDDR5)
- **Date:** 2026-12-30
- **Environment:** OS firmware stub `13.5`, system firmware `27.3 beta`, Aura Stage 2 `1.0.0b21-gb31fa7f6`, kernel `7.3.0-22-1-ARCH` (`06e433eff824`, `linux-aurora 7.3.0.aurora22-1`)

## USB-C signal chips — Apple Type-C retimer (`atcrt`) × 2

Both `atcrt` nodes enumerate on `i2c-2` (`/soc/i2c@235018000`) at `0x18` (`atcrt0`) and `0x19` (`atcrt1`):

```text
/sys/bus/i2c/devices/2-0018: modalias=of:NretimerT(null)Capple,t8112-atcrtCapple,atcrt
/sys/bus/i2c/devices/2-0019: modalias=of:NretimerT(null)Capple,t8112-atcrtCapple,atcrt
```

Each retimer powers on dynamically when a cable or partner attaches to its USB-C port. With a USB-C cable attached to port 1 (`0-0038`) and port 2 (`0-003f`) unplugged, read-only I2C block reads over `/dev/i2c-2` and via the prototype `phy-apple-atcrt` driver (`aurora-silicon/linux#9175`) returned:

```text
[ 5895.362676] apple-atcrt 2-0018: id 05ac:2200 fw AppleRetimerTypeCFirmware-326~12843__2026-10-28-21:09:14-PDT

/sys/bus/i2c/devices/2-0018 (USB-C attached):
  online             1
  vendor_id          0x05ac
  device_id          0x2200
  firmware_version   AppleRetimerTypeCFirmware-326~12843__2026-10-28-21:09:14-PDT
  phy_version        262.3431060007000000.497|26.2.0.0|date:2026 10 28|chip_revision_b1
  panic              0
  panic_status       0x0000000000000028
  fw_digest          83b9fef7cd8f369fa9215738102d8314

/sys/bus/i2c/devices/2-0019 (unplugged):
  online             0
  register reads     -ENXIO (powered off)
```
