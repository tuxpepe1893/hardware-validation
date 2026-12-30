# Chips and variants

[Back to the board](README.md) · [Chips](Chips.md) · [GPUs](GPUs.md) · [Boards](Boards/README.md)

Every version of every Apple silicon Mac: 43 chip variants in 65 models, 101 versions in all. Each version has its own line and its own mark.

✅ started · ⚠️ ran, start only partly shown · ❔ the model has started, but nobody recorded which version · ⬜ no start recorded, which doesn't mean it can't work.

So far: 44 ✅, 12 ⚠️, 18 ❔, 27 ⬜. **Do you have one of the ❔ or ⬜?** [Tell us](CONTRIBUTING.md), one start is enough.

Search it: `tools/ledger find A3404`, `tools/ledger variants j700`, `tools/ledger filter --soc T6050 --never-run` ([how to](CONTRIBUTING.md#chips-variants-and-parts)). For scripts: [`data/ledger.json`](data/ledger.json).

Go to: [M1](#m1) · [M2](#m2) · [M3](#m3) · [M4](#m4) · [M5](#m5) · [M6](#m6) · [A18 Pro](#a18-pro) · [No start recorded](#no-start-recorded) · [NVRAM chips](#nvram-chips) · [Where sources disagree](#where-sources-disagree)

## M1

### M1

T8103 · 5 nm · G13G GPU · [more](Chips.md#m1)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 8 (4P+4E) | 7 | [MacBook Air (M1, 2020)](Boards/j313.md#versions-of-this-mac) `j313` | 8, 16 GB | 68.25 GB/s | 128, 256, 512 GB, 1, 2 TB |  | ✅ [started (outside tester, kernel `e5ad5200035c`)](evidence/j313/20261216-rtb1-e5ad5200-suite.log) |
| 8 (4P+4E) | 7 | [iMac (24-inch, 2x USB-C, M1, 2021)](Boards/j457.md#versions-of-this-mac) `j457` | 8, 16 GB | 68.25 GB/s | 256, 512 GB, 1, 2 TB | Ethernet none or 1 Gb | ⬜ no start recorded |
| 8 (4P+4E) | 8 | [MacBook Air (M1, 2020)](Boards/j313.md#versions-of-this-mac) `j313` | 8, 16 GB | 68.25 GB/s | 128, 256, 512 GB, 1, 2 TB |  | ⬜ no start recorded |
| 8 (4P+4E) | 8 | [MacBook Pro (13-inch, M1, 2020)](Boards/j293.md#versions-of-this-mac) `j293` | 8, 16 GB | 68.25 GB/s | 256, 512 GB, 1, 2 TB |  | ⚠️ [ran, start only partly shown](Boards/j293.md#validation) |
| 8 (4P+4E) | 8 | [Mac mini (M1, 2020)](Boards/j274.md#versions-of-this-mac) `j274` | 8, 16 GB | 68.25 GB/s | 256, 512 GB, 1, 2 TB | Ethernet 1 Gb or 10 Gb | ✅ [started (kernel `9017509234a5`)](Boards/j274.md#validation) |
| 8 (4P+4E) | 8 | [iMac (24-inch, 4x USB-C, M1, 2021)](Boards/j456.md#versions-of-this-mac) `j456` | 8, 16 GB | 68.25 GB/s | 256, 512 GB, 1, 2 TB |  | ⬜ no start recorded |

### M1 Pro

T6000 · 5 nm · G13X GPU · 1 video encode and 1 ProRes engine · [more](Chips.md#m1-pro)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 8 (6P+2E) | 14 | [MacBook Pro (14-inch, M1 Pro, 2021)](Boards/j314s.md#versions-of-this-mac) `j314s` | 16, 32 GB | 200 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ⚠️ [ran, start only partly shown (outside tester)](evidence/j314s/20261214-linux5923-deep-resume.md) |
| 10 (8P+2E) | 14 | [MacBook Pro (14-inch, M1 Pro, 2021)](Boards/j314s.md#versions-of-this-mac) `j314s` | 16, 32 GB | 200 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ⬜ no start recorded |
| 10 (8P+2E) | 16 | [MacBook Pro (16-inch, M1 Pro, 2021)](Boards/j316s.md#versions-of-this-mac) `j316s` | 16, 32 GB | 200 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ✅ [started (kernel `5d87fa79150a`)](Boards/j316s.md#validation) |
| 10 (8P+2E) | 16 | [MacBook Pro (14-inch, M1 Pro, 2021)](Boards/j314s.md#versions-of-this-mac) `j314s` | 16, 32 GB | 200 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ⬜ no start recorded |

### M1 Max

T6001 · 5 nm · G13X GPU · 2 video encode and 2 ProRes engines · [more](Chips.md#m1-max)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 10 (8P+2E) | 24 | [MacBook Pro (14-inch, M1 Max, 2021)](Boards/j314c.md#versions-of-this-mac) `j314c` | 32, 64 GB | 400 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |
| 10 (8P+2E) | 24 | [MacBook Pro (16-inch, M1 Max, 2021)](Boards/j316c.md#versions-of-this-mac) `j316c` | 32, 64 GB | 400 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ⬜ no start recorded |
| 10 (8P+2E) | 24 | [Mac Studio (M1 Max, 2022)](Boards/j375c.md#versions-of-this-mac) `j375c` | 32, 64 GB | 400 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |
| 10 (8P+2E) | 32 | [MacBook Pro (14-inch, M1 Max, 2021)](Boards/j314c.md#versions-of-this-mac) `j314c` | 32, 64 GB | 400 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |
| 10 (8P+2E) | 32 | [MacBook Pro (16-inch, M1 Max, 2021)](Boards/j316c.md#versions-of-this-mac) `j316c` | 32, 64 GB | 400 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ✅ [started (outside tester, kernel `1675a623`)](evidence/j316c/20261206-board-rows.log) |
| 10 (8P+2E) | 32 | [Mac Studio (M1 Max, 2022)](Boards/j375c.md#versions-of-this-mac) `j375c` | 32, 64 GB | 400 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |

### M1 Ultra

T6002 · 5 nm · G13X GPU · 2 dies · 4 video encode and 4 ProRes engines · [more](Chips.md#m1-ultra)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 20 (16P+4E) | 48 | [Mac Studio (M1 Ultra, 2022)](Boards/j375d.md#versions-of-this-mac) `j375d` | 64, 128 GB | 800 GB/s | 1, 2, 4, 8 TB |  | ⬜ no start recorded |
| 20 (16P+4E) | 64 | [Mac Studio (M1 Ultra, 2022)](Boards/j375d.md#versions-of-this-mac) `j375d` | 64, 128 GB | 800 GB/s | 1, 2, 4, 8 TB |  | ⬜ no start recorded |

## M2

### M2

T8112 · 5 nm, second generation · G14G GPU · 1 video encode and 1 ProRes engine · [more](Chips.md#m2)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 8 (4P+4E) | 8 | [MacBook Air (13-inch, M2, 2022)](Boards/j413.md#versions-of-this-mac) `j413` | 8, 16, 24 GB | 100 GB/s | 256, 512 GB, 1, 2 TB |  | ✅ [started (ours, kernel `b06c27f1b913`)](evidence/j413/20261218-b1-sweep-b06c27f1.md) |
| 8 (4P+4E) | 10 | [MacBook Air (13-inch, M2, 2022)](Boards/j413.md#versions-of-this-mac) `j413` | 8, 16, 24 GB | 100 GB/s | 256, 512 GB, 1, 2 TB |  | ✅ [started (team, kernel `1ce5def3908e`)](evidence/j413/20261226-1ce5def3-hands-on.md) |
| 8 (4P+4E) | 10 | [Mac mini (M2, 2023)](Boards/j473.md#versions-of-this-mac) `j473` | 8, 16, 24 GB | 100 GB/s | 256, 512 GB, 1, 2 TB | Ethernet 1 Gb or 10 Gb | ✅ [started (kernel `8062547142f4`)](Boards/j473.md#validation) |
| 8 (4P+4E) | 10 | [MacBook Air (15-inch, M2, 2023)](Boards/j415.md#versions-of-this-mac) `j415` | 8, 16, 24 GB | 100 GB/s | 256, 512 GB, 1, 2 TB |  | ✅ [started (outside tester, kernel `7.3.0.aurora`)](https://github.com/aurora-silicon/alarm-aurora/issues/970) |
| 8 (4P+4E) | 10 | [MacBook Pro (13-inch, M2, 2022)](Boards/j493.md#versions-of-this-mac) `j493` | 8, 16, 24 GB | 100 GB/s | 256, 512 GB, 1, 2 TB |  | ⚠️ [ran, start only partly shown](Boards/j493.md#validation) |

### M2 Pro

T6020 · 5 nm, second generation · G14X GPU · 1 video encode and 1 ProRes engine · [more](Chips.md#m2-pro)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 10 (6P+4E) | 16 | [MacBook Pro (14-inch, M2 Pro, 2023)](Boards/j414s.md#versions-of-this-mac) `j414s` | 16, 32 GB | 200 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ✅ [started (outside tester, kernel `de3d42b76e4f`)](evidence/j414s/20261226-omarchy-beta4-7.4.0-aurora22.md) |
| 10 (6P+4E) | 16 | [Mac mini (M2 Pro, 2023)](Boards/j474s.md#versions-of-this-mac) `j474s` | 16, 32 GB | 200 GB/s | 512 GB, 1, 2, 4, 8 TB | Ethernet 1 Gb or 10 Gb | ⬜ no start recorded |
| 12 (8P+4E) | 19 | [MacBook Pro (14-inch, M2 Pro, 2023)](Boards/j414s.md#versions-of-this-mac) `j414s` | 16, 32 GB | 200 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ⬜ no start recorded |
| 12 (8P+4E) | 19 | [MacBook Pro (16-inch, M2 Pro, 2023)](Boards/j416s.md#versions-of-this-mac) `j416s` | 16, 32 GB | 200 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ⚠️ [ran, start only partly shown](evidence/j416s) |
| 12 (8P+4E) | 19 | [Mac mini (M2 Pro, 2023)](Boards/j474s.md#versions-of-this-mac) `j474s` | 16, 32 GB | 200 GB/s | 512 GB, 1, 2, 4, 8 TB | Ethernet 1 Gb or 10 Gb | ⬜ no start recorded |

### M2 Max

T6021 · 5 nm, second generation · G14X GPU · 2 video encode and 2 ProRes engines · [more](Chips.md#m2-max)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 12 (8P+4E) | 30 | [MacBook Pro (14-inch, M2 Max, 2023)](Boards/j414c.md#versions-of-this-mac) `j414c` | 32, 64 GB | 400 GB/s | 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |
| 12 (8P+4E) | 30 | [MacBook Pro (16-inch, M2 Max, 2023)](Boards/j416c.md#versions-of-this-mac) `j416c` | 32, 64 GB | 400 GB/s | 1, 2, 4, 8 TB |  | ✅ [started (outside tester, kernel `c0a478db512b`)](https://github.com/aurora-silicon/linux/pull/4177) |
| 12 (8P+4E) | 30 | [Mac Studio (M2 Max, 2023)](Boards/j475c.md#versions-of-this-mac) `j475c` | 32, 64 GB | 400 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |
| 12 (8P+4E) | 38 | [MacBook Pro (14-inch, M2 Max, 2023)](Boards/j414c.md#versions-of-this-mac) `j414c` | 32, 64, 96 GB | 400 GB/s | 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |
| 12 (8P+4E) | 38 | [MacBook Pro (16-inch, M2 Max, 2023)](Boards/j416c.md#versions-of-this-mac) `j416c` | 32, 64, 96 GB | 400 GB/s | 1, 2, 4, 8 TB |  | ⬜ no start recorded |
| 12 (8P+4E) | 38 | [Mac Studio (M2 Max, 2023)](Boards/j475c.md#versions-of-this-mac) `j475c` | 32, 64, 96 GB | 400 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |

### M2 Ultra

T6022 · 5 nm, second generation · G14X GPU · 2 dies · 4 video encode and 4 ProRes engines · [more](Chips.md#m2-ultra)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 24 (16P+8E) | 60 | [Mac Studio (M2 Ultra, 2023)](Boards/j475d.md#versions-of-this-mac) `j475d` | 64, 128, 192 GB | 800 GB/s | 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |
| 24 (16P+8E) | 60 | [Mac Pro (M2 Ultra, 2023)](Boards/j180d.md#versions-of-this-mac) `j180d` | 64, 128, 192 GB | 800 GB/s | 1, 2, 4, 8 TB |  | ⬜ no start recorded |
| 24 (16P+8E) | 76 | [Mac Studio (M2 Ultra, 2023)](Boards/j475d.md#versions-of-this-mac) `j475d` | 64, 128, 192 GB | 800 GB/s | 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |
| 24 (16P+8E) | 76 | [Mac Pro (M2 Ultra, 2023)](Boards/j180d.md#versions-of-this-mac) `j180d` | 64, 128, 192 GB | 800 GB/s | 1, 2, 4, 8 TB |  | ⬜ no start recorded |

## M3

### M3

T8122 · 3 nm · G15G GPU · 1 video encode and 1 ProRes engine · [more](Chips.md#m3)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 8 (4P+4E) | 8 | [MacBook Air (13-inch, M3, 2024)](Boards/j613.md#versions-of-this-mac) `j613` | 8, 16, 24 GB | 100 GB/s | 256, 512 GB, 1, 2 TB |  | ❔ the model has started, this version wasn't recorded |
| 8 (4P+4E) | 8 | [iMac (24-inch, 2x USB-C, M3, 2023)](Boards/j433.md#versions-of-this-mac) `j433` | 8, 16, 24 GB | 100 GB/s | 256, 512 GB, 1 TB | Ethernet none or 1 Gb | ⬜ no start recorded |
| 8 (4P+4E) | 10 | [MacBook Air (13-inch, M3, 2024)](Boards/j613.md#versions-of-this-mac) `j613` | 8, 16, 24 GB | 100 GB/s | 256, 512 GB, 1, 2 TB |  | ✅ [started (outside tester)](https://github.com/aurora-silicon/aura/pull/5) |
| 8 (4P+4E) | 10 | [MacBook Air (15-inch, M3, 2024)](Boards/j615.md#versions-of-this-mac) `j615` | 8, 16, 24 GB | 100 GB/s | 256, 512 GB, 1, 2 TB |  | ✅ [started (kernel `ec75a78e4884`)](Boards/j615.md#validation) |
| 8 (4P+4E) | 10 | [MacBook Pro (14-inch, M3, 2023)](Boards/j504.md#versions-of-this-mac) `j504` | 8, 16, 24 GB | 100 GB/s | 512 GB, 1, 2 TB |  | ✅ [started (outside tester, kernel `7.3.0.aurora`)](https://github.com/aurora-silicon/linux/pull/524) |
| 8 (4P+4E) | 10 | [iMac (24-inch, 4x USB-C, M3, 2023)](Boards/j434.md#versions-of-this-mac) `j434` | 8, 16, 24 GB | 100 GB/s | 256, 512 GB, 1, 2 TB |  | ⬜ no start recorded |

### M3 Pro

T6030 · 3 nm · G15S GPU · 1 video encode and 1 ProRes engine · [more](Chips.md#m3-pro)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 11 (5P+6E) | 14 | [MacBook Pro (14-inch, M3 Pro, Nov 2023)](Boards/j514s.md#versions-of-this-mac) `j514s` | 18, 36 GB | 150 GB/s | 512 GB, 1, 2, 4 TB |  | ✅ [started (outside tester, kernel `f5f6446c0265`)](evidence/j514s/20261206-debian-7.3.0-9-with-sleep.log) |
| 12 (6P+6E) | 18 | [MacBook Pro (14-inch, M3 Pro, Nov 2023)](Boards/j514s.md#versions-of-this-mac) `j514s` | 18, 36 GB | 150 GB/s | 512 GB, 1, 2, 4 TB |  | ⬜ no start recorded |
| 12 (6P+6E) | 18 | [MacBook Pro (16-inch, M3 Pro, Nov 2023)](Boards/j516s.md#versions-of-this-mac) `j516s` | 18, 36 GB | 150 GB/s | 512 GB, 1, 2, 4 TB |  | ✅ [started (kernel `c0afbd055f33`)](Boards/j516s.md#validation) |

### M3 Max (14-core CPU)

T6034 · 3 nm · None GPU · 2 video encode and 2 ProRes engines · [more](Chips.md#m3-max-14-core-cpu)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 14 (10P+4E) | 30 | [MacBook Pro (14-inch, M3 Max, 14 CPU cores, Nov 2023)](Boards/j514m.md#versions-of-this-mac) `j514m` | 36, 96 GB | 300 GB/s | 1, 2, 4, 8 TB |  | ⚠️ [ran, start only partly shown](evidence/j514m) |
| 14 (10P+4E) | 30 | [MacBook Pro (16-inch, M3 Max, 14 CPU cores, Nov 2023)](Boards/j516m.md#versions-of-this-mac) `j516m` | 36, 96 GB | 300 GB/s | 1, 2, 4, 8 TB |  | ⚠️ [ran, start only partly shown](evidence/j516m) |

### M3 Max (16-core CPU)

T6031 · 3 nm · G15C GPU · 2 video encode and 2 ProRes engines · [more](Chips.md#m3-max-16-core-cpu)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 16 (12P+4E) | 40 | [MacBook Pro (14-inch, M3 Max, 16 CPU cores, Nov 2023)](Boards/j514c.md#versions-of-this-mac) `j514c` | 48, 64, 128 GB | 400 GB/s | 1, 2, 4, 8 TB |  | ⚠️ [ran, start only partly shown (outside tester, kernel `fc5dbfef4b12`)](https://github.com/aurora-silicon/linux/pull/4410) |
| 16 (12P+4E) | 40 | [MacBook Pro (16-inch, M3 Max, 16 CPU cores, Nov 2023)](Boards/j516c.md#versions-of-this-mac) `j516c` | 48, 64, 128 GB | 400 GB/s | 1, 2, 4, 8 TB |  | ✅ [started (kernel `cff875630c61`)](Boards/j516c.md#validation) |

### M3 Ultra

T6032 · 3 nm · None GPU · 2 dies · 4 video encode and 4 ProRes engines · [more](Chips.md#m3-ultra)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 28 (20P+8E) | 60 | [Mac Studio (M3 Ultra, 2025)](Boards/j575d.md#versions-of-this-mac) `j575d` | 96, 256 GB | 819 GB/s | 1, 2, 4, 8, 16 TB |  | ⬜ no start recorded |
| 32 (24P+8E) | 80 | [Mac Studio (M3 Ultra, 2025)](Boards/j575d.md#versions-of-this-mac) `j575d` | 96, 256 GB (earlier also 512 GB) | 819 GB/s | 1, 2, 4, 8, 16 TB |  | ⬜ no start recorded |

## M4

### M4

T8132 · 3 nm, second generation · G16G GPU · 1 video encode and 1 ProRes engine · [more](Chips.md#m4)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 8 (4P+4E) | 8 | [iMac (24-inch, 2x USB-C, M4, 2024)](Boards/j623.md#versions-of-this-mac) `j623` | 16, 24 GB | 120 GB/s | 256, 512 GB, 1 TB | Ethernet none or 1 Gb | ⬜ no start recorded |
| 10 (4P+6E) | 8 | [MacBook Air (13-inch, M4, 2025)](Boards/j713.md#versions-of-this-mac) `j713` | 16, 24, 32 GB | 120 GB/s | 256, 512 GB, 1, 2 TB |  | ✅ [started (ours, kernel `b06c27f1b913`)](evidence/j713/20261218-b1-sweep-b06c27f1.md) |
| 10 (4P+6E) | 10 | [MacBook Air (13-inch, M4, 2025)](Boards/j713.md#versions-of-this-mac) `j713` | 16, 24, 32 GB | 120 GB/s | 256, 512 GB, 1, 2 TB |  | ⬜ no start recorded |
| 10 (4P+6E) | 10 | [MacBook Pro (14-inch, M4, 2024)](Boards/j604.md#versions-of-this-mac) `j604` | 16, 24, 32 GB | 120 GB/s | 512 GB, 1, 2 TB | nano-texture glass | ⚠️ [ran, start only partly shown](Boards/j604.md#validation) |
| 10 (4P+6E) | 10 | [MacBook Air (15-inch, M4, 2025)](Boards/j715.md#versions-of-this-mac) `j715` | 16, 24, 32 GB | 120 GB/s | 256, 512 GB, 1, 2 TB |  | ✅ [started (kernel `18caeca80831`)](Boards/j715.md#validation) |
| 10 (4P+6E) | 10 | [Mac mini (M4, 2024)](Boards/j773g.md#versions-of-this-mac) `j773g` | 16, 24, 32 GB | 120 GB/s | 256, 512 GB, 1, 2 TB | Ethernet 1 Gb or 10 Gb | ✅ [started (kernel `e5ad5200035c`)](Boards/j773g.md#validation) |
| 10 (4P+6E) | 10 | [iMac (24-inch, 4x USB-C, M4, 2024)](Boards/j624.md#versions-of-this-mac) `j624` | 16, 24, 32 GB | 120 GB/s | 256, 512 GB, 1, 2 TB | nano-texture glass | ⬜ no start recorded |

### M4 Pro

T6040 · 3 nm, second generation · G16S GPU · 1 video encode and 1 ProRes engine · [more](Chips.md#m4-pro)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 12 (8P+4E) | 16 | [MacBook Pro (14-inch, M4 Pro)](Boards/j614s.md#versions-of-this-mac) `j614s` | 24, 48 GB | 273 GB/s | 512 GB, 1, 2, 4 TB | nano-texture glass | ✅ [started (outside tester, kernel `84734bd09c79`)](evidence/j614s) |
| 12 (8P+4E) | 16 | [Mac mini (M4 Pro, 2024)](Boards/j773s.md#versions-of-this-mac) `j773s` | 24, 48, 64 GB | 273 GB/s | 512 GB, 1, 2, 4, 8 TB | Ethernet 1 Gb or 10 Gb | ✅ [started (outside tester, kernel `940c982ce629`)](https://github.com/aurora-silicon/linux/issues/1479) |
| 14 (10P+4E) | 20 | [MacBook Pro (16-inch, M4 Pro)](Boards/j616s.md#versions-of-this-mac) `j616s` | 24, 48 GB | 273 GB/s | 512 GB, 1, 2, 4 TB | nano-texture glass | ✅ [started (kernel `ec75a78e4884`)](Boards/j616s.md#validation) |
| 14 (10P+4E) | 20 | [MacBook Pro (14-inch, M4 Pro)](Boards/j614s.md#versions-of-this-mac) `j614s` | 24, 48 GB | 273 GB/s | 512 GB, 1, 2, 4 TB | nano-texture glass | ✅ [started (outside tester, kernel `1ce5def3908e`)](evidence/j614s/20261225-power-gpu-stub.md) |
| 14 (10P+4E) | 20 | [Mac mini (M4 Pro, 2024)](Boards/j773s.md#versions-of-this-mac) `j773s` | 24, 48, 64 GB | 273 GB/s | 512 GB, 1, 2, 4, 8 TB | Ethernet 1 Gb or 10 Gb | ✅ [started (outside tester)](https://github.com/aurora-silicon/aura/pull/795) |

### M4 Max

T6041 · 3 nm, second generation · G16C GPU · 2 video encode and 2 ProRes engines · [more](Chips.md#m4-max)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 14 (10P+4E) | 32 | [MacBook Pro (14-inch, M4 Max, 2024)](Boards/j614c.md#versions-of-this-mac) `j614c` | 36 GB | 410 GB/s | 1, 2, 4, 8 TB | nano-texture glass | ⬜ no start recorded |
| 14 (10P+4E) | 32 | [MacBook Pro (16-inch, M4 Max)](Boards/j616c.md#versions-of-this-mac) `j616c` | 36 GB | 410 GB/s | 1, 2, 4, 8 TB | nano-texture glass | ✅ [started (outside tester, kernel `ccdbe862f560`)](evidence/j616c/20261210-j616c-next3-validation.log) |
| 14 (10P+4E) | 32 | [Mac Studio (M4 Max, 2025)](Boards/j575c.md#versions-of-this-mac) `j575c` | 36 GB | 410 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |
| 16 (12P+4E) | 40 | [MacBook Pro (14-inch, M4 Max, 2024)](Boards/j614c.md#versions-of-this-mac) `j614c` | 48, 64, 128 GB | 546 GB/s | 1, 2, 4, 8 TB | nano-texture glass | ✅ [started (outside tester, kernel `acc5677327eb`)](evidence/j614c/20261215-board-rows.md) |
| 16 (12P+4E) | 40 | [MacBook Pro (16-inch, M4 Max)](Boards/j616c.md#versions-of-this-mac) `j616c` | 48, 64, 128 GB | 546 GB/s | 1, 2, 4, 8 TB | nano-texture glass | ✅ [started (outside tester)](evidence/j616c/20261207-linux-4918-gpu-sleep.md) |
| 16 (12P+4E) | 40 | [Mac Studio (M4 Max, 2025)](Boards/j575c.md#versions-of-this-mac) `j575c` | 48, 64, 128 GB | 546 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |

## M5

### M5

T8142 · 3 nm, third generation · G17G GPU · 1 video encode and 1 ProRes engine · [more](Chips.md#m5)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 10 (4 super + 6 efficiency) | 8 | [MacBook Air (13-inch, M5, 2026)](Boards/j813.md#versions-of-this-mac) `j813` | 16, 24, 32 GB | 153 GB/s | 512 GB, 1, 2, 4 TB |  | ✅ [started (outside tester, kernel `9017509234a5`)](evidence/j813/20261216-rtb1-90175092-suite.log) |
| 10 (4 super + 6 efficiency) | 10 | [MacBook Air (13-inch, M5, 2026)](Boards/j813.md#versions-of-this-mac) `j813` | 16, 24, 32 GB | 153 GB/s | 512 GB, 1, 2, 4 TB |  | ✅ [started (outside tester, kernel `ea9febb17d1c`)](evidence/j813/20261225-ea9febb1-validation-sweep.md) |
| 10 (4 super + 6 efficiency) | 10 | [MacBook Air (15-inch, M5)](Boards/j815.md#versions-of-this-mac) `j815` | 16, 24, 32 GB | 153 GB/s | 512 GB, 1, 2, 4 TB |  | ✅ [started (kernel `2da6454c36e9`)](Boards/j815.md#validation) |
| 10 (4 super + 6 efficiency) | 10 | [MacBook Pro (14-inch, M5, 2025)](Boards/j704.md#versions-of-this-mac) `j704` | 16, 24, 32 GB | 153 GB/s | 512 GB, 1, 2, 4 TB | nano-texture glass | ✅ [started (kernel `1675a62307d2`)](Boards/j704.md#validation) |

### M5 Pro

T6050 · 3 nm, third generation · G17S GPU · 1 video encode and 1 ProRes engine · [more](Chips.md#m5-pro)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 15 (5 super + 10 performance) | 16 | [MacBook Pro (14-inch PROLED XDR, M5 Pro, 2026)](Boards/k114s.md#versions-of-this-mac) `k114s` | 24, 48 GB | 307 GB/s | 1, 2, 4 TB | nano-texture glass | ✅ [started (outside tester, kernel `a98b1c0a849e`)](https://github.com/aurora-silicon/linux/pull/6848) |
| 15 (5 super + 10 performance) | 16 | [MacBook Pro (14-inch, M5 Pro, 2026)](Boards/j714s.md#versions-of-this-mac) `j714s` | 24, 48 GB | 307 GB/s | 1, 2, 4 TB | nano-texture glass | ⚠️ [ran, start only partly shown (outside tester)](https://github.com/aurora-silicon/linux/pull/6848) |
| 15 (5 super + 10 performance) | 16 | [Mac mini (M5 Pro, 2026)](Boards/j873s.md#versions-of-this-mac) `j873s` | 24, 48, 64 GB | 307 GB/s | 512 GB, 1, 2, 4, 8 TB | Ethernet 2.5 Gb or 10 Gb | ⬜ no start recorded |
| 18 (6 super + 12 performance) | 20 | [MacBook Pro (14-inch PROLED XDR, M5 Pro, 2026)](Boards/k114s.md#versions-of-this-mac) `k114s` | 24, 48, 64 GB | 307 GB/s | 1, 2, 4 TB | nano-texture glass | ✅ [started (ours, kernel `dae46dda`)](evidence/k114s/20261223-linux-7.4-aurora6-aurora9.md) |
| 18 (6 super + 12 performance) | 20 | [MacBook Pro (14-inch, M5 Pro, 2026)](Boards/j714s.md#versions-of-this-mac) `j714s` | 24, 48, 64 GB | 307 GB/s | 1, 2, 4 TB | nano-texture glass | ✅ [started (team, kernel `9017509234a5`)](evidence/j714s/rtb1-90175092.txt) |
| 18 (6 super + 12 performance) | 20 | [MacBook Pro (16-inch, M5 Pro, 2026)](Boards/j716s.md#versions-of-this-mac) `j716s` | 24, 48, 64 GB | 307 GB/s | 1, 2, 4 TB | nano-texture glass | ✅ [started (outside tester, kernel `de3d42b76e4f`)](evidence/j716s/20261229-nixos-aurora-m5pro.md) |
| 18 (6 super + 12 performance) | 20 | [Mac mini (M5 Pro, 2026)](Boards/j873s.md#versions-of-this-mac) `j873s` | 24, 48, 64 GB | 307 GB/s | 512 GB, 1, 2, 4, 8 TB | Ethernet 2.5 Gb or 10 Gb | ✅ [started (outside tester, kernel `31bdeb4573cd`)](evidence/j873s/20261227-j873s-validation.md) |
| 18 (6 super + 12 performance) | 20 | [MacBook Pro (16-inch PROLED XDR, M5 Pro, 2026)](Boards/k116s.md#versions-of-this-mac) `k116s` | 24, 48, 64 GB | 307 GB/s | 1, 2, 4 TB | nano-texture glass | ✅ [started (kernel `ec75a78e4884`)](Boards/k116s.md#validation) |

### M5 Max

T6050 · 3 nm, third generation · G17C GPU · 2 video encode and 2 ProRes engines · [more](Chips.md#m5-max)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 18 (6 super + 12 performance) | 32 | [MacBook Pro (14-inch, M5 Max, 2026)](Boards/j714c.md#versions-of-this-mac) `j714c` | 36 GB | 460 GB/s | 2, 4, 8 TB | nano-texture glass | ✅ [started (outside tester, kernel `1ce5def3908e`)](evidence/j714c/20261226-arch-100.md) |
| 18 (6 super + 12 performance) | 32 | [MacBook Pro (16-inch, M5 Max, 2026)](Boards/j716c.md#versions-of-this-mac) `j716c` | 36 GB | 460 GB/s | 2, 4, 8 TB | nano-texture glass | ⬜ no start recorded |
| 18 (6 super + 12 performance) | 32 | [Mac Studio (M5 Max, 2026)](Boards/j775c.md#versions-of-this-mac) `j775c` | 36 GB | 460 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ❔ the model has started, this version wasn't recorded |
| 18 (6 super + 12 performance) | 32 | [MacBook Pro (14-inch PROLED XDR, M5 Max, 2026)](Boards/k114c.md#versions-of-this-mac) `k114c` | 36 GB | 460 GB/s | 2, 4, 8, 16 TB | nano-texture glass | ❔ the model has started, this version wasn't recorded |
| 18 (6 super + 12 performance) | 32 | [MacBook Pro (16-inch PROLED XDR, M5 Max, 2026)](Boards/k116c.md#versions-of-this-mac) `k116c` | 36 GB | 460 GB/s | 2, 4, 8, 16 TB | nano-texture glass | ❔ the model has started, this version wasn't recorded |
| 18 (6 super + 12 performance) | 40 | [MacBook Pro (14-inch, M5 Max, 2026)](Boards/j714c.md#versions-of-this-mac) `j714c` | 48, 64, 128 GB | 614 GB/s | 2, 4, 8 TB | nano-texture glass | ✅ [started (outside tester, kernel `ecd83d78d58a`)](evidence/j714c/20261225-fedora45-94.md) |
| 18 (6 super + 12 performance) | 40 | [MacBook Pro (16-inch, M5 Max, 2026)](Boards/j716c.md#versions-of-this-mac) `j716c` | 48, 64, 128 GB | 614 GB/s | 2, 4, 8 TB | nano-texture glass | ⚠️ [ran, start only partly shown (outside tester)](https://github.com/aurora-silicon/linux/pull/5126) |
| 18 (6 super + 12 performance) | 40 | [Mac Studio (M5 Max, 2026)](Boards/j775c.md#versions-of-this-mac) `j775c` | 48, 64, 128 GB | 614 GB/s | 512 GB, 1, 2, 4, 8 TB |  | ✅ [started (outside tester)](https://github.com/aurora-silicon/mesa/pull/1279) |
| 18 (6 super + 12 performance) | 40 | [MacBook Pro (14-inch PROLED XDR, M5 Max, 2026)](Boards/k114c.md#versions-of-this-mac) `k114c` | 48, 64, 128 GB | 614 GB/s | 2, 4, 8, 16 TB | nano-texture glass | ❔ the model has started, this version wasn't recorded |
| 18 (6 super + 12 performance) | 40 | [MacBook Pro (16-inch PROLED XDR, M5 Max, 2026)](Boards/k116c.md#versions-of-this-mac) `k116c` | 48, 64, 128 GB | 614 GB/s | 2, 4, 8, 16 TB | nano-texture glass | ❔ the model has started, this version wasn't recorded |

### M5 Ultra

T6050 · 3 nm, third generation · G17D GPU · 2 dies · 4 video encode and 4 ProRes engines · [more](Chips.md#m5-ultra)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 30 (10 super + 20 performance) | 64 | [Mac Studio (M5 Ultra, 2026)](Boards/j775d.md#versions-of-this-mac) `j775d` | 96, 256 GB | 1200 GB/s | 1, 2, 4, 8, 16 TB |  | ⚠️ [ran, start only partly shown (outside tester, kernel `bcbb6346cc04`)](evidence/j775d/20261206-checks.log) |
| 36 (12 super + 24 performance) | 80 | [Mac Studio (M5 Ultra, 2026)](Boards/j775d.md#versions-of-this-mac) `j775d` | 96, 256, 512 GB | 1200 GB/s | 1, 2, 4, 8, 16 TB |  | ⚠️ [ran, start only partly shown (outside tester)](https://github.com/aurora-silicon/linux/pull/4952) |

## M6

### M6

T8152 · 2 nm · G18G GPU · 1 video encode and 1 ProRes engine · [more](Chips.md#m6)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 10 (2 super + 3 performance + 5 efficiency) | 10 | [iMac (24-inch, M6)](Boards/j833ct.md#versions-of-this-mac) `j833ct`, 2 USB-C ports | 16, 24 GB | 153 or 170 GB/s | 256, 512 GB, 1 TB | Ethernet none or 2.5 Gb | ⬜ no start recorded |
| 12 (2 super + 4 performance + 6 efficiency) | 12 | [MacBook Pro (14-inch, M6)](Boards/j804.md#versions-of-this-mac) `j804` | 16, 24, 32 GB | 153 or 170 GB/s | 1, 2, 4 TB | nano-texture glass | ✅ [started (kernel `1ce5def3908e`)](Boards/j804.md#validation) |
| 12 (2 super + 4 performance + 6 efficiency) | 12 | [Mac mini (M6)](Boards/j873g.md#versions-of-this-mac) `j873g` | 16, 24, 32 GB | 153 or 170 GB/s | 256, 512 GB, 1, 2 TB | Ethernet 2.5 Gb or 10 Gb | ✅ [started (kernel `63108936100b`)](Boards/j873g.md#validation) |
| 12 (2 super + 4 performance + 6 efficiency) | 12 | [iMac (24-inch, M6)](Boards/j833ct.md#versions-of-this-mac) `j833ct`, 4 USB-C ports | 16, 24, 32 GB | 153 or 170 GB/s | 256, 512 GB, 1, 2 TB | nano-texture glass | ⬜ no start recorded |

## A18 Pro

### A18 Pro

T8140 · G17P GPU · [more](Chips.md#a18-pro)

| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |
|---|---|---|---|---|---|---|---|
| 6 (2P+4E) | 5 | [MacBook Neo](Boards/j700.md#versions-of-this-mac) `j700`, without Touch ID reader | 8 GB | 60 GB/s | 256 GB |  | ✅ [started (team, kernel `c0afbd055f33`)](https://github.com/aurora-silicon/aura/pull/983#issuecomment-7895574338) |
| 6 (2P+4E) | 5 | [MacBook Neo](Boards/j700.md#versions-of-this-mac) `j700`, with Touch ID reader | 8 GB | 60 GB/s | 512 GB |  | ✅ [started (ours, kernel `b06c27f1b913`)](evidence/j700/20261218-b1-sweep-b06c27f1.md) |

## No start recorded

Chip variants that nobody has recorded a start of, in any Mac:

- **M1 Pro, 10 CPU / 14 GPU cores:** [MacBook Pro (14-inch, M1 Pro, 2021)](Boards/j314s.md)
- **M1 Ultra, 20 CPU / 48 GPU cores:** [Mac Studio (M1 Ultra, 2022)](Boards/j375d.md)
- **M1 Ultra, 20 CPU / 64 GPU cores:** [Mac Studio (M1 Ultra, 2022)](Boards/j375d.md)
- **M3 Ultra, 28 CPU / 60 GPU cores:** [Mac Studio (M3 Ultra, 2025)](Boards/j575d.md)
- **M3 Ultra, 32 CPU / 80 GPU cores:** [Mac Studio (M3 Ultra, 2025)](Boards/j575d.md)
- **M4, 8 CPU / 8 GPU cores:** [iMac (24-inch, 2x USB-C, M4, 2024)](Boards/j623.md)
- **M6, 10 CPU / 10 GPU cores:** [iMac (24-inch, M6)](Boards/j833ct.md)

Models that nobody has recorded a start of:

- [Mac Studio (M1 Ultra, 2022)](Boards/j375d.md) (`j375d`)
- [iMac (24-inch, 4x USB-C, M1, 2021)](Boards/j456.md) (`j456`)
- [iMac (24-inch, 2x USB-C, M1, 2021)](Boards/j457.md) (`j457`)
- [Mac mini (M2 Pro, 2023)](Boards/j474s.md) (`j474s`)
- [Mac Pro (M2 Ultra, 2023)](Boards/j180d.md) (`j180d`)
- [iMac (24-inch, 2x USB-C, M3, 2023)](Boards/j433.md) (`j433`)
- [iMac (24-inch, 4x USB-C, M3, 2023)](Boards/j434.md) (`j434`)
- [Mac Studio (M3 Ultra, 2025)](Boards/j575d.md) (`j575d`)
- [iMac (24-inch, 2x USB-C, M4, 2024)](Boards/j623.md) (`j623`)
- [iMac (24-inch, 4x USB-C, M4, 2024)](Boards/j624.md) (`j624`)
- [iMac (24-inch, M6)](Boards/j833ct.md) (`j833ct`)

## NVRAM chips

The small flash chip that holds the NVRAM, and with it the choice of the default system. Apple uses several makers, also within one model, and its firmware never names the maker.

| Chip | Id | Size | Driver | Seen in |
|---|---|---|---|---|
| Winbond W25Q16 family | ef6515 | 2 MB | read and write | [`j700`](Boards/j700.md#parts) |
| GigaDevice GD25UF16E | c88315 | 2 MB | read and write | [`j700`](Boards/j700.md#parts) |
| Winbond W25Q64 family | ef6517 | 8 MB | read and write | [`j615`](Boards/j615.md#parts), [`j614s`](Boards/j614s.md#parts), [`j813`](Boards/j813.md#parts), [`j714s`](Boards/j714s.md#parts), [`j716s`](Boards/j716s.md#parts) |
| GigaDevice GD25UF64E | c88317 | 8 MB | read and write | [`j713`](Boards/j713.md#parts), [`j773g`](Boards/j773g.md#parts), [`j614s`](Boards/j614s.md#parts), [`k114s`](Boards/k114s.md#parts), [`j873s`](Boards/j873s.md#parts), [`j775d`](Boards/j775d.md#parts) |
| Macronix 8 MB flash, type name not known | c22b27 | 8 MB | read and write | [`j473`](Boards/j473.md#parts), [`j616s`](Boards/j616s.md#parts) |
| Macronix SPI NOR flash (SFDP rev 1.6, 1-byte manufacturer id only) | c2 | 8 MB | read and write | [`j415`](Boards/j415.md#parts), [`j414s`](Boards/j414s.md#parts) |
| Winbond W25Q80 family | ef6514 | 1 MB | read and write | [`j873g`](Boards/j873g.md#parts) |
| Winbond W25Q64DW | ef6017 | 8 MB | read and write | [`j316s`](Boards/j316s.md#parts) |
| Macronix MX25U6435F | c22537 | 8 MB | read and write | [`j313`](Boards/j313.md#parts) |
| Macronix MX25S6473F | not read | 8 MB | not checked | [`j413`](Boards/j413.md#parts) (teardown), [`j773g`](Boards/j773g.md#parts) (teardown) |
| GigaDevice (likely) type not readable | not read | not known | not checked | [`j700`](Boards/j700.md#parts) (teardown) |
| Macronix MX25U6472F, 8 MB | not read | 8 MB | not checked | [`j314s`](Boards/j314s.md#parts) (teardown), [`j456`](Boards/j456.md#parts) (teardown) |
| Winbond W25Q64JW, 8 MB | not read | 8 MB | yes | [`j313`](Boards/j313.md#parts) (teardown), [`j293`](Boards/j293.md#parts) (teardown) |

## Where sources disagree

- **Model identifier of the M6 iMac.** We use: Mac18,2. No owner has reported yet what the Mac itself says.
  - [Apple support page](https://support.apple.com/en-us/108054): Mac18,3 (two ports) and Mac18,4 (four ports)
  - [Apple's firmware](https://github.com/aurora-silicon/adt-collection/blob/main/extracted/27.2/t8152-j833ct.txt): Mac18,2, board J833ct, for both
- **SoC number of the M5 Max and M5 Ultra.** We use: T6050. The number alone can't tell the three chips apart; the board can.
  - [Wikipedia](https://en.wikipedia.org/wiki/Apple_silicon): T6051 (Max) and T6052 (Ultra)
  - [AppleDB, and Apple's firmware](https://api.appledb.dev/device/main.json): T6050 for Pro, Max and Ultra
- **M3 Ultra with 512 GB.** We use: Sold, then withdrawn. Macs with 512 GB exist.
  - [Apple page, archived in April 2025](https://web.archive.org/web/20250420125433/https://support.apple.com/en-us/122211): 256 GB, or 512 GB with 32 CPU and 80 GPU cores
  - [Apple page today](https://support.apple.com/en-us/122211): 96 or 256 GB
- **Name of the fast cores in the base M5.** We use: Super. They are the same cores under a new name.
  - [Apple page, archived in November 2025](https://web.archive.org/web/20251125164637/https://support.apple.com/en-us/125405): 4 performance and 6 efficiency cores
  - [Apple page today](https://support.apple.com/en-us/125405): 4 super and 6 efficiency cores
- **Memory bandwidth of the M1.** We use: 68.25 GB/s, from a single source.
  - [Wikipedia](https://en.wikipedia.org/wiki/Apple_silicon): 68.25 GB/s
  - [Apple](https://www.apple.com/newsroom/2026/08/apple-introduces-m6-and-m5-ultra-for-a-big-leap-in-performance-and-ai-compute/): no number on the M1 pages; the M6 announcement calls 170 GB/s 2.5 times the M1, which fits
- **Board ids of the M4 Pro and M4 Max MacBook Pros.** We use: The restore image.
  - [AppleDB](https://api.appledb.dev/device/main.json): 14-inch 0x06, 16-inch 0x04
  - [Apple's restore image](https://updates.cdn-apple.com/2024FallFCS/fullrestores/072-12302/3786987A-AD94-4BFB-81B8-56D3841CA81B/UniversalMac_15.1_24B2083_Restore.ipsw): 14-inch 0x04, 16-inch 0x06
- **Ethernet chip of the newer desktops.** We use: What the Mac or a teardown shows. The kernel has drivers for all of them.
  - [Apple's firmware](https://github.com/aurora-silicon/adt-collection): aqc107 for all of them
  - [ChargerLAB, M6 Mac mini](https://www.chargerlab.com/teardown-of-the-apple-mac-mini-m6-a3534): Realtek RTL8125CPA
  - [ChargerLAB, M5 Max Mac Studio](https://www.chargerlab.com/teardown-of-the-apple-mac-studio-m5-max-a3545/): Realtek RTL8127APA
  - [iFixit, M4 Mac mini with 1 Gb](https://www.ifixit.com/Teardown/Mac+Mini+(2024)+Chip+ID/178986): Broadcom BCM57762
- **USB-C controller of the M4 Mac mini.** We use: Both. Either there are two versions or one marking was misread; the driver treats them alike.
  - [iFixit](https://www.ifixit.com/Teardown/Mac+Mini+(2024)+Chip+ID/178986): SN26A23
  - [ChargerLAB](https://www.chargerlab.com/teardown-of-apple-m4-mac-mini-a3238): SN26A43
- **Camera of the 13-inch M3 MacBook Air.** We use: IMX558, the id the camera itself reports.
  - [a J613 owner's log](https://github.com/aurora-silicon/linux/issues/4021): IMX558
  - [TechInsights](https://www.techinsights.com/blog/apple-macbook-air-a3113-teardown): IMX132

Sources and licenses: [ledger/SOURCES.md](ledger/SOURCES.md).
