# J413 (MacBook Air 13" M2, T8112, fw 27.2) USB bootloader keyboard (`boot-kbd-usb`) check

Hands-on verification of a standard USB Boot Protocol keyboard (`HP KU-0316`, `03f0:0024`, USB 1.1 Low-Speed 1.5 Mbps, `bInterfaceClass=3, bInterfaceSubClass=1, bInterfaceProtocol=1`) behind a USB-C dock/hub (`05e3:0610` Genesys Logic USB 2.0 Hub + `1d5c:7102` Fresco Logic Billboard + `05e3:0626` USB 3.0 Hub + `0b95:1790` ASIX AX88179 Ethernet) in GRUB `2.14-5` on `apple,j413` (fw `27.2`, Aura `1.0.0b23.2`, kernel `7.3.0-12-aurora`). Tracked in [u-boot#172](https://github.com/aurora-silicon/u-boot/issues/172).

## Findings

1. **Stock `uboot-aurora 2026.07.aurora16-3` (`2026.07-aurora-src.20261223153824-ge42101402032`):**
   - USB keyboard gave no response in GRUB (no cursor keys, no Num Lock).
   - Linux `/sys/firmware/devicetree/base/bootstage/` recorded `mtpkbd ready -> main_loop -> efi_install_fdt` with no `usb_start` or `usb_kbd` mark, because `apple_typec_late_init()` (`arch/arm/mach-apple/board.c:2201`) clears `preboot="usb start"` once `mtpkbd start` succeeds, and `apple_m1_defconfig` builds with `CONFIG_BOOTDELAY=0` and `CONFIG_ENV_IS_NOWHERE=y`.
   - Built-in keyboard continued to work in GRUB; Linux enumerated `03f0:0024` behind `05e3:0610` cleanly.

2. **Diagnostic one-shot U-Boot trial (`origin/main` `0a7f04607de`, keeping `preboot="usb start"`):**
   - `bootstage` confirmed `usb_start` ran for `1.59 s` before `efi_install_fdt`, but `usb_kbd` never registered:
     ```text
     3: mtpkbd ready         10636.112 ms
     2: main_loop            10636.528 ms
     1: usb_start            10637.228 ms
     0: efi_install_fdt      12227.346 ms
     ```
   - In GRUB on that trial boot, the HP KU-0316 behind the Genesys Logic hub still had no cursor keys or Num Lock.
   - All hub/USB devices (`05e3:0610`, `1d5c:7102`, `03f0:0024`, `05e3:0626`, `0b95:1790`) survived handoff into Linux cleanly (`0` failed units).
   - Stock Stage 2 (`0c0fb9091c8c70bc...`, `uboot-aurora 2026.07.aurora16-3`) was restored and verified byte-identically afterward.
