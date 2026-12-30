# K116s: USB-C charging settles quickly with Apple's charger, slowly with a small one

29 December 2026, MacBook Pro 16-inch M5 Pro (`Mac17,12`), Arch Linux ARM Minimal with Hyprland 0.57.2.

- Kernel `7.4.0-aurora27` (`ec75a78e4884`), Stage 2 `1.0.0b23.2-2-gf9939cd4`, OS firmware 27.2
- One small USB-C charger: 5, 9, 12 and 15 V at 3 A, 20 V at 2.25 A (45 W), and two programmable ranges. MagSafe unplugged, battery at 91%
- "Settled" means `tps6598x-source-psy-*/online` = 1 at 20 V for at least 8 seconds without a break, unless the table says otherwise

## Small charger

Once it settles, charging is fine: 20 V, about 2.4 to 2.7 A and up to 35 W into the battery, with no break in 20 seconds. Until then the 20 V contract is made and lost over and over, the battery drains, and `macsmc-ac` reads 0.

| Time | Port | Time until it settled |
|---|---|---|
| 20:52 | right (`2-0c`) | not within the 20 seconds measured |
| 21:08 | left, next to MagSafe (`1-0c`) | about 2 s |
| 21:09 | right | about 4 s |
| 21:10 | right | about 80 s, without anybody touching the plug |
| 21:13 | right | 32.7 s |
| 21:14 | right | not within 45 s |
| 21:15 | left (`1-0c`) | 1.9 s |
| 21:16 | left (`1-0c`) | 34.5 s |

Three of these eight settled within 5 seconds. Both sides are affected. The direction of the plug was not recorded for each run.

## What the loop looks like

The same steps repeat about every 1.9 seconds. The SMC chooses 20 V and loses it about 0.6 seconds later, by turns with cause `0x100008000` and `0x100000000`:

```text
21:10:37.559 WinIdx 2 ... pdo4 45000mW 20000mV 2250mA
21:10:38.152 Elec Cause 0x100008000
21:10:38.153 WinIdx 2 ... pdo-1 14250mW 5000mV 3000mA
21:10:38.632 WinIdx 2 ... pdo4 45000mW 20000mV 2250mA
21:10:39.236 Elec Cause 0x100000000
21:10:39.237 WinIdx -1 ... 0mW 0mV 0mA
21:10:39.436 WinIdx 2 ... pdo4 45000mW 20000mV 2250mA
```

- The quick plug-ins on both sides go through the same loop once or twice before they settle.
- `sn201202x` logs "plug gone without an event" and "plug present without an event" during the loop, and `dwc3-apple` logs "No USB3 device PHY: gadget at high speed". Both also appear in plug-ins that settle.
- The even timing speaks against a loose plug.
- [linux#8854](https://github.com/aurora-silicon/linux/issues/8854) (J714c, through a hub) looks similar, but its cause values differ (`0x208000`, `0x200000`, `0x80000`), and there is no hub here.

## Apple's power brick

The MacBook's own power brick over a USB-C to USB-C cable, which gave 20 V at 3 A (60 W):

| Time | Port | Time until it settled |
|---|---|---|
| 21:19 | right (`2-0c`) | 5.0 s, 20 V lost once |
| 21:20 | right | 0.4 s |
| 21:20 | left (`1-0c`) | 0.4 s |
| 21:20 | other left (`1-0a`) | at once |

Four of four held, and the battery charged at about 48 W on the last port. The causes `0x100008000` and `0x100000000` did not appear in any of these runs.

So under Aurora the loop belongs to the small charger or its cable, together with this Mac. Whether the cable matters is not known (it was not kept the same on purpose). More than 60 W over USB-C was not tested.

## The small charger in macOS

The same evening on the same Mac: macOS 27.3.1 (`26C91`), system firmware `20457.61.4`, MagSafe unplugged, battery at 93%. macOS writes the same SMC messages to its system log (`log show`), so the two can be compared line by line. Power source and adapter were also read about four times a second.

| Time | Port | From the first 5 V to 20 V | 20 V held until unplugged |
|---|---|---|---|
| 21:36:06 | right (`Port-USB-C@3`) | 0.2 s | 46 s |
| 21:36:59 | right | 0.1 s | 52 s |
| 21:38:06 | left, next to MagSafe (`Port-USB-C@1`) | 0.1 s | 50 s |
| 21:39:03 | left, next to MagSafe | 0.1 s | 52 s |

Four of four settled at once, and 20 V was never lost. The power source changed eight times in all: once for each plug-in and once for each unplug. Each of the two ports counted two connections.

```text
21:38:05.957 Elec Cause 0x0
21:38:05.957 WinIdx 0 ... pdo-1 14250mW 5000mV 3000mA
21:38:06.058 Elec Cause 0x0
21:38:06.058 WinIdx 0 ... pdo4 45000mW 20000mV 2250mA
21:38:06.545 Elec Cause 0x4000008020
21:38:06.546 WinIdx 0 ... pdo4 45000mW 20000mV 2250mA
```

- The charger offers the same list in macOS, and the SMC chooses the same 20 V at 2.25 A.
- The causes from the loop, `0x100008000` and `0x100000000`, never appear. Under Aurora even the quick plug-ins went through the loop once or twice.
- This points to how Aurora handles this charger, rather than to a faulty charger or port.
- The cable was the same one as in the Aurora runs with this charger, as the tester reports.
- Limits: four plug-ins, two of the three ports.

## Powering a phone

A phone on the other left port (`1-0a`) for 30 seconds, while the Mac charged on `1-0c`: the Mac was the power source with a USB Power Delivery contract in 60 of 60 readings, the phone appeared as a USB 2 device, and the Mac kept charging. The phone showed that it was charging. The power going to it was not measured.
