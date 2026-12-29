# J704 (Apple MacBook Pro 14" M5, T8142) — USB-PD / MagSafe charging probe on 28 December 2026

system firmware: 27.2

Kernel `7.3.0-1-100-ARCH` + Aura `1.0.0b23.2`. Charger: **Apple 67 W USB-C adapter (model A2518, EMC 3956) via USB-C→MagSafe 3 cable** into the MagSafe port; battery at ~70%, `Charging`, health `Good`.

## power_supply topology

4 PD ports visible: `tps6598x-source-psy-{1-08,1-0a,1-0c,2-0c}` (driver `apple,sn201202x` — USB-C PD controllers) + aggregate `macsmc-ac`/`macsmc-battery`.

## Observed contract (MagSafe port)

| Attribute | Value |
|---|---|
| `tps6598x-source-psy-1-08` | `online=1`, `usb_type=C [PD]`, `voltage_now=20 V`, `current_now=3.26 A`, `current_max=3.26 A` |
| Other 3 PD ports | `online=0`, 0 V/0 A — correct, nothing attached |
| `macsmc-ac` | `online=1`, `input_power_limit=65.2 W`, `power_now≈54.7 W` |
| `macsmc-battery` | `status=Charging`, 70%, `time_to_full≈57 min`, `temp=27.3 °C`, `health=Good`, `capacity_level=Normal` |

## What this verifies

- PD contract negotiation works: 20 V / 3.26 A (≈65 W) negotiated and reported per-port; MagSafe presents through the same PD path (`usb_type=C [PD]`)
- Per-port source detection correct (only the port with the charger reports `online=1`)
- Charging path functional end-to-end (AC → battery, ~50 W into pack)

## Still untested

- `usb-pd` **fast-charge** mode flag — the 67 W adapter negotiated the standard 20 V/3.26 A contract at its limit (≈65.2 W of 67 W); Apple fast charge on this machine requires the 96 W adapter, so fast-charge is **not exercisable with this charger**
- `usb-pd` **power to devices** — needs a bus-powered/self-powered USB-C peripheral
- `magsafe` **green LED** — needs battery near full (~57 min at current rate); amber LED already verified by o1vega on 27.2
