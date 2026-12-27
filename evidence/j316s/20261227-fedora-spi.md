# J316s internal keyboard on the saved Fedora 45 boot

**Initialization passed** on 27 December 2026 at 00:05 AEDT. Boot `b0097223` paired a successful [U-Boot SPI selection](https://github.com/aurora-silicon/u-boot/pull/140) with a live Linux keyboard on the headless 16-inch M1 Pro. Both OS and system firmware reported 27.2.

| Component | Observed on this boot |
| --- | --- |
| Linux | [97e6863748ac](https://github.com/aurora-silicon/linux/commit/97e6863748acd7516f61c81fd59a2125e1e99534), 7.3.0-89.fc45.aurora.aarch64 |
| Aura | 1.0.0b23.1-1-g839d6986 |
| U-Boot | 2026.07-aurora-src.20261222181240-gd1c688d19b53, Fedora -34 |
| Kernel SHA-256 | `36e619003764e753742f641ab263de80032484e98cc5f94ee6da10ddb89ed4e7` |
| Stage 2 SHA-256 | `ed5469b17af31ae5020ee0e38abcb7b896539a6596f3550d98b61ffd0ee0acdc` |

The release and Stage 2 match the [previous saved installation](20261225-272-secure-boot-enforce.md). Both device tree version aliases agreed. The [earlier U-Boot](20261221-saved-boot-keyboards.md) lacked the SPI selection marker.

| Device tree bootstage marker | Time in microseconds |
| --- | ---: |
| spikbd stdin | 19,992,759 |
| main_loop | 19,993,381 |
| efi_install_fdt | 20,005,213 |

Each of the first two marks occurred once and was a timestamp. U-Boot selected SPI input 622 microseconds before its main loop. Two Linux snapshots found one Apple SPI Keyboard, input6 on bus 001c, with a live event node. Its SPI device path matched exactly one registration in the kernel journal for this boot. The Enter, A, Z and Space capability bits were present. No input events were read.

The saved kernel remained running throughout. The boot ID matched on return, boot success was set, the next entry was empty, SELinux was enforcing and there were zero failed units. No restart or changes to the machine were needed.

**Scope.** No wired keyboard or USB keyboard marker was present. HDMI, all six DP connectors and eDP reported disconnected. Wired initialization and physical navigation in U-Boot and GRUB remain open in [#164](https://github.com/aurora-silicon/hardware-validation/issues/164).
