# K116s: Wi-Fi 6 GHz, Wi-Fi 7, Thread, security state and processor speed

29 December 2026, MacBook Pro 16-inch M5 Pro (`Mac17,12`), Arch Linux ARM Minimal with Hyprland.

- Kernel `7.4.0-aurora27` (`ec75a78e4884`), default command line. This kernel and its device trees were restored after [the test kernel](20261229-test-k116s-1.md) was removed, and the restored Stage 2 was committed
- Stage 2 `1.0.0b23.2-2-gf9939cd4`, OS firmware 27.2

## Radios

- 6 GHz: with regulatory country US, `iw phy` enables 59 channels from 5925 MHz up, all for passive scanning. A scan found 15 networks on 2.4 GHz, 12 on 5 GHz and none on 6 GHz. No 6 GHz access point was available, so receiving and connecting are not tested.
- Wi-Fi 7: `iw phy` lists no EHT capability and no 320 MHz width.
- Thread: no IEEE 802.15.4 device or `wpan` interface.

## Security state of this install

Secure Boot is disabled (setup mode), kernel lockdown is `none`, and there is no TPM device. Enforcing Secure Boot, boot attestation and the `fwupd` device security report were not tried.

## Processor speed

On the charger, balanced power mode, 18 cores online. Local tools only, no Geekbench run.

| Test | Result |
|---|---|
| 7-Zip benchmark, 1 thread, CPU 0 / 6 / 12 | 8699 / 8801 / 11697 MIPS |
| 7-Zip benchmark, all cores, 3 runs | 175058, 175754, 175146 MIPS |
| OpenSSL SHA-256, 16 KiB blocks, 1 / 18 processes | 3.4 / 57.7 GB/s |
| OpenSSL AES-256-GCM, 16 KiB blocks, 1 / 18 processes | 8.4 / 125.1 GB/s |

Highest temperature right after the load: 102.8 C. Both fans were turning at about 2100 to 2200 rpm.
