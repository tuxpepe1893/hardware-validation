# Chips

[Back to the board](README.md) · [GPUs](GPUs.md) · [Boards](Boards/README.md)

Every Apple silicon chip the project targets. Generated from `chips.yml` by `tools/hv render`; every value has a source (details per chip below). soc = the kernel DT SoC id.

| Chip | SoC | Year | CPU (max clocks) | GPU | Neural Engine | Memory | Macs |
|---|---|---|---|---|---|---|---|
| [M1](#m1) | T8103 | 2020 | 4P + 4E (3.2/2.06 GHz) | [G13G](GPUs.md#g13g) AGX2, 7/8 cores | 16-core |  | [j313](Boards/j313.md), [j293](Boards/j293.md), [j274](Boards/j274.md), [j456](Boards/j456.md), [j457](Boards/j457.md) |
| [M1 Pro](#m1-pro) | T6000 | 2021 | 8P + 2E (3.23/2.06 GHz) | [G13X](GPUs.md#g13x) AGX2, 14/16 cores | 16-core | LPDDR5 200 GB/s | [j316s](Boards/j316s.md), [j314s](Boards/j314s.md) |
| [M1 Max](#m1-max) | T6001 | 2021 | 8P + 2E (3.23/2.06 GHz) | [G13X](GPUs.md#g13x) AGX2, 24/32 cores | 16-core | LPDDR5 400 GB/s | [j314c](Boards/j314c.md), [j316c](Boards/j316c.md), [j375c](Boards/j375c.md) |
| [M1 Ultra](#m1-ultra) | T6002 | 2022 | 16P + 4E (3.23/2.06 GHz) | [G13X](GPUs.md#g13x) AGX2, 48/64 cores | 32-core | 800 GB/s | [j375d](Boards/j375d.md) |
| [M2](#m2) | T8112 | 2022 | 4P + 4E (3.5/2.42 GHz) | [G14G](GPUs.md#g14g) AGX2, 8/10 cores | 16-core | LPDDR5 100 GB/s | [j413](Boards/j413.md), [j473](Boards/j473.md), [j415](Boards/j415.md), [j493](Boards/j493.md) |
| [M2 Pro](#m2-pro) | T6020 | 2023 | 8P + 4E (3.5/2.42 GHz) | [G14X](GPUs.md#g14x) AGX2, 16/19 cores | 16-core | 200 GB/s | [j414s](Boards/j414s.md), [j416s](Boards/j416s.md), [j474s](Boards/j474s.md) |
| [M2 Max](#m2-max) | T6021 | 2023 | 8P + 4E (3.5/2.42 GHz) | [G14X](GPUs.md#g14x) AGX2, 30/38 cores | 16-core | 400 GB/s | [j414c](Boards/j414c.md), [j416c](Boards/j416c.md), [j475c](Boards/j475c.md) |
| [M2 Ultra](#m2-ultra) | T6022 | 2023 | 16P + 8E (3.5/2.42 GHz) | [G14X](GPUs.md#g14x) AGX2, 60/76 cores | 32-core | 800 GB/s | [j475d](Boards/j475d.md), [j180d](Boards/j180d.md) |
| [M3](#m3) | T8122 | 2023 | 4P + 4E (4.06/2.75 GHz) | [G15G](GPUs.md#g15g) AGX3B, 8/10 cores | 16-core | 100 GB/s | [j613](Boards/j613.md), [j615](Boards/j615.md), [j504](Boards/j504.md), [j433](Boards/j433.md), [j434](Boards/j434.md) |
| [M3 Pro](#m3-pro) | T6030 | 2023 | 6P + 6E (4.06/2.75 GHz) | [G15S](GPUs.md#g15s) AGX3B, 14/18 cores | 16-core | 150 GB/s | [j514s](Boards/j514s.md), [j516s](Boards/j516s.md) |
| [M3 Max (14-core CPU)](#m3-max-14-core-cpu) | T6034 | 2023 | 10P + 4E (4.06/2.57 GHz) |  | 16-core | 300 GB/s | [j514m](Boards/j514m.md), [j516m](Boards/j516m.md) |
| [M3 Max (16-core CPU)](#m3-max-16-core-cpu) | T6031 | 2023 | 12P + 4E (4.06/2.57 GHz) | [G15C](GPUs.md#g15c) AGX3B, 40 cores | 16-core | 400 GB/s | [j514c](Boards/j514c.md), [j516c](Boards/j516c.md) |
| [M3 Ultra](#m3-ultra) | T6032 | 2025 | 24P + 8E (4.06/2.57 GHz) |  | 32-core | 819 GB/s | [j575d](Boards/j575d.md) |
| [M4](#m4) | T8132 | 2024 | 4P + 6E (4.46/2.89 GHz) | [G16G](GPUs.md#g16g) AGX3B, 8/10 cores | 16-core | 120 GB/s | [j713](Boards/j713.md), [j604](Boards/j604.md), [j715](Boards/j715.md), [j773g](Boards/j773g.md), [j623](Boards/j623.md), [j624](Boards/j624.md) |
| [M4 Pro](#m4-pro) | T6040 | 2024 | 10P + 4E (4.51/2.59 GHz) | [G16S](GPUs.md#g16s) / [G17P](GPUs.md#g17p) AGX3B, 16/20 cores | 16-core | 273 GB/s | [j616s](Boards/j616s.md), [j614s](Boards/j614s.md), [j773s](Boards/j773s.md) |
| [M4 Max](#m4-max) | T6041 | 2024 | 12P + 4E (4.51/2.59 GHz) | [G16C](GPUs.md#g16c) / [G17P](GPUs.md#g17p) AGX3B, 32/40 cores | 16-core | 546 GB/s | [j614c](Boards/j614c.md), [j616c](Boards/j616c.md), [j575c](Boards/j575c.md) |
| [M5](#m5) | T8142 | 2025 | 4P + 6E (4.61/3.05 GHz) | [G17G](GPUs.md#g17g) AGX3C, 8/10 cores | 16-core | 153 GB/s | [j813](Boards/j813.md), [j815](Boards/j815.md), [j704](Boards/j704.md) |
| [M5 Pro](#m5-pro) | T6050 | 2026 | 6P + 12M (4.61/4.38 GHz) | [G17S](GPUs.md#g17s) AGX3C, 16/20 cores | 16-core | 307 GB/s | [k114s](Boards/k114s.md), [j714s](Boards/j714s.md), [j716s](Boards/j716s.md), [j873s](Boards/j873s.md), [k116s](Boards/k116s.md) |
| [M5 Max](#m5-max) | T6050 | 2026 | 6P + 12M (4.61/4.38 GHz) | [G17C](GPUs.md#g17c) AGX3C, 32/40 cores | 16-core | 614 GB/s | [j714c](Boards/j714c.md), [j716c](Boards/j716c.md), [j775c](Boards/j775c.md), [k114c](Boards/k114c.md), [k116c](Boards/k116c.md) |
| [M5 Ultra](#m5-ultra) | T6050 | 2026 | 12P + 24M (4.61/4.38 GHz) | [G17D](GPUs.md#g17d) AGX3C, 64/80 cores | 32-core | 1200 GB/s | [j775d](Boards/j775d.md) |
| [M6](#m6) | T8152 | 2026 | 2P + 4M + 6E (4.79/2.94 GHz) | [G18G](GPUs.md#g18g) AGX3D, 10/12 cores | 32-core | 170 GB/s | [j804](Boards/j804.md), [j873g](Boards/j873g.md), [j833ct](Boards/j833ct.md) |
| [A18 Pro](#a18-pro) | T8140 | 2026 | 2P + 4E (4.04/2.42 GHz) | [G17P](GPUs.md#g17p) AGX3B, 5 cores | 16-core | 60 GB/s | [j700](Boards/j700.md) |
| [A12Z Bionic (Developer Transition Kit)](#a12z-bionic-developer-transition-kit) | T8027 |  | 4P + 4E |  |  |  |  |

## M1

`m1` · SoC T8103 · M1 family · [series page](Series/M1.md)

ADT arm-io compatible is t8103 (same as the DT SoC id). Top P OPP in DT is a turbo-mode entry.

Macs: [MacBook Air M1](Boards/j313.md), [MacBook Pro 13" M1](Boards/j293.md), [Mac mini M1](Boards/j274.md), [iMac 24", 4× USB-C M1](Boards/j456.md), [iMac 24", 2× USB-C M1](Boards/j457.md)

| Field | Value | Source |
|---|---|---|
| year | 2020 | [Apple spec](https://support.apple.com/en-us/111883) |
| dies | 1 | [DT t8103.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8103.dtsi) |
| process | 5 nm | [Apple spec](https://www.apple.com/newsroom/2020/11/apple-unleashes-m1/) |
| cpu.p cores | 4 | [ADT t8103-j313.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j313.txt) |
| cpu.e cores | 4 | [ADT t8103-j313.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j313.txt) |
| cpu.p core | Firestorm | [DT t8103.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8103.dtsi) |
| cpu.e core | Icestorm | [DT t8103.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8103.dtsi) |
| cpu.clusters | 1 P (4) + 1 E (4) | [DT t8103.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8103.dtsi) |
| cpu.p max mhz | 3204 | [DT t8103.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8103.dtsi) |
| cpu.e max mhz | 2064 | [DT t8103.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8103.dtsi) |
| gpu.gen | G13G | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX2 | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 7, 8 | [Apple spec](https://support.apple.com/en-us/111883) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/111883) |
| ane.note | One ANE node in DT and ADT (DT apple,t8103-ane; ADT compatible ane,t8020). | [ADT t8103-j313.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j313.txt) |
| isp.note | DT apple,t8103-isp (ADT isp,t8103). Present in the ADT of the laptops and iMacs; the Mac mini (J274) ADT has no isp node. | [ADT t8103-j274.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j274.txt) |
| display.internal dcp | 1 | [ADT t8103-j313.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j313.txt) |
| display.dcpext | 1 | [ADT t8103-j313.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j313.txt) |
| display.max external | 2 | [Apple spec](https://support.apple.com/en-us/111894) |
| display.note | Mac mini drives 2 externals (one Thunderbolt, one HDMI); laptops and iMacs drive 1. | [Apple spec](https://support.apple.com/en-us/111894) |
| media.avd | yes | [ADT t8103-j293.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j293.txt) |
| media.ave | 1 | [ADT t8103-j293.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j293.txt) |
| media.prores | 0 | [ADT t8103-j293.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j293.txt) |
| media.jpeg | yes | [ADT t8103-j293.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j293.txt) |
| media.scaler | yes | [ADT t8103-j293.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j293.txt) |
| media.note | No ProRes block in DT or ADT. 2 JPEG blocks, 1 scaler (ADT). Apple's M1 spec pages give no media-engine detail; AV1 decode unknown. | [ADT t8103-j293.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j293.txt) |
| io.usb4 ports | 2 | [ADT t8103-j313.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j313.txt) |
| io.thunderbolt | TB3 | [Apple spec](https://support.apple.com/en-us/111883) |
| io.pcie | 1 internal PCIe controller (apple,t8103-pcie) + 2 ATC PCIe tunnel controllers (apple,t8103-pciec) | [DT t8103.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8103.dtsi) |
| io.note | 2 ATC PHYs (apple,t8103-atcphy) and 2 ACIO in every M1 board ADT; Apple lists the ports as Thunderbolt 3 / USB 4. | [ADT t8103-j313.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8103-j313.txt) |
| firmware.abi | 13.5 | [DT t8103.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8103.dtsi) |
| firmware.note | No *-fw27 DT files for T8103 on main; GPU node carries the 12.3 firmware compat. | [DT t8103.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8103.dtsi) |
| configs | 8-core CPU (4P+4E), 7-core GPU, 8-core CPU (4P+4E), 8-core GPU | [Apple spec](https://support.apple.com/en-us/111883) |
| memory.max gb | 16 | [Apple spec](https://support.apple.com/en-us/111883) |

## M1 Pro

`m1-pro` · SoC T6000 · M1 family · [series page](Series/M1.md)

DT t6000.dtsi is a cut-down t6001.dtsi. ADT arm-io compatible is t6000. ADT lists the full 8P+2E; the 6P+2E config is a binned part. DT GPU compatible is apple,agx-g13x (mesa chip G13X).

Macs: [MacBook Pro 16" M1 Pro](Boards/j316s.md), [MacBook Pro 14" M1 Pro](Boards/j314s.md)

| Field | Value | Source |
|---|---|---|
| year | 2021 | [Apple spec](https://support.apple.com/en-us/111902) |
| dies | 1 | [DT t6000.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6000.dtsi) |
| process | 5 nm | [Apple spec](https://www.apple.com/newsroom/2021/10/introducing-m1-pro-and-m1-max-the-most-powerful-chips-apple-has-ever-built/) |
| cpu.p cores | 8 | [ADT t6000-j314s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j314s.txt) |
| cpu.e cores | 2 | [ADT t6000-j314s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j314s.txt) |
| cpu.p core | Firestorm | [DT t600x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-common.dtsi) |
| cpu.e core | Icestorm | [DT t600x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-common.dtsi) |
| cpu.clusters | 2 P (4+4) + 1 E (2) | [DT t600x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-common.dtsi) |
| cpu.p max mhz | 3228 | [DT t600x-firestorm-opp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-firestorm-opp.dtsi) |
| cpu.e max mhz | 2064 | [DT t600x-icestorm-opp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-icestorm-opp.dtsi) |
| gpu.gen | G13X | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX2 | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 14, 16 | [Apple spec](https://support.apple.com/en-us/111902) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/111902) |
| ane.note | One ANE node in the ADT (ane0, compatible ane,t8020); DT apple,t6000-ane. | [ADT t6000-j316s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j316s.txt) |
| isp.note | DT apple,t6000-isp; ADT isp0 compatible isp,h13-generic. | [ADT t6000-j316s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j316s.txt) |
| display.internal dcp | 1 | [ADT t6000-j316s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j316s.txt) |
| display.dcpext | 2 | [ADT t6000-j316s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j316s.txt) |
| display.max external | 2 | [Apple spec](https://support.apple.com/en-us/111902) |
| media.avd | yes | [ADT t6000-j316s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j316s.txt) |
| media.ave | 1 | [ADT t6000-j316s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j316s.txt) |
| media.prores | 1 | [ADT t6000-j316s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j316s.txt) |
| media.av1 decode | no | [Apple spec](https://support.apple.com/en-us/111901) |
| media.jpeg | yes | [ADT t6000-j316s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j316s.txt) |
| media.scaler | yes | [ADT t6000-j316s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j316s.txt) |
| media.note | 2 JPEG blocks, 1 scaler (ADT). Apple: 1 video decode, 1 video encode, 1 ProRes encode/decode engine. | [Apple spec](https://support.apple.com/en-us/111901) |
| memory.type | LPDDR5 | [DT t6000.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6000.dtsi) |
| memory.bus bits | 256 | [DT t6000.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6000.dtsi) |
| memory.bandwidth gbs | 200 | [Apple spec](https://support.apple.com/en-us/111901) |
| memory.max gb | 32 | [Apple spec](https://support.apple.com/en-us/111902) |
| io.usb4 ports | 3 | [ADT t6000-j316s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j316s.txt) |
| io.thunderbolt | TB4 | [Apple spec](https://support.apple.com/en-us/111901) |
| io.pcie | 1 internal PCIe controller (apple,t6000-pcie) + up to 4 ATC PCIe tunnel controllers (apple,t6000-pciec; 3 used on the laptops) | [DT t600x-pciec.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-pciec.dtsi) |
| io.note | 4 ATC PHYs but 3 ACIO on both M1 Pro boards (ADT). | [ADT t6000-j314s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6000-j314s.txt) |
| firmware.abi | 13.5 | [DT t6000.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6000.dtsi) |
| firmware.note | No *-fw27 DT files for T6000 on main. | [DT t6000.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6000.dtsi) |
| configs | 8-core CPU (6P+2E), 14-core GPU, 10-core CPU (8P+2E), 14-core GPU, 10-core CPU (8P+2E), 16-core GPU | [Apple spec](https://support.apple.com/en-us/111902) |

## M1 Max

`m1-max` · SoC T6001 · M1 family · [series page](Series/M1.md)

ADT arm-io compatible is t6000 (shared with M1 Pro). DT GPU compatible apple,agx-t6001 / agx-g13c / agx-g13s; mesa groups it as G13X.

Macs: [MacBook Pro 14" M1 Max](Boards/j314c.md), [MacBook Pro 16" M1 Max](Boards/j316c.md), [Mac Studio M1 Max](Boards/j375c.md)

| Field | Value | Source |
|---|---|---|
| adt arm io | t6000 | [ADT t6001-j316c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j316c.txt) |
| year | 2021 | [Apple spec](https://support.apple.com/en-us/111901) |
| dies | 1 | [DT t6001.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6001.dtsi) |
| process | 5 nm | [Apple spec](https://www.apple.com/newsroom/2021/10/introducing-m1-pro-and-m1-max-the-most-powerful-chips-apple-has-ever-built/) |
| cpu.p cores | 8 | [ADT t6001-j316c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j316c.txt) |
| cpu.e cores | 2 | [ADT t6001-j316c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j316c.txt) |
| cpu.p core | Firestorm | [DT t600x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-common.dtsi) |
| cpu.e core | Icestorm | [DT t600x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-common.dtsi) |
| cpu.clusters | 2 P (4+4) + 1 E (2) | [DT t600x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-common.dtsi) |
| cpu.p max mhz | 3228 | [DT t600x-firestorm-opp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-firestorm-opp.dtsi) |
| cpu.e max mhz | 2064 | [DT t600x-icestorm-opp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-icestorm-opp.dtsi) |
| gpu.gen | G13X | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX2 | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 24, 32 | [Apple spec](https://support.apple.com/en-us/111902) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/111901) |
| ane.note | ADT lists two ANE nodes (ane0, ane1; compatible ane,t8020) and DT has two (apple,t6000-ane, apple,t6001-ane); Apple's spec gives one 16-core Neural Engine. | [ADT t6001-j316c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j316c.txt) |
| isp.note | DT apple,t6000-isp; ADT isp0 compatible isp,h13-generic. No isp node in the Mac Studio (J375c) ADT. | [ADT t6001-j375c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j375c.txt) |
| display.internal dcp | 1 | [ADT t6001-j316c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j316c.txt) |
| display.dcpext | 4 | [ADT t6001-j316c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j316c.txt) |
| display.max external | 5 | [Apple spec](https://support.apple.com/en-us/111900) |
| display.note | Laptops: 4 externals (Apple). Mac Studio: up to 4 over USB-C + 1 HDMI; Apple's Mac Studio page does not split this by chip. | [Apple spec](https://support.apple.com/en-us/111900) |
| media.avd | yes | [ADT t6001-j316c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j316c.txt) |
| media.ave | 2 | [ADT t6001-j316c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j316c.txt) |
| media.prores | 2 | [ADT t6001-j316c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j316c.txt) |
| media.av1 decode | no | [Apple spec](https://support.apple.com/en-us/111901) |
| media.jpeg | yes | [ADT t6001-j316c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j316c.txt) |
| media.scaler | yes | [ADT t6001-j316c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j316c.txt) |
| media.note | 2 JPEG blocks, 2 scalers (ADT). Apple: 1 video decode, 2 video encode, 2 ProRes encode/decode engines. | [Apple spec](https://support.apple.com/en-us/111901) |
| memory.type | LPDDR5 | [DT t6001.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6001.dtsi) |
| memory.bus bits | 512 | [DT t6001.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6001.dtsi) |
| memory.bandwidth gbs | 400 | [Apple spec](https://support.apple.com/en-us/111901) |
| memory.max gb | 64 | [Apple spec](https://support.apple.com/en-us/111902) |
| io.usb4 ports | 4 | [ADT t6001-j375c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j375c.txt) |
| io.thunderbolt | TB4 | [Apple spec](https://support.apple.com/en-us/111900) |
| io.pcie | 1 internal PCIe controller (apple,t6000-pcie) + up to 4 ATC PCIe tunnel controllers (apple,t6000-pciec; 3 used on the laptops, 4 on Mac Studio) | [DT t600x-pciec.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-pciec.dtsi) |
| io.note | 3 ACIO on the laptops, 4 on Mac Studio J375c (ADT). | [ADT t6001-j375c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6001-j375c.txt) |
| firmware.abi | 13.5 | [DT t6001.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6001.dtsi) |
| firmware.note | No *-fw27 DT files for T6001 on main. | [DT t6001.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6001.dtsi) |
| configs | 10-core CPU (8P+2E), 24-core GPU, 10-core CPU (8P+2E), 32-core GPU | [Apple spec](https://support.apple.com/en-us/111902) |

## M1 Ultra

`m1-ultra` · SoC T6002 · M1 family · [series page](Series/M1.md)

Two T6001-class dies. ADT arm-io compatible is t6000. DT GPU compatible apple,agx-t6002 / agx-g13d / agx-g13s; mesa groups it as G13X.

Macs: [Mac Studio M1 Ultra](Boards/j375d.md)

| Field | Value | Source |
|---|---|---|
| adt arm io | t6000 | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| year | 2022 | [Apple spec](https://support.apple.com/en-us/111900) |
| dies | 2 | [DT t6002.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6002.dtsi) |
| process | 5 nm | [Apple spec](https://www.apple.com/newsroom/2022/03/apple-unveils-m1-ultra-the-worlds-most-powerful-chip-for-a-personal-computer/) |
| cpu.p cores | 16 | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| cpu.e cores | 4 | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| cpu.p core | Firestorm | [DT t6002.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6002.dtsi) |
| cpu.e core | Icestorm | [DT t6002.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6002.dtsi) |
| cpu.clusters | 4 P (4+4+4+4) + 2 E (2+2), two dies | [DT t6002.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6002.dtsi) |
| cpu.p max mhz | 3228 | [DT t600x-firestorm-opp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-firestorm-opp.dtsi) |
| cpu.e max mhz | 2064 | [DT t600x-icestorm-opp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t600x-icestorm-opp.dtsi) |
| gpu.gen | G13X | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX2 | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 48, 64 | [Apple spec](https://support.apple.com/en-us/111900) |
| ane.cores | 32 | [Apple spec](https://support.apple.com/en-us/111900) |
| ane.note | ADT lists four ANE nodes (ane0..ane3, two per die); Apple's spec gives a 32-core Neural Engine. | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| isp.note | DT carries an apple,t6000-isp node (disabled); the Mac Studio J375d ADT has no isp node. | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| display.internal dcp | 1 | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| display.dcpext | 8 | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| display.max external | 5 | [Apple spec](https://support.apple.com/en-us/111900) |
| display.note | ADT has 8 dcpext (4 per die), but Apple lists up to 4 displays over USB-C + 1 over HDMI on Mac Studio. | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| media.avd | yes | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| media.ave | 4 | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| media.prores | 4 | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| media.av1 decode | no | [Apple spec](https://support.apple.com/en-us/111900) |
| media.jpeg | yes | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| media.scaler | yes | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| media.note | 2 AVD, 4 JPEG blocks, 4 scalers (ADT). Apple: 2 video decode, 4 video encode, 4 ProRes encode/decode engines. | [Apple spec](https://support.apple.com/en-us/111900) |
| memory.bandwidth gbs | 800 | [Apple spec](https://support.apple.com/en-us/111900) |
| memory.max gb | 128 | [Apple spec](https://support.apple.com/en-us/111900) |
| io.usb4 ports | 6 | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| io.thunderbolt | TB4 | [Apple spec](https://support.apple.com/en-us/111900) |
| io.pcie | 1 internal PCIe controller (apple,t6000-pcie) + 6 ATC PCIe tunnel controllers (apple,t6000-pciec, 3 per die) | [DT t6002.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6002.dtsi) |
| io.note | 6 ATC PHYs and 6 ACIO in the J375d ADT. | [ADT t6002-j375d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6002-j375d.txt) |
| firmware.abi | 13.5 | [DT t6002.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6002.dtsi) |
| firmware.note | No *-fw27 DT files for T6002 on main. | [DT t6002.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6002.dtsi) |
| configs | 20-core CPU (16P+4E), 48-core GPU, 20-core CPU (16P+4E), 64-core GPU | [Apple spec](https://support.apple.com/en-us/111900) |

## M2

`m2` · SoC T8112 · M2 family · [series page](Series/M2.md)

ADT arm-io compatible is t8110, the DT SoC id is t8112. Top 3 P OPPs in DT are turbo-mode entries.

Macs: [MacBook Air 13" M2](Boards/j413.md), [Mac mini M2](Boards/j473.md), [MacBook Air 15" M2](Boards/j415.md), [MacBook Pro 13" M2](Boards/j493.md)

| Field | Value | Source |
|---|---|---|
| adt arm io | t8110 | [ADT t8112-j413.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j413.txt) |
| year | 2022 | [Apple spec](https://support.apple.com/en-us/111867) |
| dies | 1 | [DT t8112.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8112.dtsi) |
| process | 5 nm, second generation | [Apple spec](https://www.apple.com/newsroom/2022/06/apple-unveils-m2-with-breakthrough-performance-and-capabilities/) |
| cpu.p cores | 4 | [ADT t8112-j413.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j413.txt) |
| cpu.e cores | 4 | [ADT t8112-j413.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j413.txt) |
| cpu.p core | Avalanche | [DT t8112.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8112.dtsi) |
| cpu.e core | Blizzard | [DT t8112.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8112.dtsi) |
| cpu.clusters | 1 P (4) + 1 E (4) | [DT t8112.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8112.dtsi) |
| cpu.p max mhz | 3504 | [DT t8112.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8112.dtsi) |
| cpu.e max mhz | 2424 | [DT t8112.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8112.dtsi) |
| gpu.gen | G14G | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX2 | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 8, 10 | [Apple spec](https://support.apple.com/en-us/111867) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/111867) |
| ane.note | One ANE node in DT (apple,t8112-ane) and ADT (compatible ane,t8020). | [ADT t8112-j413.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j413.txt) |
| isp.note | DT apple,t8112-isp; ADT isp compatible isp,h13-generic. Present on the laptops; the Mac mini (J473) ADT has no isp node. | [ADT t8112-j473.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j473.txt) |
| display.internal dcp | 1 | [ADT t8112-j413.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j413.txt) |
| display.dcpext | 1 | [ADT t8112-j413.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j413.txt) |
| display.max external | 2 | [Apple spec](https://support.apple.com/en-us/111837) |
| display.note | Mac mini drives 2 externals; the laptops drive 1. The DT DP PHY node (apple,t8112-dptx-phy) is enabled only on the Mac mini. | [DT t8112.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8112.dtsi) |
| media.avd | yes | [ADT t8112-j413.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j413.txt) |
| media.ave | 1 | [ADT t8112-j413.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j413.txt) |
| media.prores | 1 | [ADT t8112-j413.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j413.txt) |
| media.av1 decode | no | [Apple spec](https://support.apple.com/en-us/111867) |
| media.jpeg | yes | [ADT t8112-j413.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j413.txt) |
| media.scaler | yes | [ADT t8112-j413.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j413.txt) |
| media.note | 2 JPEG blocks, 1 scaler (ADT). Apple: 1 video decode, 1 video encode, 1 ProRes encode/decode engine. | [Apple spec](https://support.apple.com/en-us/111867) |
| memory.type | LPDDR5 | [DT t8112.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8112.dtsi) |
| memory.bus bits | 128 | [DT t8112.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8112.dtsi) |
| memory.bandwidth gbs | 100 | [Apple spec](https://support.apple.com/en-us/111867) |
| memory.max gb | 24 | [Apple spec](https://support.apple.com/en-us/111867) |
| io.usb4 ports | 2 | [ADT t8112-j413.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8112-j413.txt) |
| io.thunderbolt | TB/USB4 | [Apple spec](https://support.apple.com/en-us/111867) |
| io.pcie | 1 internal PCIe controller (apple,t8112-pcie) + 2 ATC PCIe tunnel controllers (apple,t8112-pciec) | [DT t8112.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8112.dtsi) |
| io.note | 2 ATC PHYs and 2 ACIO on every M2 board (ADT). Apple's laptop pages say Thunderbolt / USB 4; the Mac mini (2023) page lists Thunderbolt 4. | [Apple spec](https://support.apple.com/en-us/111837) |
| firmware.abi | 13.5, 27.2 | [DT t8112-j413-fw27.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8112-j413-fw27.dts) |
| firmware.note | Separate 27.2 DT files exist for all four boards: t8112-j413-fw27.dts, t8112-j415-fw27.dts, t8112-j473-fw27.dts, t8112-j493-fw27.dts. | [DT t8112-j413-fw27.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8112-j413-fw27.dts) |
| configs | 8-core CPU (4P+4E), 8-core GPU, 8-core CPU (4P+4E), 10-core GPU | [Apple spec](https://support.apple.com/en-us/111867) |

## M2 Pro

`m2-pro` · SoC T6020 · M2 family · [series page](Series/M2.md)

DT t6020.dtsi is a cut-down t6021.dtsi. ADT arm-io compatible is t6020. ADT lists the full 8P+4E; the 6P+4E config is a binned part. DT GPU compatible apple,agx-t6020 / agx-g14x / agx-g14s; mesa chip G14X.

Macs: [MacBook Pro 14" M2 Pro](Boards/j414s.md), [MacBook Pro 16" M2 Pro](Boards/j416s.md), [Mac mini M2 Pro](Boards/j474s.md)

| Field | Value | Source |
|---|---|---|
| year | 2023 | [Apple spec](https://support.apple.com/en-us/111340) |
| dies | 1 | [DT t6020.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6020.dtsi) |
| process | 5 nm, second generation | [Apple spec](https://www.apple.com/newsroom/2023/01/apple-unveils-m2-pro-and-m2-max-next-generation-chips-for-next-level-workflows/) |
| cpu.p cores | 8 | [ADT t6020-j414s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j414s.txt) |
| cpu.e cores | 4 | [ADT t6020-j414s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j414s.txt) |
| cpu.p core | Avalanche | [DT t602x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-common.dtsi) |
| cpu.e core | Blizzard | [DT t602x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-common.dtsi) |
| cpu.clusters | 2 P (4+4) + 1 E (4) | [DT t602x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-common.dtsi) |
| cpu.p max mhz | 3504 | [DT t602x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-common.dtsi) |
| cpu.e max mhz | 2424 | [DT t602x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-common.dtsi) |
| gpu.gen | G14X | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX2 | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 16, 19 | [Apple spec](https://support.apple.com/en-us/111340) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/111340) |
| ane.note | One ANE node in DT (apple,t6020-ane) and ADT (ane0, compatible ane,t8020). | [ADT t6020-j414s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j414s.txt) |
| isp.note | DT apple,t6020-isp; ADT isp0 compatible isp,h13-generic. No isp node in the Mac mini (J474s) ADT. | [ADT t6020-j474s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j474s.txt) |
| display.internal dcp | 1 | [ADT t6020-j414s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j414s.txt) |
| display.dcpext | 2 | [ADT t6020-j414s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j414s.txt) |
| display.max external | 3 | [Apple spec](https://support.apple.com/en-us/111837) |
| display.note | Laptops: 2 externals. Mac mini: up to 3 (2 over Thunderbolt + 1 HDMI). 8K60 / 4K240 over HDMI per Apple. | [Apple spec](https://support.apple.com/en-us/111340) |
| media.avd | yes | [ADT t6020-j414s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j414s.txt) |
| media.ave | 1 | [ADT t6020-j414s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j414s.txt) |
| media.prores | 1 | [ADT t6020-j414s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j414s.txt) |
| media.av1 decode | no | [Apple spec](https://support.apple.com/en-us/111340) |
| media.jpeg | yes | [ADT t6020-j414s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j414s.txt) |
| media.scaler | yes | [ADT t6020-j414s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j414s.txt) |
| media.note | 2 JPEG blocks, 1 scaler (ADT). Apple: 1 video decode, 1 video encode, 1 ProRes encode/decode engine. | [Apple spec](https://support.apple.com/en-us/111340) |
| memory.bandwidth gbs | 200 | [Apple spec](https://support.apple.com/en-us/111340) |
| memory.max gb | 32 | [Apple spec](https://support.apple.com/en-us/111340) |
| io.usb4 ports | 4 | [ADT t6020-j474s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j474s.txt) |
| io.thunderbolt | TB4 | [Apple spec](https://support.apple.com/en-us/111340) |
| io.pcie | 1 internal PCIe controller (apple,t6020-pcie) + up to 4 ATC PCIe tunnel controllers (apple,t6000-pciec; 3 used on the laptops, 4 on Mac mini) | [DT t602x-dieX.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-dieX.dtsi) |
| io.note | 3 ACIO on the laptops, 4 on Mac mini J474s (ADT). | [ADT t6020-j474s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6020-j474s.txt) |
| firmware.abi | 13.5 | [DT t602x-die0.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-die0.dtsi) |
| firmware.note | No *-fw27 DT files for T6020 on main; t602x-die0.dtsi already carries some G14S 27.2 firmware handling. | [DT t602x-die0.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-die0.dtsi) |
| configs | 10-core CPU (6P+4E), 16-core GPU, 12-core CPU (8P+4E), 19-core GPU | [Apple spec](https://support.apple.com/en-us/111340) |

## M2 Max

`m2-max` · SoC T6021 · M2 family · [series page](Series/M2.md)

ADT arm-io compatible is t6020 (shared with M2 Pro). DT GPU compatible apple,agx-t6021 / agx-g14x / agx-g14c / agx-g14s; mesa chip G14X.

Macs: [MacBook Pro 14" M2 Max](Boards/j414c.md), [MacBook Pro 16" M2 Max](Boards/j416c.md), [Mac Studio M2 Max](Boards/j475c.md)

| Field | Value | Source |
|---|---|---|
| adt arm io | t6020 | [ADT t6021-j414c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j414c.txt) |
| year | 2023 | [Apple spec](https://support.apple.com/en-us/111340) |
| dies | 1 | [DT t6021.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6021.dtsi) |
| process | 5 nm, second generation | [Apple spec](https://www.apple.com/newsroom/2023/01/apple-unveils-m2-pro-and-m2-max-next-generation-chips-for-next-level-workflows/) |
| cpu.p cores | 8 | [ADT t6021-j414c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j414c.txt) |
| cpu.e cores | 4 | [ADT t6021-j414c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j414c.txt) |
| cpu.p core | Avalanche | [DT t602x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-common.dtsi) |
| cpu.e core | Blizzard | [DT t602x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-common.dtsi) |
| cpu.clusters | 2 P (4+4) + 1 E (4) | [DT t602x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-common.dtsi) |
| cpu.p max mhz | 3504 | [DT t602x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-common.dtsi) |
| cpu.e max mhz | 2424 | [DT t602x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-common.dtsi) |
| gpu.gen | G14X | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX2 | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 30, 38 | [Apple spec](https://support.apple.com/en-us/111340) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/111340) |
| ane.note | One ANE node in DT (apple,t6021-ane) and ADT (ane0, compatible ane,t8020). | [ADT t6021-j414c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j414c.txt) |
| isp.note | DT apple,t6020-isp; ADT isp0 compatible isp,h13-generic. No isp node in the Mac Studio (J475c) ADT. | [ADT t6021-j475c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j475c.txt) |
| display.internal dcp | 1 | [ADT t6021-j414c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j414c.txt) |
| display.dcpext | 4 | [ADT t6021-j414c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j414c.txt) |
| display.max external | 5 | [Apple spec](https://support.apple.com/en-us/111835) |
| display.note | Laptops: up to 4 externals. Mac Studio: up to 4 over Thunderbolt + 1 HDMI. 8K60 / 4K240 over HDMI per Apple. | [Apple spec](https://support.apple.com/en-us/111340) |
| media.avd | yes | [ADT t6021-j414c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j414c.txt) |
| media.ave | 2 | [ADT t6021-j414c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j414c.txt) |
| media.prores | 2 | [ADT t6021-j414c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j414c.txt) |
| media.av1 decode | no | [Apple spec](https://support.apple.com/en-us/111340) |
| media.jpeg | yes | [ADT t6021-j414c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j414c.txt) |
| media.scaler | yes | [ADT t6021-j414c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j414c.txt) |
| media.note | 2 JPEG blocks, 2 scalers (ADT). Apple: 1 video decode, 2 video encode, 2 ProRes encode/decode engines. | [Apple spec](https://support.apple.com/en-us/111340) |
| memory.bandwidth gbs | 400 | [Apple spec](https://support.apple.com/en-us/111340) |
| memory.note | 96 GB needs the 38-core GPU config (Apple). | [Apple spec](https://support.apple.com/en-us/111340) |
| memory.max gb | 96 | [Apple spec](https://support.apple.com/en-us/111340) |
| io.usb4 ports | 4 | [ADT t6021-j475c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j475c.txt) |
| io.thunderbolt | TB4 | [Apple spec](https://support.apple.com/en-us/111340) |
| io.pcie | 1 internal PCIe controller (apple,t6020-pcie) + up to 4 ATC PCIe tunnel controllers (apple,t6000-pciec; 3 used on the laptops, 4 on Mac Studio) | [DT t602x-dieX.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-dieX.dtsi) |
| io.note | 3 ACIO on the laptops, 4 on Mac Studio J475c (ADT). | [ADT t6021-j475c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6021-j475c.txt) |
| firmware.abi | 13.5 | [DT t6021.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6021.dtsi) |
| firmware.note | No *-fw27 DT files for T6021 on main. | [DT t6021.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6021.dtsi) |
| configs | 12-core CPU (8P+4E), 30-core GPU, 12-core CPU (8P+4E), 38-core GPU | [Apple spec](https://support.apple.com/en-us/111340) |

## M2 Ultra

`m2-ultra` · SoC T6022 · M2 family · [series page](Series/M2.md)

Two T6021-class dies. ADT arm-io compatible is t6020. DT GPU compatible apple,agx-t6022 / agx-g14x / agx-g14d / agx-g14s; mesa chip G14X.

Macs: [Mac Studio M2 Ultra](Boards/j475d.md), [Mac Pro M2 Ultra](Boards/j180d.md)

| Field | Value | Source |
|---|---|---|
| adt arm io | t6020 | [ADT t6022-j475d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j475d.txt) |
| year | 2023 | [Apple spec](https://support.apple.com/en-us/111835) |
| dies | 2 | [DT t6022.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6022.dtsi) |
| process | 5 nm, second generation | [Apple spec](https://www.apple.com/newsroom/2023/06/apple-introduces-m2-ultra/) |
| cpu.p cores | 16 | [ADT t6022-j475d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j475d.txt) |
| cpu.e cores | 8 | [ADT t6022-j475d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j475d.txt) |
| cpu.p core | Avalanche | [DT t6022.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6022.dtsi) |
| cpu.e core | Blizzard | [DT t6022.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6022.dtsi) |
| cpu.clusters | 4 P (4+4+4+4) + 2 E (4+4), two dies | [DT t6022.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6022.dtsi) |
| cpu.p max mhz | 3504 | [DT t602x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-common.dtsi) |
| cpu.e max mhz | 2424 | [DT t602x-common.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-common.dtsi) |
| gpu.gen | G14X | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX2 | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 60, 76 | [Apple spec](https://support.apple.com/en-us/111835) |
| ane.cores | 32 | [Apple spec](https://support.apple.com/en-us/111835) |
| ane.note | ADT lists two ANE nodes (ane0, ane1; one per die); DT apple,t6022-ane. | [ADT t6022-j475d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j475d.txt) |
| isp.note | DT carries an apple,t6020-isp node (disabled); neither the Mac Studio (J475d) nor the Mac Pro (J180d) ADT has an isp node. | [ADT t6022-j180d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j180d.txt) |
| display.internal dcp | 0 | [ADT t6022-j180d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j180d.txt) |
| display.dcpext | 8 | [ADT t6022-j475d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j475d.txt) |
| display.max external | 8 | [Apple spec](https://support.apple.com/en-us/111835) |
| display.note | No dcp (internal-panel) node in either M2 Ultra board ADT or DT; 8 dcpext (4 per die). Apple: up to 8 4K60, 6 6K60 or 3 8K60 displays. | [Apple spec](https://support.apple.com/en-us/111343) |
| media.avd | yes | [ADT t6022-j475d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j475d.txt) |
| media.ave | 4 | [ADT t6022-j475d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j475d.txt) |
| media.prores | 4 | [ADT t6022-j475d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j475d.txt) |
| media.av1 decode | no | [Apple spec](https://support.apple.com/en-us/111835) |
| media.jpeg | yes | [ADT t6022-j475d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j475d.txt) |
| media.scaler | yes | [ADT t6022-j475d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j475d.txt) |
| media.note | 2 AVD, 4 JPEG blocks, 4 scalers (ADT). Apple: 2 video decode, 4 video encode, 4 ProRes encode/decode engines. | [Apple spec](https://support.apple.com/en-us/111835) |
| memory.bandwidth gbs | 800 | [Apple spec](https://support.apple.com/en-us/111835) |
| memory.max gb | 192 | [Apple spec](https://support.apple.com/en-us/111835) |
| io.usb4 ports | 8 | [ADT t6022-j180d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6022-j180d.txt) |
| io.thunderbolt | TB4 | [Apple spec](https://support.apple.com/en-us/111343) |
| io.pcie | Mac Studio: 1 internal PCIe controller (apple,t6020-pcie); Mac Pro: 2 PCIe controllers for the expansion slots (apple,t6020-pcie-ge). Plus up to 8 ATC PCIe tunnel controllers (apple,t6000-pciec) | [DT t602x-pcie-ge.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t602x-pcie-ge.dtsi) |
| io.note | 6 ACIO on Mac Studio J475d, 8 on Mac Pro J180d (ADT). Mac Pro: six PCIe Gen 4 slots + one Gen 3 slot with the Apple I/O card (Apple). | [Apple spec](https://support.apple.com/en-us/111343) |
| firmware.abi | 13.5 | [DT t6022.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6022.dtsi) |
| firmware.note | No *-fw27 DT files for T6022 on main. | [DT t6022.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6022.dtsi) |
| configs | 24-core CPU (16P+8E), 60-core GPU, 24-core CPU (16P+8E), 76-core GPU | [Apple spec](https://support.apple.com/en-us/111835) |

## M3

`m3` · SoC T8122 · M3 family · [series page](Series/M3.md)

max_external 2 only with the built-in display off (MacBook lid closed); 1 with the lid open and on iMac (one dcpext; the internal DCP drives the second). gpu.gen G15G is named in the DT GPU comment and mesa's G15 rows.

Macs: [MacBook Air 13" M3](Boards/j613.md), [MacBook Air 15" M3](Boards/j615.md), [MacBook Pro 14" M3](Boards/j504.md), [iMac 24" M3 (2 ports)](Boards/j433.md), [iMac 24" M3 (4 ports)](Boards/j434.md)

| Field | Value | Source |
|---|---|---|
| year | 2023 | [Apple spec](https://support.apple.com/en-us/117735) |
| dies | 1 | [DT t8122.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8122.dtsi) |
| process | 3 nm | [Apple spec](https://www.apple.com/newsroom/2023/10/apple-unveils-m3-m3-pro-and-m3-max-the-most-advanced-chips-for-a-personal-computer/) |
| cpu.p cores | 4 | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| cpu.e cores | 4 | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| cpu.p core | Everest | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| cpu.e core | Sawtooth | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| cpu.clusters | 1 E (4) + 1 P (4) | [DT t8122.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8122.dtsi) |
| cpu.p max mhz | 4056 | [DT t8122.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8122.dtsi) |
| cpu.e max mhz | 2748 | [DT t8122.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8122.dtsi) |
| cpu.isa | AArch64, no SME (measured: no sme hwcap, SME probe faults) | [board 20261205-board-sync.log](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j615/20261205-board-sync.log) |
| gpu.gen | G15G | [DT t8122-gpu.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8122-gpu.dtsi) + [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX3B | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 8, 10 | [Apple spec](https://support.apple.com/en-us/118551) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/118551) |
| isp.cameras | 1 front camera on laptops and iMacs (ADT isp0 + camera nodes) | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| isp.note | DT compatible apple,t8122-isp | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| display.internal dcp | 1 | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| display.dcpext | 1 | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| display.max external | 2 | [Apple spec](https://support.apple.com/en-us/118551) |
| media.avd | yes | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| media.ave | 1 | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| media.prores | 1 | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/118551) |
| media.jpeg | yes | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| media.scaler | yes | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| media.note | ADT: 1 avd, 1 ave, 1 apr (ProRes), 2 jpeg, 1 scaler | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| memory.bandwidth gbs | 100 | [Apple spec](https://support.apple.com/en-us/118551) |
| memory.max gb | 24 | [Apple spec](https://support.apple.com/en-us/118551) |
| io.usb4 ports | 2 | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| io.thunderbolt | Thunderbolt 3 / USB4 (40 Gb/s) | [Apple spec](https://support.apple.com/en-us/118551) |
| io.pcie | 1 apcie (internal) + 2 apciec (one per USB4 port) | [ADT t8122-j613.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8122-j613.txt) |
| firmware.abi | 26.6, 27.2 | [DT t8122-j613-dcp-25g83.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8122-j613-dcp-25g83.dtsi) |
| firmware.note | DT default boards are wired to the 27.2 firmware; J613/J615 25G83 variants (t8122-j613-25g83.dts, t8122-j615-25g83.dts) carry the 26.6 firmware ABI. ADT dumps exist for 26.6.2, 27.2 and 27.3. | [DT t8122-j613-dcp-25g83.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8122-j613-dcp-25g83.dtsi) |
| configs | 8-core CPU (4P+4E), 8-core GPU, 8-core CPU (4P+4E), 10-core GPU | [Apple spec](https://support.apple.com/en-us/118551) |

## M3 Pro

`m3-pro` · SoC T6030 · M3 family · [series page](Series/M3.md)

DT GPU compatible lists apple,agx-g15s. The 11-core config has 5 of the 6 P cores the DT/ADT describe.

Macs: [MacBook Pro 14" M3 Pro](Boards/j514s.md), [MacBook Pro 16" M3 Pro](Boards/j516s.md)

| Field | Value | Source |
|---|---|---|
| year | 2023 | [Apple spec](https://support.apple.com/en-us/117736) |
| dies | 1 | [DT t6030.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6030.dtsi) |
| process | 3 nm | [Apple spec](https://www.apple.com/newsroom/2023/10/apple-unveils-m3-m3-pro-and-m3-max-the-most-advanced-chips-for-a-personal-computer/) |
| cpu.p cores | 6 | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| cpu.e cores | 6 | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| cpu.p core | Everest | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| cpu.e core | Sawtooth | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| cpu.clusters | 1 E (6) + 1 P (6) | [DT t6030.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6030.dtsi) |
| cpu.p max mhz | 4056 | [DT t6030.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6030.dtsi) |
| cpu.e max mhz | 2748 | [DT t6030.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6030.dtsi) |
| gpu.gen | G15S | [DT t6030-gpu.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6030-gpu.dtsi) + [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX3B | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 14, 18 | [Apple spec](https://support.apple.com/en-us/117736) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/117736) |
| isp.cameras | 1 front camera (ADT isp0 + camera nodes) | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| isp.note | DT compatible apple,t6030-isp | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| display.internal dcp | 1 | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| display.dcpext | 2 | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| display.max external | 2 | [Apple spec](https://support.apple.com/en-us/117736) |
| media.avd | yes | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| media.ave | 1 | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| media.prores | 1 | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/117736) |
| media.jpeg | yes | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| media.scaler | yes | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| media.note | ADT: 1 avd, 1 ave, 1 apr, 2 jpeg, 1 scaler | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| memory.bandwidth gbs | 150 | [Apple spec](https://support.apple.com/en-us/117736) |
| memory.max gb | 36 | [Apple spec](https://support.apple.com/en-us/117736) |
| io.usb4 ports | 3 | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| io.thunderbolt | TB4 | [Apple spec](https://support.apple.com/en-us/117736) |
| io.pcie | 1 apcie (internal) + 3 apciec (one per USB4 port) | [ADT t6030-j514s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6030-j514s.txt) |
| firmware.abi | 27.2 | [DT t6030-j516s.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6030-j516s.dts) |
| firmware.note | DT comments name the 27.2 firmware (J516s display sleep, wake/entry sequences). ADT dumps exist for 26.6.2, 27.2 and 27.3. | [DT t6030-j516s.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6030-j516s.dts) |
| configs | 11-core CPU (5P+6E), 14-core GPU, 12-core CPU (6P+6E), 18-core GPU | [Apple spec](https://support.apple.com/en-us/117736) |

## M3 Max (14-core CPU)

`m3-max-14c` · SoC T6034 · M3 family · [series page](Series/M3.md)

Binned T6031 die: t6034.dtsi includes t6031.dtsi and disables two memory controllers (AMCC6/7) and their DCS states. The ADT arm-io compatible says t6031 and its cpus list 12 Everest + 4 Sawtooth (the full die); Apple sells 10P+4E. The GPU node has its own compatible apple,agx-t6034 (DT: not the T6031's 30-core GPU) and mesa names no chip for it, so gpu.gen is omitted (G15 generation; mesa: every Mac G15 part executes AGX3b). The ADT sgx compatible is gpu,t6034. No firmware version is named in its DT; ADT dumps exist for 26.6.2, 27.2 and 27.3. CPU OPPs come from the shared t6031-base.dtsi.

Macs: [MacBook Pro 14" M3 Max (14-core)](Boards/j514m.md), [MacBook Pro 16" M3 Max (14-core)](Boards/j516m.md)

| Field | Value | Source |
|---|---|---|
| adt arm io | t6031 | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| year | 2023 | [Apple spec](https://support.apple.com/en-us/117736) |
| dies | 1 | [DT t6034.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6034.dtsi) |
| process | 3 nm | [Apple spec](https://www.apple.com/newsroom/2023/10/apple-unveils-m3-m3-pro-and-m3-max-the-most-advanced-chips-for-a-personal-computer/) |
| cpu.p cores | 10 | [Apple spec](https://support.apple.com/en-us/117736) |
| cpu.e cores | 4 | [Apple spec](https://support.apple.com/en-us/117736) |
| cpu.p core | Everest | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| cpu.e core | Sawtooth | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| cpu.clusters | 1 E (4) + 2 P (6+6 core slots described) | [DT t6031-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6031-base.dtsi) |
| cpu.p max mhz | 4056 | [DT t6031-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6031-base.dtsi) |
| cpu.e max mhz | 2568 | [DT t6031-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6031-base.dtsi) |
| gpu.isa | AGX3B | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 30 | [Apple spec](https://support.apple.com/en-us/117736) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/117736) |
| isp.cameras | 1 front camera (ADT isp0 + camera nodes) | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| isp.note | DT inherits the T6031 isp node | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| display.internal dcp | 1 | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| display.dcpext | 4 | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| display.max external | 4 | [Apple spec](https://support.apple.com/en-us/117736) |
| media.avd | yes | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| media.ave | 2 | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| media.prores | 2 | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/117736) |
| media.jpeg | yes | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| media.scaler | yes | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| media.note | ADT: 1 avd, 2 ave, 2 apr, 2 jpeg, 2 scaler | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| memory.bandwidth gbs | 300 | [Apple spec](https://support.apple.com/en-us/117736) |
| memory.max gb | 96 | [Apple spec](https://support.apple.com/en-us/117736) |
| io.usb4 ports | 3 | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| io.thunderbolt | TB4 | [Apple spec](https://support.apple.com/en-us/117736) |
| io.pcie | 1 apcie (internal) + 3 apciec (one per USB4 port) | [ADT t6034-j514m.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6034-j514m.txt) |
| configs | 14-core CPU (10P+4E), 30-core GPU | [Apple spec](https://support.apple.com/en-us/117736) |

## M3 Max (16-core CPU)

`m3-max-16c` · SoC T6031 · M3 family · [series page](Series/M3.md)

E-core top OPP (2568 MHz) is lower than on M3/M3 Pro (2748 MHz).

Macs: [MacBook Pro 14" M3 Max (16-core)](Boards/j514c.md), [MacBook Pro 16" M3 Max (16-core)](Boards/j516c.md)

| Field | Value | Source |
|---|---|---|
| year | 2023 | [Apple spec](https://support.apple.com/en-us/117737) |
| dies | 1 | [DT t6031.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6031.dtsi) |
| process | 3 nm | [Apple spec](https://www.apple.com/newsroom/2023/10/apple-unveils-m3-m3-pro-and-m3-max-the-most-advanced-chips-for-a-personal-computer/) |
| cpu.p cores | 12 | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| cpu.e cores | 4 | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| cpu.p core | Everest | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| cpu.e core | Sawtooth | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| cpu.clusters | 1 E (4) + 2 P (6+6) | [DT t6031-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6031-base.dtsi) |
| cpu.p max mhz | 4056 | [DT t6031-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6031-base.dtsi) |
| cpu.e max mhz | 2568 | [DT t6031-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6031-base.dtsi) |
| gpu.gen | G15C | [DT t6031-gpu.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6031-gpu.dtsi) + [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX3B | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 40 | [Apple spec](https://support.apple.com/en-us/117736) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/117737) |
| isp.cameras | 1 front camera (ADT isp0 + camera nodes) | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| isp.note | DT compatible apple,t6031-isp | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| display.internal dcp | 1 | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| display.dcpext | 4 | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| display.max external | 4 | [Apple spec](https://support.apple.com/en-us/117737) |
| media.avd | yes | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| media.ave | 2 | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| media.prores | 2 | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/117737) |
| media.jpeg | yes | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| media.scaler | yes | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| media.note | ADT: 1 avd, 2 ave, 2 apr, 2 jpeg, 2 scaler | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| memory.bandwidth gbs | 400 | [Apple spec](https://support.apple.com/en-us/117737) |
| memory.max gb | 128 | [Apple spec](https://support.apple.com/en-us/117736) |
| io.usb4 ports | 3 | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| io.thunderbolt | TB4 | [Apple spec](https://support.apple.com/en-us/117737) |
| io.pcie | 1 apcie (internal) + 3 apciec (one per USB4 port) | [ADT t6031-j516c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6031-j516c.txt) |
| firmware.abi | 27.2 | [DT t6031-dcp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6031-dcp.dtsi) |
| firmware.note | DT DCP comment names the 14.x/27.2 firmware. ADT dumps exist for 26.6.2, 27.2 and 27.3. | [DT t6031-dcp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6031-dcp.dtsi) |
| configs | 16-core CPU (12P+4E), 40-core GPU | [Apple spec](https://support.apple.com/en-us/117736) |

## M3 Ultra

`m3-ultra` · SoC T6032 · M3 family · [series page](Series/M3.md)

Two T6031-class dies (t6032.dtsi includes t6031-base.dtsi and adds die-1 clusters). The ADT arm-io compatible says t6031; the ADT sgx compatible is gpu,t6032. No dcp (internal display) node in the J575d ADT, no isp/camera node. The DT has no GPU node yet and mesa names no chip for T6032, so gpu.gen is omitted (mesa has a G15D row with no SoC mapping). ADT acio nodes are acio,v2 (as on the TB5 M4 Pro/Max). memory.max_gb is the current Apple page value. No firmware version is named in its DT; ADT dumps exist for 26.6.2, 27.2 and 27.3.

Macs: [Mac Studio M3 Ultra](Boards/j575d.md)

| Field | Value | Source |
|---|---|---|
| adt arm io | t6031 | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| year | 2025 | [Apple spec](https://support.apple.com/en-us/122211) |
| dies | 2 | [DT t6032.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6032.dtsi) |
| process | 3 nm | [Apple spec](https://www.apple.com/newsroom/2025/03/apple-reveals-m3-ultra-taking-apple-silicon-to-a-new-extreme/) |
| cpu.p cores | 24 | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| cpu.e cores | 8 | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| cpu.p core | Everest | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| cpu.e core | Sawtooth | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| cpu.clusters | per die 1 E (4) + 2 P (6+6); 2 E + 4 P clusters total | [DT t6032.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6032.dtsi) |
| cpu.p max mhz | 4056 | [DT t6031-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6031-base.dtsi) |
| cpu.e max mhz | 2568 | [DT t6031-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6031-base.dtsi) |
| gpu.isa | AGX3B | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 60, 80 | [Apple spec](https://support.apple.com/en-us/122211) |
| ane.cores | 32 | [Apple spec](https://support.apple.com/en-us/122211) |
| display.internal dcp | 0 | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| display.dcpext | 8 | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| display.max external | 8 | [Apple spec](https://support.apple.com/en-us/122211) |
| media.avd | yes | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| media.ave | 4 | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| media.prores | 4 | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/122211) |
| media.jpeg | yes | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| media.scaler | yes | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| media.note | ADT: 2 avd, 4 ave, 4 apr, 4 jpeg, 4 scaler, 2 ane | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| memory.bandwidth gbs | 819 | [Apple spec](https://support.apple.com/en-us/122211) |
| memory.max gb | 512 | [Apple spec](https://support.apple.com/en-us/122211) |
| io.usb4 ports | 6 | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| io.thunderbolt | TB5 | [Apple spec](https://support.apple.com/en-us/122211) |
| io.pcie | 2 apcie (internal) + 6 apciec (one per USB4 port) | [ADT t6032-j575d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6032-j575d.txt) |
| configs | 28-core CPU (20P+8E), 60-core GPU, 32-core CPU (24P+8E), 80-core GPU | [Apple spec](https://support.apple.com/en-us/122211) |

## M4

`m4` · SoC T8132 · M4 family · [series page](Series/M4.md)

CPU compatibles: DT apple,donan-p / apple,donan-e; the ADT cpu nodes say apple,everest / apple,sawtooth. usb4_ports is the per-board max (J624 iMac: 4 acio; Airs and J623: 2; J604/J773g: 3). max_external 3 is the Mac mini; MacBooks take 2. The 8-core CPU config is the two-port iMac. P-core top OPP 4464 MHz measured as cpuinfo_max on J713.

Macs: [MacBook Air 13" M4](Boards/j713.md), [MacBook Pro 14" M4](Boards/j604.md), [MacBook Air 15" M4](Boards/j715.md), [Mac mini M4](Boards/j773g.md), [iMac 24" M4 (2 ports)](Boards/j623.md), [iMac 24" M4 (4 ports)](Boards/j624.md)

| Field | Value | Source |
|---|---|---|
| year | 2024 | [Apple spec](https://support.apple.com/en-us/121552) |
| dies | 1 | [DT t8132.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8132.dtsi) |
| process | 3 nm, second generation | [Apple spec](https://www.apple.com/newsroom/2024/05/apple-introduces-m4-chip/) |
| cpu.p cores | 4 | [ADT t8132-j713.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j713.txt) |
| cpu.e cores | 6 | [ADT t8132-j713.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j713.txt) |
| cpu.p core | Donan-P | [DT t8132.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8132.dtsi) |
| cpu.e core | Donan-E | [DT t8132.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8132.dtsi) |
| cpu.clusters | 1 E (6) + 1 P (4) | [DT t8132.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8132.dtsi) |
| cpu.p max mhz | 4464 | [DT t8132.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8132.dtsi) |
| cpu.e max mhz | 2892 | [DT t8132.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8132.dtsi) |
| cpu.isa | AArch64 + SME/SME2 (measured hwcaps; streaming vector length 64 bytes) | [board 20261205-board-sync.log](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j713/20261205-board-sync.log) |
| gpu.gen | G16G | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) + [DT t8132-gpu.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8132-gpu.dtsi) |
| gpu.isa | AGX3B | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 8, 10 | [Apple spec](https://support.apple.com/en-us/121556) + [Apple spec](https://support.apple.com/en-us/122209) + [Apple spec](https://support.apple.com/en-us/121552) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/122209) |
| isp.cameras | 1 front camera on laptops and iMacs; none on Mac mini (ADT isp0 + camera nodes) | [ADT t8132-j713.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j713.txt) |
| isp.note | DT compatible apple,t8132-isp | [ADT t8132-j713.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j713.txt) |
| display.internal dcp | 1 | [ADT t8132-j713.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j713.txt) |
| display.dcpext | 2 | [ADT t8132-j713.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j713.txt) |
| display.max external | 3 | [Apple spec](https://support.apple.com/en-us/121555) |
| media.avd | yes | [ADT t8132-j713.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j713.txt) |
| media.ave | 1 | [ADT t8132-j713.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j713.txt) |
| media.prores | 1 | [ADT t8132-j713.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j713.txt) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/122209) |
| media.jpeg | yes | [ADT t8132-j713.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j713.txt) |
| media.scaler | yes | [ADT t8132-j713.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j713.txt) |
| media.note | ADT: 1 avd, 1 ave, 1 apr, 2 jpeg, 1 scaler | [ADT t8132-j713.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j713.txt) |
| memory.bandwidth gbs | 120 | [Apple spec](https://support.apple.com/en-us/122209) |
| memory.max gb | 32 | [Apple spec](https://support.apple.com/en-us/122209) |
| io.usb4 ports | 4 | [ADT t8132-j624.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j624.txt) |
| io.thunderbolt | TB4 | [Apple spec](https://support.apple.com/en-us/121552) |
| io.pcie | 1 apcie (internal) + 1 apciec per USB4 port (2 to 4 by board) | [ADT t8132-j624.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8132-j624.txt) |
| firmware.abi | 26.6.2, 27.2 | [DT t8132-gpu.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8132-gpu.dtsi) |
| firmware.note | DT: the T8132 GPU depends on the 26.6.2 firmware; J713 DT comments describe macOS 27.2 iBoot handoff. ADT dumps exist for 26.6.2, 27.2 and 27.3. | [DT t8132-gpu.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8132-gpu.dtsi) |
| configs | 8-core CPU (4P+4E), 8-core GPU, 10-core CPU (4P+6E), 8-core GPU, 10-core CPU (4P+6E), 10-core GPU | [Apple spec](https://support.apple.com/en-us/121556) + [Apple spec](https://support.apple.com/en-us/122209) + [Apple spec](https://support.apple.com/en-us/121552) |

## M4 Pro

`m4-pro` · SoC T6040 · M4 family · [series page](Series/M4.md)

ADT quirk: the M4 Pro ADT arm-io compatible says t6041 (the M4 Max id) while the DT and the ADT sgx compatible (gpu,t6040) say t6040. The ADT cpus list 12 P + 4 E (full die); Apple sells at most 10P+4E. CPU compatibles: DT apple,brava-p / apple,brava-e; ADT apple,everest / apple,sawtooth. mesa: native identity G16S, but when the kernel runs chip 0x6040 on its G17 runtime (usc_generation AGX3, GPU HAL 200) agx_chip_from_identity() maps it to G17P (the A18 Pro contract; AGX3B + HAL200). max_external 3 is the Mac mini; MacBook Pros take 2. max_gb 64 is the Mac mini; MacBook Pros 48. P/E top OPPs 4512/2592 MHz measured as cpuinfo_max on J616s.

Macs: [MacBook Pro 16" M4 Pro](Boards/j616s.md), [MacBook Pro 14" M4 Pro](Boards/j614s.md), [Mac mini M4 Pro](Boards/j773s.md)

| Field | Value | Source |
|---|---|---|
| adt arm io | t6041 | [ADT t6040-j616s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6040-j616s.txt) |
| year | 2024 | [Apple spec](https://support.apple.com/en-us/121554) |
| dies | 1 | [DT t6040.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6040.dtsi) |
| process | 3 nm, second generation | [Apple spec](https://www.apple.com/newsroom/2024/10/apple-introduces-m4-pro-and-m4-max/) |
| cpu.p cores | 10 | [Apple spec](https://support.apple.com/en-us/121553) |
| cpu.e cores | 4 | [Apple spec](https://support.apple.com/en-us/121553) |
| cpu.p core | Brava-P | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| cpu.e core | Brava-E | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| cpu.clusters | 1 E (4) + 2 P (6+6 core slots described) | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| cpu.p max mhz | 4512 | [DT t6040.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6040.dtsi) |
| cpu.e max mhz | 2592 | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| cpu.isa | AArch64 + SME/SME2 (measured hwcaps; streaming vector length 64 bytes) | [board 20261205-board-sync.log](https://github.com/aurora-silicon/hardware-validation/blob/main/evidence/j616s/20261205-board-sync.log) |
| gpu.gen | G16S | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX3B | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.alt gen | G17P | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 16, 20 | [Apple spec](https://support.apple.com/en-us/121553) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/121554) |
| isp.cameras | 1 front camera on MacBook Pro; none on Mac mini (ADT isp0 + camera nodes) | [ADT t6040-j616s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6040-j616s.txt) |
| isp.note | DT compatible apple,t6041-isp (shared t604x.dtsi) | [ADT t6040-j616s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6040-j616s.txt) |
| display.internal dcp | 1 | [ADT t6040-j616s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6040-j616s.txt) |
| display.dcpext | 4 | [ADT t6040-j616s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6040-j616s.txt) |
| display.max external | 3 | [Apple spec](https://support.apple.com/en-us/121555) |
| media.avd | yes | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| media.ave | 1 | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| media.prores | 1 | [DT t6040-peripherals.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6040-peripherals.dtsi) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/121554) |
| media.jpeg | yes | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| media.scaler | yes | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| media.note | DT: 1 ave, 1 prores, 1 avd, 2 jpeg, 2 scaler. The ADT lists ave0 and ave1 (both compatible ave2) and 1 apr; Apple lists one video encode engine and the kernel uses one. | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| memory.bandwidth gbs | 273 | [Apple spec](https://support.apple.com/en-us/121555) |
| memory.max gb | 64 | [Apple spec](https://support.apple.com/en-us/121555) |
| io.usb4 ports | 3 | [ADT t6040-j616s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6040-j616s.txt) |
| io.thunderbolt | TB5 | [Apple spec](https://support.apple.com/en-us/121554) |
| io.pcie | 1 apcie (internal) + 3 apciec (one per USB4 port) | [ADT t6040-j616s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6040-j616s.txt) |
| firmware.abi | 26.6.2 | [DT t6040-j616s-usb3.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6040-j616s-usb3.dtsi) |
| firmware.note | DT J616s/J773s wiring comments cite the 26.6.2 ADT (J616s extdisp values from 25G83). ADT dumps exist for 26.6.2, 27.0, 27.2, 27.2.1 and 27.3. | [DT t6040-j616s-usb3.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6040-j616s-usb3.dtsi) |
| configs | 12-core CPU (8P+4E), 16-core GPU, 14-core CPU (10P+4E), 20-core GPU | [Apple spec](https://support.apple.com/en-us/121553) |

## M4 Max

`m4-max` · SoC T6041 · M4 family · [series page](Series/M4.md)

mesa: native identity G16C, but chip 0x6041 on the kernel's G17 runtime (AGX3, HAL 200) maps to G17P (AGX3B + HAL200), as for the M4 Pro. memory.bandwidth_gbs 546 is the 16-core CPU/40-core GPU config; the 14-core/32-core config is 410 GB/s. max_external 5 is the Mac Studio (4 over Thunderbolt + 1 HDMI, which macOS drives from the internal DCP per the J575c DT); MacBook Pros take 4. The MacBook Pros have 4 atc-phy but 3 acio (the fourth ATC is the HDMI DisplayPort path). CPU compatibles: DT apple,brava-p / apple,brava-e; ADT apple,everest / apple,sawtooth.

Macs: [MacBook Pro 14" M4 Max](Boards/j614c.md), [MacBook Pro 16" M4 Max](Boards/j616c.md), [Mac Studio M4 Max](Boards/j575c.md)

| Field | Value | Source |
|---|---|---|
| year | 2024 | [Apple spec](https://support.apple.com/en-us/121554) |
| dies | 1 | [DT t6041.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6041.dtsi) |
| process | 3 nm, second generation | [Apple spec](https://www.apple.com/newsroom/2024/10/apple-introduces-m4-pro-and-m4-max/) |
| cpu.p cores | 12 | [ADT t6041-j616c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j616c.txt) |
| cpu.e cores | 4 | [ADT t6041-j616c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j616c.txt) |
| cpu.p core | Brava-P | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| cpu.e core | Brava-E | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| cpu.clusters | 1 E (4) + 2 P (6+6) | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| cpu.p max mhz | 4512 | [DT t6041.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6041.dtsi) |
| cpu.e max mhz | 2592 | [DT t604x.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t604x.dtsi) |
| gpu.gen | G16C | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX3B | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.alt gen | G17P | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 32, 40 | [Apple spec](https://support.apple.com/en-us/121553) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/121554) |
| isp.cameras | 1 front camera on MacBook Pro; none on Mac Studio (ADT isp0 + camera nodes) | [ADT t6041-j616c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j616c.txt) |
| isp.note | DT compatible apple,t6041-isp | [ADT t6041-j616c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j616c.txt) |
| display.internal dcp | 1 | [ADT t6041-j575c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j575c.txt) |
| display.dcpext | 4 | [ADT t6041-j616c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j616c.txt) |
| display.max external | 5 | [Apple spec](https://support.apple.com/en-us/122211) |
| media.avd | yes | [ADT t6041-j616c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j616c.txt) |
| media.ave | 2 | [ADT t6041-j616c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j616c.txt) |
| media.prores | 2 | [ADT t6041-j616c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j616c.txt) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/121554) |
| media.jpeg | yes | [ADT t6041-j616c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j616c.txt) |
| media.scaler | yes | [ADT t6041-j616c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j616c.txt) |
| media.note | ADT: 1 avd, 2 ave, 2 apr, 2 jpeg, 2 scaler; DT avd compatible apple,t6041-max-avd | [ADT t6041-j616c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j616c.txt) |
| memory.bandwidth gbs | 546 | [Apple spec](https://support.apple.com/en-us/121554) |
| memory.max gb | 128 | [Apple spec](https://support.apple.com/en-us/121553) |
| io.usb4 ports | 4 | [ADT t6041-j575c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j575c.txt) |
| io.thunderbolt | TB5 | [Apple spec](https://support.apple.com/en-us/121554) |
| io.pcie | 1 apcie (internal) + 1 apciec per USB4 port (3 on MacBook Pro, 4 on Mac Studio) | [ADT t6041-j575c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6041-j575c.txt) |
| firmware.abi | 26.6.2, 27.0.1 | [DT t6041-j575c.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6041-j575c.dts) |
| firmware.note | DT comments cite the J614c/J616c 26.6.2 ADTs and the J575c 27.0.1 ADT. ADT dumps exist for 26.6.2, 27.2 and 27.3. | [DT t6041-j575c.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6041-j575c.dts) |
| configs | 14-core CPU (10P+4E), 32-core GPU, 16-core CPU (12P+4E), 40-core GPU | [Apple spec](https://support.apple.com/en-us/121553) |

## M5

`m5` · SoC T8142 · M5 family · [series page](Series/M5.md)

Apple calls the P tier "super" cores. The ADTs name the cores apple,everest (4) and apple,sawtooth (6), the M4 names; the kernel DT uses generic apple,t8142-p / apple,t8142-e. CPU clocks are the top OPPs of the J704 DT; the MacBook Air DT (t8142-j813-j815.dtsi) caps P at 4464 MHz and E at 2964 MHz (the firmware handoff state). usb4_ports is the J704 (3); the Airs have 2. The Airs' ADTs carry the Apple N1 wireless block (centauri), the J704's a plain wlan node, matching the spec pages (Wi-Fi 7/Thread on the Airs, Wi-Fi 6E on the J704).

Macs: [MacBook Air 13" M5](Boards/j813.md), [MacBook Air 15" M5](Boards/j815.md), [MacBook Pro 14" M5](Boards/j704.md)

| Field | Value | Source |
|---|---|---|
| year | 2025 | [Apple spec](https://support.apple.com/en-us/125405) |
| dies | 1 | [DT t8142.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8142.dtsi) |
| process | 3 nm, third generation | [Apple spec](https://www.apple.com/newsroom/2025/10/apple-unleashes-m5-the-next-big-leap-in-ai-performance-for-apple-silicon/) |
| cpu.p cores | 4 | [ADT t8142-j704.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8142-j704.txt) |
| cpu.e cores | 6 | [ADT t8142-j704.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8142-j704.txt) |
| cpu.p core | Everest | [ADT t8142-j704.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8142-j704.txt) |
| cpu.e core | Sawtooth | [ADT t8142-j704.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8142-j704.txt) |
| cpu.clusters | 1 E (6) + 1 P (4) | [DT t8142.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8142.dtsi) |
| cpu.p max mhz | 4608 | [DT t8142-j704.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8142-j704.dts) |
| cpu.e max mhz | 3048 | [DT t8142-j704.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8142-j704.dts) |
| gpu.gen | G17G | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX3C | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.neural accel | yes | [Apple spec](https://support.apple.com/en-us/125405) |
| gpu.cores | 8, 10 | [Apple spec](https://support.apple.com/en-us/126320) + [Apple spec](https://support.apple.com/en-us/125405) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/125405) |
| isp.compatible | apple,t8142-isp | [DT t8142-j813-isp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8142-j813-isp.dtsi) |
| isp.note | isp node in the J704, J813 and J815 ADTs; DT describes it for the J813 | [DT t8142-j813-isp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8142-j813-isp.dtsi) |
| display.internal dcp | 1 | [ADT t8142-j704.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8142-j704.txt) |
| display.dcpext | 2 | [ADT t8142-j704.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8142-j704.txt) |
| display.max external | 2 | [Apple spec](https://support.apple.com/en-us/125405) |
| media.avd | yes | [Apple spec](https://support.apple.com/en-us/125405) |
| media.ave | 1 | [Apple spec](https://support.apple.com/en-us/125405) |
| media.prores | 1 | [Apple spec](https://support.apple.com/en-us/125405) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/125405) |
| media.jpeg | yes | [DT t8142-peripherals.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8142-peripherals.dtsi) |
| media.scaler | yes | [DT t8142-peripherals.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8142-peripherals.dtsi) |
| memory.bandwidth gbs | 153 | [Apple spec](https://support.apple.com/en-us/125405) |
| memory.max gb | 32 | [Apple spec](https://support.apple.com/en-us/126320) |
| io.usb4 ports | 3 | [ADT t8142-j704.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8142-j704.txt) |
| io.thunderbolt | TB4 | [Apple spec](https://support.apple.com/en-us/125405) |
| io.n1 wireless | J813, J815 (not J704) | [ADT t8142-j813.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8142-j813.txt) |
| configs | 10-core CPU (4 super + 6 efficiency), 8-core GPU, 10-core CPU (4 super + 6 efficiency), 10-core GPU | [Apple spec](https://support.apple.com/en-us/126320) + [Apple spec](https://support.apple.com/en-us/125405) |

## M5 Pro

`m5-pro` · SoC T6050 · M5 family · [series page](Series/M5.md)

No efficiency cores: Apple sells the P tier as "super" and the M tier (apple,sawtooth) as "performance" cores, hence m_cores/m_core/m_max_mhz instead of e_*. Same SoC id as the M5 Max and M5 Ultra: the live J714s, K114s and K116s ADTs give platform-name t6050 and die-count 1, every T6050 ADT has arm-io compatible t6050, and the kernel DT builds the Pro boards on the same one-die t6050-max.dtsi (the loader prunes absent cores). The Max differs by two extra SPMI/PMIC buses (t6050-soc-max.dtsi), a second encoder and ProRes engine and the GPU variant. The redacted J716s and J873s ADTs are full-template dumps (36 CPU nodes, 2 ave nodes); the live Pro ADTs show 18 CPUs and 1 ave, matching the spec. The J873s spec page says USB4 up to 40Gb/s on its TB5 ports where the MacBook Pro pages say 120Gb/s.

Macs: [MacBook Pro 14" M5 Pro (OLED)](Boards/k114s.md), [MacBook Pro 14" M5 Pro](Boards/j714s.md), [MacBook Pro 16" M5 Pro](Boards/j716s.md), [Mac mini M5 Pro](Boards/j873s.md), [MacBook Pro 16" M5 Pro (OLED)](Boards/k116s.md)

| Field | Value | Source |
|---|---|---|
| year | 2026 | [Apple spec](https://support.apple.com/en-us/126318) |
| dies | 1 | [ADT t6050-j714s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j714s.txt) |
| process | 3 nm, third generation | [Apple spec](https://www.apple.com/newsroom/2026/03/apple-debuts-m5-pro-and-m5-max-to-supercharge-the-most-demanding-pro-workflows/) |
| cpu.p cores | 6 | [ADT t6050-j714s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j714s.txt) |
| cpu.m cores | 12 | [ADT t6050-j714s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j714s.txt) |
| cpu.p core | Everest | [ADT t6050-j714s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j714s.txt) |
| cpu.m core | Sawtooth | [ADT t6050-j714s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j714s.txt) |
| cpu.clusters | 1 P (6) + 2 M (6+6) | [DT t6050-max.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-max.dtsi) |
| cpu.p max mhz | 4608 | [DT t6050-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-base.dtsi) |
| cpu.m max mhz | 4380 | [DT t6050-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-base.dtsi) |
| gpu.gen | G17S | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX3C | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.neural accel | yes | [Apple spec](https://support.apple.com/en-us/126318) |
| gpu.cores | 16, 20 | [Apple spec](https://support.apple.com/en-us/126318) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/126318) |
| isp.compatible | apple,t6050-isp | [DT t6050-isp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-isp.dtsi) |
| isp.note | laptops only (isp0 in the MacBook Pro ADTs, none in the J873s Mac mini ADT) | [DT t6050-isp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-isp.dtsi) |
| display.internal dcp | 1 | [ADT t6050-j714s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j714s.txt) |
| display.dcpext | 4 | [ADT t6050-j714s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j714s.txt) |
| display.max external | 3 | [Apple spec](https://support.apple.com/en-us/126318) |
| media.avd | yes | [Apple spec](https://support.apple.com/en-us/126318) |
| media.ave | 1 | [ADT t6050-j714s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j714s.txt) |
| media.prores | 1 | [ADT t6050-j714s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j714s.txt) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/126318) |
| media.jpeg | yes | [DT t6050-media.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-media.dtsi) |
| media.scaler | yes | [DT t6050-media.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-media.dtsi) |
| memory.bandwidth gbs | 307 | [Apple spec](https://support.apple.com/en-us/126318) |
| memory.max gb | 64 | [Apple spec](https://support.apple.com/en-us/128108) |
| io.usb4 ports | 3 | [ADT t6050-j714s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j714s.txt) |
| io.thunderbolt | TB5 | [Apple spec](https://support.apple.com/en-us/126318) |
| io.n1 wireless | yes | [ADT t6050-j714s.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j714s.txt) |
| configs | 15-core CPU (5 super + 10 performance), 16-core GPU, 18-core CPU (6 super + 12 performance), 20-core GPU | [Apple spec](https://support.apple.com/en-us/126318) |

## M5 Max

`m5-max` · SoC T6050 · M5 family · [series page](Series/M5.md)

Alias t6051 is used only by aurorasilicon.org devices.json; no DT, ADT or mesa source uses it. Evidence that the M5 Max is T6050 in a one-die config, not a distinct SoC id: the live J716c ADT (27.2) gives platform-name t6050 and die-count 1; every Max ADT (J714c, J716c, K114c, K116c, J775c) has arm-io compatible t6050 and t6050 block compatibles (gpu,t6050, mcc,t6050); every Max board DT is apple,t6050 (the MacBook Pros build on t6050-max.dtsi plus t6050-soc-max.dtsi; t6050-j775c.dts is self-contained, one die, 18 CPUs); mesa admits "M5 Max (T6050, G17C)". The DT GPU compatible is apple,agx-g17c with apple,agx-g17s fallback; the J716c GPU DT describes four GPU clusters on one die. Bandwidth is 614 GB/s for the 40-core GPU and 460 GB/s for the 32-core GPU. max_external is 4 on the MacBook Pros; the J775c Mac Studio drives a fifth display over HDMI and has 4 TB5 ports (the laptops have 3).

Macs: [MacBook Pro 14" M5 Max](Boards/j714c.md), [MacBook Pro 16" M5 Max](Boards/j716c.md), [Mac Studio M5 Max](Boards/j775c.md), [MacBook Pro 14" M5 Max (OLED)](Boards/k114c.md), [MacBook Pro 16" M5 Max (OLED)](Boards/k116c.md)

| Field | Value | Source |
|---|---|---|
| aliases | t6051 | [site](https://github.com/aurora-silicon/aurora-silicon.github.io/blob/main/src/data/devices.json) |
| year | 2026 | [Apple spec](https://support.apple.com/en-us/126319) |
| dies | 1 | [ADT t6050-j716c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j716c.txt) |
| process | 3 nm, third generation | [Apple spec](https://www.apple.com/newsroom/2026/03/apple-debuts-m5-pro-and-m5-max-to-supercharge-the-most-demanding-pro-workflows/) |
| cpu.p cores | 6 | [ADT t6050-j716c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j716c.txt) |
| cpu.m cores | 12 | [ADT t6050-j716c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j716c.txt) |
| cpu.p core | Everest | [ADT t6050-j716c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j716c.txt) |
| cpu.m core | Sawtooth | [ADT t6050-j716c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j716c.txt) |
| cpu.clusters | 1 P (6) + 2 M (6+6) | [DT t6050-max.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-max.dtsi) |
| cpu.p max mhz | 4608 | [DT t6050-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-base.dtsi) |
| cpu.m max mhz | 4380 | [DT t6050-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-base.dtsi) |
| gpu.gen | G17C | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX3C | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.neural accel | yes | [Apple spec](https://support.apple.com/en-us/126319) |
| gpu.cores | 32, 40 | [Apple spec](https://support.apple.com/en-us/126318) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/126319) |
| isp.compatible | apple,t6050-isp | [DT t6050-isp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-isp.dtsi) |
| isp.note | laptops only (isp0 in the MacBook Pro ADTs, none in the J775c Mac Studio ADT) | [DT t6050-isp.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-isp.dtsi) |
| display.internal dcp | 1 | [ADT t6050-j716c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j716c.txt) |
| display.dcpext | 4 | [ADT t6050-j716c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j716c.txt) |
| display.max external | 4 | [Apple spec](https://support.apple.com/en-us/126319) |
| media.avd | yes | [Apple spec](https://support.apple.com/en-us/126319) |
| media.ave | 2 | [ADT t6050-j716c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j716c.txt) |
| media.prores | 2 | [ADT t6050-j716c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j716c.txt) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/126319) |
| media.jpeg | yes | [DT t6050-media.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-media.dtsi) |
| media.scaler | yes | [DT t6050-media.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-media.dtsi) |
| memory.bandwidth gbs | 614 | [Apple spec](https://support.apple.com/en-us/126319) |
| memory.max gb | 128 | [Apple spec](https://support.apple.com/en-us/126318) |
| io.usb4 ports | 4 | [ADT t6050-j775c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j775c.txt) |
| io.thunderbolt | TB5 | [Apple spec](https://support.apple.com/en-us/128107) |
| io.n1 wireless | yes | [ADT t6050-j716c.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j716c.txt) |
| configs | 18-core CPU (6 super + 12 performance), 32-core GPU, 18-core CPU (6 super + 12 performance), 40-core GPU | [Apple spec](https://support.apple.com/en-us/126318) |

## M5 Ultra

`m5-ultra` · SoC T6050 · M5 family · [series page](Series/M5.md)

Alias t6052 is used only by aurorasilicon.org devices.json; no DT, ADT or mesa source uses it. The M5 Ultra is two T6050 dies: t6050-ultra.dtsi instantiates the per-die template t6050-dieX.dtsi for die 0 and die 1 under the same apple,t6050 compatible; the J775d ADT (27.2 and 27.3) keeps arm-io compatible t6050 and doubles the per-die blocks of the one-die J775c (2 ANE, 2 AVD, 4 AVE, 4 JPEG, 4 scalers, 6 ATC PHYs and USB4 routers, 8 dcpext, no internal dcp); mesa: "G17D is the M5 Ultra: T6050 with two dies and eight clusters". CPU counts: the DT lists five cores per cluster (the 30-core part); the 36-core part follows from the spec and the six-core clusters of the one-die part. Apple gives bandwidth as 1.2TB/s.

Macs: [Mac Studio M5 Ultra](Boards/j775d.md)

| Field | Value | Source |
|---|---|---|
| aliases | t6052 | [site](https://github.com/aurora-silicon/aurora-silicon.github.io/blob/main/src/data/devices.json) |
| year | 2026 | [Apple spec](https://support.apple.com/en-us/128107) |
| dies | 2 | [DT t6050-ultra.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-ultra.dtsi) |
| process | 3 nm, third generation | [Apple spec](https://www.apple.com/newsroom/2026/08/apple-introduces-m6-and-m5-ultra-for-a-big-leap-in-performance-and-ai-compute/) |
| cpu.p cores | 12 | [Apple spec](https://support.apple.com/en-us/128107) |
| cpu.m cores | 24 | [Apple spec](https://support.apple.com/en-us/128107) |
| cpu.p core | Everest | [DT t6050-ultra.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-ultra.dtsi) |
| cpu.m core | Sawtooth | [DT t6050-ultra.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-ultra.dtsi) |
| cpu.clusters | 2 dies x (1 P (6) + 2 M (6+6)) | [ADT t6050-j775d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j775d.txt) |
| cpu.p max mhz | 4608 | [DT t6050-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-base.dtsi) |
| cpu.m max mhz | 4380 | [DT t6050-base.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t6050-base.dtsi) |
| gpu.gen | G17D | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX3C | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.neural accel | yes | [Apple spec](https://support.apple.com/en-us/128107) |
| gpu.cores | 64, 80 | [Apple spec](https://support.apple.com/en-us/128107) |
| ane.cores | 32 | [Apple spec](https://support.apple.com/en-us/128107) |
| display.internal dcp | 0 | [ADT t6050-j775d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j775d.txt) |
| display.dcpext | 8 | [ADT t6050-j775d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j775d.txt) |
| display.max external | 8 | [Apple spec](https://support.apple.com/en-us/128107) |
| media.avd | 2 | [ADT t6050-j775d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j775d.txt) |
| media.ave | 4 | [ADT t6050-j775d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j775d.txt) |
| media.prores | 4 | [ADT t6050-j775d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j775d.txt) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/128107) |
| media.jpeg | yes | [ADT t6050-j775d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j775d.txt) |
| media.scaler | yes | [ADT t6050-j775d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j775d.txt) |
| memory.bandwidth gbs | 1200 | [Apple spec](https://support.apple.com/en-us/128107) |
| memory.max gb | 512 | [Apple spec](https://support.apple.com/en-us/128107) |
| io.usb4 ports | 6 | [ADT t6050-j775d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j775d.txt) |
| io.thunderbolt | TB5 | [Apple spec](https://support.apple.com/en-us/128107) |
| io.n1 wireless | yes | [ADT t6050-j775d.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t6050-j775d.txt) |
| configs | 30-core CPU (10 super + 20 performance), 64-core GPU, 36-core CPU (12 super + 24 performance), 80-core GPU | [Apple spec](https://support.apple.com/en-us/128107) |

## M6

`m6` · SoC T8152 · M6 family · [series page](Series/M6.md)

Three CPU tiers. The DT names them apple,t8152-e / -p / -m; the ADTs call the two P cores apple,everest and all ten other cores apple,sawtooth, so m_core and e_core share the ADT name. p_max_mhz is the top of the shared P+M table in the J873g DT (whether the M cores reach it is not established); e_max_mhz is the E table's top. The ADTs' arm-io compatible is redacted. Bandwidth is 170 GB/s with 24/32 GB and 153 GB/s with 16 GB. max_external is the Mac mini (3, the third at up to 5K over TB or 4K over HDMI); the J804 and the four-port iMac drive 2. usb4_ports is the four-port iMac (J833ct ADT: 4 USB4 routers); J804 and J873g have 3. The iMac 10-core/10-core GPU config is the two-port model; which iMac board(s) J833ct covers is not established.

Macs: [MacBook Pro 14" M6](Boards/j804.md), [Mac mini M6](Boards/j873g.md), [iMac 24" M6](Boards/j833ct.md)

| Field | Value | Source |
|---|---|---|
| year | 2026 | [Apple spec](https://support.apple.com/en-us/148300) |
| dies | 1 | [DT t8152.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8152.dtsi) |
| process | 2 nm | [Apple spec](https://www.apple.com/newsroom/2026/08/apple-introduces-m6-and-m5-ultra-for-a-big-leap-in-performance-and-ai-compute/) |
| cpu.p cores | 2 | [DT t8152-j873g.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8152-j873g.dts) |
| cpu.m cores | 4 | [DT t8152-j873g.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8152-j873g.dts) |
| cpu.e cores | 6 | [DT t8152-j873g.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8152-j873g.dts) |
| cpu.p core | Everest | [ADT t8152-j873g.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8152-j873g.txt) |
| cpu.m core | Sawtooth | [ADT t8152-j873g.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8152-j873g.txt) |
| cpu.e core | Sawtooth | [ADT t8152-j873g.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8152-j873g.txt) |
| cpu.clusters | 1 E (6) + 1 P (2) + 1 M (4); P and M share a performance domain | [DT t8152-j873g.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8152-j873g.dts) |
| cpu.p max mhz | 4788 | [DT t8152-j873g.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8152-j873g.dts) |
| cpu.e max mhz | 2940 | [DT t8152-j873g.dts](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8152-j873g.dts) |
| gpu.gen | G18G | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX3D | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.neural accel | yes | [Apple spec](https://support.apple.com/en-us/148300) |
| gpu.cores | 10, 12 | [Apple spec](https://support.apple.com/en-us/148298) + [Apple spec](https://support.apple.com/en-us/148300) |
| ane.cores | 32 | [Apple spec](https://support.apple.com/en-us/148300) |
| ane.note | Apple lists a dual 16-core Neural Engine; the ADTs have two ANE nodes (ane, ane1) | [ADT t8152-j804.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8152-j804.txt) |
| isp.note | isp node in the J804 and J833ct ADTs, none in the J873g Mac mini ADT | [ADT t8152-j804.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8152-j804.txt) |
| display.internal dcp | 1 | [ADT t8152-j804.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8152-j804.txt) |
| display.dcpext | 2 | [ADT t8152-j804.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8152-j804.txt) |
| display.max external | 3 | [Apple spec](https://support.apple.com/en-us/128108) |
| media.avd | yes | [Apple spec](https://support.apple.com/en-us/148300) |
| media.ave | 1 | [Apple spec](https://support.apple.com/en-us/148300) |
| media.prores | 1 | [Apple spec](https://support.apple.com/en-us/148300) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/148300) |
| media.jpeg | yes | [ADT t8152-j804.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8152-j804.txt) |
| media.scaler | yes | [ADT t8152-j804.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8152-j804.txt) |
| memory.bandwidth gbs | 170 | [Apple spec](https://support.apple.com/en-us/148300) |
| memory.max gb | 32 | [Apple spec](https://support.apple.com/en-us/148300) |
| io.usb4 ports | 4 | [ADT t8152-j833ct.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8152-j833ct.txt) |
| io.thunderbolt | TB4 | [Apple spec](https://support.apple.com/en-us/148300) |
| io.n1 wireless | yes | [ADT t8152-j804.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8152-j804.txt) |
| configs | 10-core CPU (2 super + 3 performance + 5 efficiency), 10-core GPU, 12-core CPU (2 super + 4 performance + 6 efficiency), 12-core GPU | [Apple spec](https://support.apple.com/en-us/148298) + [Apple spec](https://support.apple.com/en-us/148300) |

## A18 Pro

`a18-pro` · SoC T8140 · A18 Pro family · [series page](Series/A18-Pro.md)

MacBook Neo SoC (year = the Mac's). The ADTs name the cores apple,everest (2) and apple,sawtooth (4); the kernel DT uses apple,tahiti-p / apple,tahiti-e. mesa's G17P is an AGX3B + HAL200 profile it also applies to the M4 Pro and M4 Max on the G17 kernel runtime; its only native A18 Pro member is this chip. No Thunderbolt/USB4: one ATC PHY (USB 3 10Gb/s with DisplayPort) plus a USB 2 port. The ADT has two encoder nodes (ave, ave1); the encoder count is left out until the second one is identified. No Apple N1 (plain wlan node, Wi-Fi 6E).

Macs: [MacBook Neo](Boards/j700.md)

| Field | Value | Source |
|---|---|---|
| year | 2026 | [Apple spec](https://support.apple.com/en-us/126322) |
| dies | 1 | [DT t8140.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8140.dtsi) |
| cpu.p cores | 2 | [ADT t8140-j700.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8140-j700.txt) |
| cpu.e cores | 4 | [ADT t8140-j700.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8140-j700.txt) |
| cpu.p core | Everest | [ADT t8140-j700.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8140-j700.txt) |
| cpu.e core | Sawtooth | [ADT t8140-j700.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8140-j700.txt) |
| cpu.clusters | 1 E (4) + 1 P (2) | [DT t8140.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8140.dtsi) |
| cpu.p max mhz | 4044 | [DT t8140.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8140.dtsi) |
| cpu.e max mhz | 2424 | [DT t8140.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8140.dtsi) |
| gpu.gen | G17P | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.isa | AGX3B | [Mesa agx_chip.h](https://github.com/aurora-silicon/mesa/blob/aurora-wip/src/asahi/lib/agx_chip.h) |
| gpu.cores | 5 | [Apple spec](https://support.apple.com/en-us/126322) |
| ane.cores | 16 | [Apple spec](https://support.apple.com/en-us/126322) |
| isp.compatible | apple,t8140-isp | [DT t8140.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8140.dtsi) |
| display.internal dcp | 1 | [ADT t8140-j700.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8140-j700.txt) |
| display.dcpext | 1 | [ADT t8140-j700.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8140-j700.txt) |
| display.max external | 1 | [Apple spec](https://support.apple.com/en-us/126322) |
| media.avd | yes | [DT t8140.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8140.dtsi) |
| media.prores | 1 | [DT t8140.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8140.dtsi) |
| media.av1 decode | yes | [Apple spec](https://support.apple.com/en-us/126322) |
| media.jpeg | yes | [DT t8140.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8140.dtsi) |
| media.scaler | yes | [DT t8140.dtsi](https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/t8140.dtsi) |
| memory.bandwidth gbs | 60 | [Apple spec](https://support.apple.com/en-us/126322) |
| memory.max gb | 8 | [Apple spec](https://support.apple.com/en-us/126322) |
| io.usb4 ports | 0 | [ADT t8140-j700.txt](https://github.com/aurora-silicon/adt-collection/blob/main/27.2/t8140-j700.txt) |
| io.thunderbolt | none | [Apple spec](https://support.apple.com/en-us/126322) |
| io.n1 wireless | no | [Apple spec](https://support.apple.com/en-us/126322) |
| configs | 6-core CPU (2P+4E), 5-core GPU | [Apple spec](https://support.apple.com/en-us/126322) |

## A12Z Bionic (Developer Transition Kit)

`a12z` · SoC T8027 · DTK family · [series page](Series/DTK.md)

Only in the 2020 Developer Transition Kit (J273a), an easter-egg column on the board; not a Linux target.

| Field | Value | Source |
|---|---|---|
| cpu.p cores | 4 | [ADT t8027-j273a.txt](https://github.com/aurora-silicon/adt-collection/blob/main/11.0.1/t8027-j273a.txt) |
| cpu.e cores | 4 | [ADT t8027-j273a.txt](https://github.com/aurora-silicon/adt-collection/blob/main/11.0.1/t8027-j273a.txt) |
| cpu.p core | Vortex | [ADT t8027-j273a.txt](https://github.com/aurora-silicon/adt-collection/blob/main/11.0.1/t8027-j273a.txt) |
| cpu.e core | Tempest | [ADT t8027-j273a.txt](https://github.com/aurora-silicon/adt-collection/blob/main/11.0.1/t8027-j273a.txt) |

