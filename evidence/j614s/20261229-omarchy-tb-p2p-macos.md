# J614s Thunderbolt peer-to-peer networking with a stock M5 Pro MacBook Pro (macOS), 2026-12-29

MacBook Pro 14" M4 Pro (`j614s`, T6040) running Aurora, connected by a direct
Thunderbolt cable to a stock MacBook Pro 14" M5 Pro (`Mac17,9`, `j714s`) running
macOS. Sanitized: usernames, hostnames, serial numbers and local paths are left
out.

## Identity

| Item | Value |
| --- | --- |
| Linux Mac | MacBook Pro 14" M4 Pro (`j614s`, T6040), Arch Linux ARM with Omarchy Mac |
| Peer | Stock MacBook Pro 14" M5 Pro (`Mac17,9`, `j714s`), macOS, unmodified, firewall active |
| Kernel | `linux-aurora 7.3.0.aurora22-1` = `06e433eff82483c8dfcc2b41e2780637d8b3050c`, `7.3.0-22-1-ARCH` |
| Aura | stage 1 `1.0.0b21`, stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`), U-Boot `2026.07-g84382f65f672-dirty` |
| Firmware | OS FW 26.6.2 |

Direct Thunderbolt cable, no hub or dock. The macOS peer was not modified and no
software was installed on it; its firewall was active. It ran only the built-in
`ping`, `ping6`, `nc` and `dd` commands in Terminal. Linux used its automatic
link-local addresses; no static IP or other config change was made.

## Enumeration and link

Linux `/sys/bus/thunderbolt/devices/`:

- `1-1`: `vendor_name='Apple Inc.'`, `device_name='Mac17,9'`,
  `rx_speed=10.0 Gb/s`, `tx_speed=10.0 Gb/s`, `rx_lanes=2`, `tx_lanes=2`,
  `maxhopid=15`
- `1-1.0`: driver `thunderbolt_net`, netdev `thunderbolt0`
  (`UP,LOWER_UP`, MTU 1500, speed 20000 Mb/s)
- kernel: `thunderbolt 1-1: new host found, vendor=0xa27 device=0xa` and
  `thunderbolt 1-1: Apple Inc. Mac17,9`

Addresses: Linux `169.254.219.104/16`, `fe80::5545:d16c:b700:3d90/64`.
The macOS peer had `169.254.162.252` and `fe80::1e:6e57:16a6:f059` on
Thunderbolt Bridge (both resolved from mDNS on `thunderbolt0`).

## Connectivity

| Direction | Protocol | Sent / received | Loss | RTT min/avg/max |
| --- | --- | --- | --- | --- |
| Linux to macOS | IPv4 | 5 / 5 | 0% | 0.182 / 0.255 / 0.382 ms |
| Linux to macOS | IPv6 link-local | 5 / 5 | 0% | 0.161 / 0.219 / 0.274 ms |
| macOS to Linux | IPv4 | 5 / 5 | 0% | not recorded |
| macOS to Linux | IPv6 link-local | 5 / 5 | 0% | not recorded |

UFW was active on Linux (default deny incoming); it already allowed ICMP echo
and TCP port 53317, which the throughput test used. The macOS firewall was
active as well, so both TCP tests were initiated from macOS; no firewall rule
was changed on either Mac.

## Throughput

Neither side had iperf3 (stock macOS; Linux not installed). Per direction, one
4 GiB TCP stream on port 53317, measured on Linux with a Python socket server;
macOS used built-in `dd` and `nc`.

| Direction | macOS command | Bytes | Time | Throughput |
| --- | --- | --- | --- | --- |
| macOS to Linux | `dd if=/dev/zero bs=1m count=4096 \| nc 169.254.219.104 53317` | 4294967296 | 12.094 s | 2.84 Gbit/s (355.1 MB/s) |
| Linux to macOS | `nc 169.254.219.104 53317 > /dev/null` | 4294967296 | 4.962 s | 6.92 Gbit/s (865.6 MB/s) |

Both directions ran below the 20 Gb/s link speed; the stock macOS
`dd`/`nc` userland is the likely bottleneck for the single stream, not the link.
The link stayed up for the whole session with no Gen2/3 link errors and no host
disconnects; `thunderbolt0` ended with 0 RX and 0 TX errors.

Linux logged the same one-time message as the earlier j713 receipt:
`TCP: thunderbolt0: Driver has suspect GRO implementation, TCP performance may
be compromised.` No other Thunderbolt, USB4 or ACPI warnings appeared.

## Scope

Covered: an awake direct link plugged in once with both Macs running;
IPv4 and IPv6 link-local ping in both directions; TCP throughput in both
directions against stock macOS. Not covered: sleep/wake with the link up,
replug recovery, static IP or DHCP, multiple streams or iperf3, and the j714s
peer under Aurora (it ran stock macOS, so its own board row is untouched).
