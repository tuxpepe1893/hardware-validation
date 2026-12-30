# J614s external displays, audio, USB4 NVMe and APFS on Omarchy (Arch Linux ARM), 2026-12-29

MacBook Pro 14" M4 Pro (`j614s`, 12-core CPU, 48 GB RAM). Sanitized: usernames,
hostnames, serial numbers and local paths are left out.

## Identity

| Item | Value |
| --- | --- |
| System | Arch Linux ARM with Omarchy (`omarchy-dev 4.6.0.r9917.g115a307-1`, `omarchy-mac 0.2.14-6`, `omarchy-mac-boot 20261219-1`) |
| Compositor | Hyprland 0.57.2 (upstream 0.57.2, commit `11cbc6c577b84ffb1edf4df3fc5b6128c3ae6947`) |
| Kernel | `linux-aurora 7.3.0.aurora22-1` = `06e433eff82483c8dfcc2b41e2780637d8b3050c`, `7.3.0-22-1-ARCH` |
| Aura | stage 1 `1.0.0b21`, stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`) |
| Firmware | OS FW 26.6.2 |
| Mesa | `mesa-aurora 1:27.0.0_devel.20261220.243657.d3ab9bb2a08-3` |

Tests ran with the internal `eDP-1` (`3024x1964@120`, `XRGB8888`, `cm=edid`)
active. No kernel, cmdline or config changes were made. External hardware:
Dell U3421WE on USB-C DisplayPort (`DP-1`), an RTK FHD 1920x1080 monitor on
native HDMI (`HDMI-A-1`), and a SATECHI USB4 NVMe enclosure (`ASM2464PD`)
with a WD_BLACK SN850X 2000GB.

## Multiple external displays

Three outputs were active simultaneously:

| Output | Sink | Mode | Format | DRM state |
| --- | --- | --- | --- | --- |
| `eDP-1` | Apple Panel | `3024x1964@120` | `XRGB8888` | connected, enabled, DPMS On |
| `DP-1` | Dell U3421WE | `3440x1440@59.973` | `XRGB8888` | connected, enabled, DPMS On |
| `HDMI-A-1` | RTK FHD | `1920x1080@60` | `XRGB8888` | connected, enabled, DPMS On |

Hyprland reported all three monitors `disabled: false`, `dpmsStatus: true`,
each on an active workspace (1, 14 and 31 at capture). Both external ports
were active at the same time, which is the M4 Pro maximum of two external
displays (`https://support.apple.com/en-us/121553`). `DP-2`, `DP-3` and
`USB-1` remained disconnected/disabled.

The RTK FHD EDID is a 128-byte base block only (no CEA extension), native
`1920x1080@60`, with no VRR and no HDR; `hdmi-hfr` was not testable with it.

## Display audio

- USB-C DisplayPort: ALSA card 9 `USBC` (`apple_dcp - Apple USB-C DisplayPort`,
  `Apple USB-C DisplayPort audio`) and PipeWire sink
  `alsa_output.platform-audio-controller-2.HiFi__HDMI1__sink`, stereo 48 kHz
  PCM, sink showing `DELL U3421WE`. A 0.7 s 440 Hz stereo 48 kHz WAV was played
  with `aplay -D plughw:9,0` and again through PipeWire (`pw-play`), both
  `rc=0`, and the owner heard the tone at the Dell. The `DP-1` base EDID has no
  CEA audio block, yet the DCP exposes the sink and PCM playback works.
- HDMI: ALSA card 8 `HDMI` (`apple_dcp - Apple HDMI`) and PipeWire sink
  `alsa_output.platform-audio-controller-1.HiFi__HDMI1__sink`, stereo 48 kHz
  PCM.
- The owner switched playback across all four outputs (internal speakers,
  Jabra Link 370 USB, Dell USB-C DisplayPort and the HDMI monitor) during the
  session and heard audio from each. No DCP audio errors appeared in the
  kernel log.

## USB

- The USB-C data path enumerated a 10 Gb/s xHCI root hub with a 5 Gb/s
  Microchip hub (`0424:5906`), a Realtek RTL8153 (`0bda:8153`) at 5000 M
  (device present, no Ethernet carrier at test time) and a 4-port USB 3 hub
  (`0bda:0411`).
- The USB 2 companion hub (`0424:2906`, 480 M) carried the Logitech BRIO
  (`046d:085e`), Jabra Link 370 (`0b0e:24ae`), a USB receiver, a keyboard and
  the hub feature controller. All devices were authorized.
- Separately, the SATECHI USB4 enclosure enumerated on the USB4/Thunderbolt
  domain (below).

## USB4 NVMe

- Enclosure: SATECHI USB4 NVMe SSD Pro Enclosure (`Sariana LLC`, generation 4,
  authorized), ASM2464PD bridges `1b21:2463` at `0001:01:00.0` and
  `0001:02:00.0`; USB4 link `2` lanes RX/TX at `10.0 Gb/s` each.
- PCIe tunnel: NVMe `0001:03:00.0` (`15b7:5030`, `nvme` driver) linked at
  `16.0 GT/s PCIe` x2 (max x4); `nvme1n1` is a WD_BLACK SN850X 2000GB,
  firmware `620331WD`, `3907029168` sectors (1.8 TiB), 13 queues (12 I/O).
- Direct read checksum: two runs of
  `dd if=/dev/nvme1n1 bs=1M count=64 iflag=direct status=none | sha256sum`
  returned the same digest both times:

  `bf0a633361b2c51499bc9e86cd4326c79682488c448e4cbd137bc4d8189c0a46`

  No writes were made. The kernel logged `of_irq_parse_pci: failed with rc=-22`
  for `0001:02:00.0` and `0001:03:00.0` at enumeration, but the NVMe probed and
  read without I/O errors.
- APFS: the second partition of `nvme1n1` contains APFS. With
  `apfs-fuse-git r101.66b86bd-3`, `apfsutil` read Volume 0 (`FileVault: No`,
  no snapshots, 630,611,812,352 bytes consumed) and `apfs-fuse` mounted it
  read-only at a temporary mountpoint (`rc=0`, 588 GiB used, 1.3 TiB free, two
  top-level entries readable). It was unmounted immediately after the check;
  nothing was written or left mounted.

## HDCP

DRM connector properties on `card1`: `DP-1` (ID 102, Dell U3421WE) and
`HDMI-A-1` (ID 92, RTK FHD) both expose `Content Protection` (Undesired 0 /
Desired 1 / Enabled 2) and `HDCP Content Type` (Type0 0 / Type1 1); `eDP-1`
has no HDCP properties. Both started at `Content Protection=0`, type 0.

Hyprland held DRM master while running, so the test switched to TTY2 for the
KMS ioctls, then restored TTY1. Timestamps from the KMS property reader:

```text
16:45:23.182 SET_MASTER ok
16:45:23.182 DP-1 connector 102 initial CP=0 type=0
16:45:24.757 DP-1 type0: Desired -> 2 in 1.405s
16:45:25.063 DP-1 type0 restore CP=0
16:45:26.184 DP-1 type1: Desired -> 2 in 0.953s
16:45:26.490 DP-1 type1 restore CP=0
16:45:26.502 HDMI-A-1 connector 92 initial CP=0 type=0
16:45:32.293 HDMI-A-1 type0: Desired -> 2 in 5.624s
16:45:32.600 HDMI-A-1 type0 restore CP=0
16:45:42.807 HDMI-A-1 type1: Desired -> 1 in 10.040s
16:45:43.113 HDMI-A-1 type1 restore CP=0
16:45:43.124 DROP_MASTER ok
```

Kernel log in the same window:

```text
16:45:24 apple-dcp 602e00000.dcp: HDCP: encrypted, type 0
16:45:26 apple-dcp 602e00000.dcp: HDCP: encrypted, type 1
16:45:32 apple-dcp 3a2e00000.dcp: HDCP: encrypted, type 0 (repeater)
16:45:37 apple-dcp 3a2e00000.dcp: HDCP: authentication failed at write DP_HDCP_2_2_REG_V_OFFSET: -1
16:45:42 apple-dcp 3a2e00000.dcp: HDCP: authentication failed at write DP_HDCP_2_2_REG_V_OFFSET: -1
```

`DP-1` authenticated both Type 0 and Type 1 and enabled encryption. `HDMI-A-1`
authenticated Type 0, but the RTK FHD monitor did not complete Type 1 (property
stayed `Desired=1`; kernel reported the HDCP 2.2 register write failure), i.e.
the sink is Type 0-only. All properties were restored to `Content Protection=0`;
`SET_MASTER` succeeded on TTY2 and `DROP_MASTER` ran before returning to
Hyprland.

The same HDMI-A-1 test was repeated with two Dell monitors:

- Dell U3421WE over native HDMI (`3440x1440@59.973`): both types completed and
  the kernel logged
  ```text
  17:18:28 apple-dcp 3a2e00000.dcp: HDCP: encrypted, type 0 (repeater)
  17:18:34 apple-dcp 3a2e00000.dcp: HDCP: encrypted, type 1 (repeater)
  ```
- Dell U2518D over HDMI (`2560x1440@59.951`):
  ```text
  17:24:19.675 HDMI-A-1 connector 92 status=connected enabled=enabled
  17:24:19.675 SET_MASTER ok
  17:24:19.675 initial CP=0 type=0
  17:24:26.163 type0: Desired -> 2 in 6.319s
  17:24:26.470 type0 restore CP=0
  17:24:36.663 type1: Desired -> 1 in 10.026s
  17:24:36.970 type1 restore CP=0
  17:24:37.282 final CP=0 type=0
  17:24:37.282 DROP_MASTER ok
  ```
  Kernel in the same window:
  ```text
  17:24:26 apple-dcp 3a2e00000.dcp: HDCP: encrypted, type 0 (repeater)
  17:24:32 apple-dcp 3a2e00000.dcp: HDCP: authentication failed at read DP_HDCP_2_2_REG_RXSTATUS_OFFSET: -110
  ```
  Type 1 stayed `Desired=1`; the U2518D is a Type 0-only sink.

HDMI Type 0 authenticated on all three HDMI sinks (Dell U3421WE, Dell U2518D and
the RTK FHD), and HDMI Type 1 succeeded on the Dell U3421WE; Type 1 failure on
the RTK FHD and Dell U2518D is sink-side. Properties were restored to 0 after
every run, `DROP_MASTER` ran on TTY2, and Hyprland regained the outputs.

## HDMI-CEC

`/dev/cec0` exists (`crw-rw---- root:video`); the adapter requires root or the
`video` group. With `cec-ctl` run as root:

```text
Driver Name                : apple-dcp
Adapter Name               : 3a2e00000.dcp
Capabilities               : 0x0000034e
Available Logical Addresses: 4
DRM Connector Info         : card 1, connector 92
Physical Address           : 1.0.0.0
CEC Version                : 2.0
Vendor ID                  : 0x000c03 (HDMI)
Logical Addresses          : 1 (Allow RC Passthrough)
  Logical Address          : Not Allocated
```

- `cec-ctl -d /dev/cec0 --playback -S` did not allocate a logical address; it
  was still polling when the 25 s timeout hit. Kernel log:
  `cec-3a2e00000.dcp: polling for LA 4 failed with tx_status=0x00a0` (and
  retries for LA 8/11/12/13). `cec-ctl -d /dev/cec0 -S` showed an empty
  `Topology:` and `Logical Address: Not Allocated`.
- `cec-ctl -d /dev/cec0 -t 0 --give-device-vendor-id` printed
  `Transmit from Unregistered to TV (15 to 0): GIVE_DEVICE_VENDOR_ID (0x8c)`
  and returned `rc=0`; no reply arrived.
- `cec-ctl -d /dev/cec0 -C` cleared the adapter (`OSD Name: ''`, `Logical
  Addresses: 0`), `rc=0`.

The same test was repeated with the RTK FHD monitor replaced by a 2013 Sony TV
(`SNY` / `SONY TV`, model `56322`, `1920x1080@60`, base EDID only) on the same
`HDMI-A-1` port, with BRAVIA Sync (`HDMI control`) enabled on the TV. The TV
was detected and driven at `1920x1080@60`, but CEC behaviour was unchanged:
`cec-ctl -d /dev/cec0 --playback -S` timed out (`rc=124`), `Logical Address:
Not Allocated`, topology empty, queries to LA 0 (vendor ID, OSD name, power
status, physical address) timed out (`rc=124`), and the kernel logged the same
`polling for LA 4/8/11/12/13 failed with tx_status=0x00a0`; `cec-ctl -C`
cleared cleanly (`rc=0`).

Both the RTK FHD monitor and the Sony TV failed to answer CEC polling
(`tx_status=0x00a0` = `MAX_RETRIES | TIMEOUT`, no ACK on the bus); live ACK/RX
and logical-address allocation could not be demonstrated on either sink. A
third run with the Dell U3421WE on HDMI-A-1 behaved identically (timeout,
empty topology, no ACK). The adapter itself registers, reads physical address
`1.0.0.0` and transmits without driver errors, so the row is recorded as
`partial`.

## Health and limits

- 0 kernel Oops/BUG/WARNING/Call Trace; 0 failed systemd units.
- During the first sweep Hyprland reported all three monitors active (`eDP-1`
  `3024x1964@120`, `DP-1` `3440x1440@59.973`, `HDMI-A-1` `1920x1080@60`,
  `XRGB8888`, `dpmsStatus: true`); after the later HDMI runs `eDP-1` and
  `HDMI-A-1` (Dell U2518D `2560x1440@59.951`) were active. `Content Protection`
  was restored to `0`, and the APFS partition was not mounted.
- Not demonstrated: HDMI-CEC live ACK/RX or logical-address allocation (failed
  on both the RTK FHD monitor and a 2013 Sony TV with BRAVIA Sync enabled);
  HDMI-HFR (the RTK monitor is 1080p60); HDCP after suspend; NVMe
  suspend/resume, physical replug or writes; APFS writes (read-only
  `apfs-fuse` only).
