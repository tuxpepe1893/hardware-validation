# Aurora hardware validation board

What works on Apple silicon Macs with [Aurora](https://aurorasilicon.org), with a receipt for every result.

## What works on each chip

Features that work on at least one Mac with that chip. Macs with the same chip share almost all of their hardware support, so this is the best guide to what to expect on yours.

| Chip | Support | Works | Partly | Features |
|---|---|---|---|---|
| [M1](Series/M1.md) | `█████████░` 86% | 60 | 4 | 70 |
| [M2](Series/M2.md) | `█████████░` 86% | 64 | 2 | 74 |
| [M3](Series/M3.md) | `████████░░` 83% | 62 | 5 | 75 |
| [M4](Series/M4.md) | `█████████░` 88% | 68 | 5 | 77 |
| [M5](Series/M5.md) | `█████████░` 93% | 76 | 2 | 82 |
| [M6](Series/M6.md) | `██████░░░░` 62% | 49 | 5 | 79 |
| [A18 Pro](Series/A18-Pro.md) | `████████░░` 82% | 47 | 8 | 57 |

**Is your Mac missing results?** That means nobody has reported on that exact model yet, not that it doesn't work. We only mark what somebody has tested on the real machine. If you have one, [add your results](CONTRIBUTING.md), every report helps.

## Quick links

Series: [M1](Series/M1.md) · [M2](Series/M2.md) · [M3](Series/M3.md) · [M4](Series/M4.md) · [M5](Series/M5.md) · [M6](Series/M6.md) · [A18 Pro](Series/A18-Pro.md) · [DTK](Series/DTK.md)

Platform: [MacBook Air](Platform/MacBook-Air.md) · [MacBook Pro](Platform/MacBook-Pro.md) · [MacBook Neo](Platform/MacBook-Neo.md) · [iMac](Platform/iMac.md) · [Mac mini](Platform/Mac-mini.md) · [Mac Studio](Platform/Mac-Studio.md) · [Mac Pro](Platform/Mac-Pro.md) · [Other](Platform/Other.md)

Hardware: [Chips and variants](Variants.md) (every version of every Mac) · [Chips](Chips.md) · [GPUs](GPUs.md) · [Boards](Boards/README.md) (every Mac: chip, GPU, display, ports, validation)

[All features](Features.md) · [Board standardization Wall of Shame](WALL_OF_SHAME.md) · [How to update](CONTRIBUTING.md)

## Tested on each exact model

This part counts every feature on every single model, including the many we don't own. A low number here mostly means models nobody has reported on yet (⬜).

Target pin (27.2 stable gate — pending kernel pin lock): kernel `TBD` · Aura [`v1.0.0b21.1`](https://github.com/aurora-silicon/aura/releases/tag/v1.0.0b21.1) · firmware `27.2` ([`pin.yml`](pin.yml))

### By chip

| Series | Macs | Progress | On pin | ✅ | ⚠️ | ❌ | ⬜ | ➖ |
|---|---|---|---|---|---|---|---|---|
| [M1](Series/M1.md) | 11 | `███░░░░░░░` 30% | 0/636 | 191 | 30 | 1 | 414 | 6 |
| [M2](Series/M2.md) | 12 | `██░░░░░░░░` 19% | 0/725 | 141 | 12 | 4 | 568 | 1 |
| [M3](Series/M3.md) | 12 | `██░░░░░░░░` 25% | 0/804 | 201 | 57 | 13 | 533 | 0 |
| [M4](Series/M4.md) | 12 | `████░░░░░░` 39% | 0/797 | 310 | 50 | 4 | 433 | 1 |
| [M5](Series/M5.md) | 14 | `████░░░░░░` 40% | 0/1038 | 419 | 64 | 9 | 546 | 1 |
| [M6](Series/M6.md) | 3 | `███░░░░░░░` 34% | 0/201 | 69 | 11 | 9 | 112 | 1 |
| [A18 Pro](Series/A18-Pro.md) | 1 | `████████░░` 82% | 0/57 | 47 | 8 | 0 | 2 | 0 |
| [DTK](Series/DTK.md) | 1 | `░░░░░░░░░░` 0% | 0/0 | 0 | 0 | 0 | 0 | 0 |
| **All** | 66 | `███░░░░░░░` 32% | 0/4258 | 1378 | 232 | 40 | 2608 | 10 |

### By product

| Platform | Macs | Progress | On pin | ✅ | ⚠️ | ❌ | ⬜ | ➖ |
|---|---|---|---|---|---|---|---|---|
| [MacBook Air](Platform/MacBook-Air.md) | 9 | `███████░░░` 65% | 0/579 | 379 | 38 | 4 | 158 | 0 |
| [MacBook Pro](Platform/MacBook-Pro.md) | 32 | `███░░░░░░░` 29% | 0/2323 | 669 | 166 | 32 | 1456 | 5 |
| [MacBook Neo](Platform/MacBook-Neo.md) | 1 | `████████░░` 82% | 0/57 | 47 | 8 | 0 | 2 | 0 |
| [iMac](Platform/iMac.md) | 7 | `░░░░░░░░░░` 0% | 0/406 | 0 | 0 | 0 | 406 | 0 |
| [Mac mini](Platform/Mac-mini.md) | 7 | `██████░░░░` 57% | 0/383 | 218 | 14 | 4 | 147 | 5 |
| [Mac Studio](Platform/Mac-Studio.md) | 8 | `█░░░░░░░░░` 14% | 0/455 | 65 | 6 | 0 | 384 | 0 |
| [Mac Pro](Platform/Mac-Pro.md) | 1 | `░░░░░░░░░░` 0% | 0/55 | 0 | 0 | 0 | 55 | 0 |
| [Other](Platform/Other.md) | 1 | `░░░░░░░░░░` 0% | 0/0 | 0 | 0 | 0 | 0 | 0 |

Progress = working cells / applicable cells. On pin = working cells matching the target kernel + Aura pin in `pin.yml`. ✅ working on target pin · ✅⏳ stale working (older/other kernel or Aura) · ⚠️ partial · ❌ not working (links to its issue) · ⬜ untested · ➖ not applicable (this Mac lacks the hardware). Click a mark for the receipt.

Update with `tools/hv set <board> <feature> <state> --evidence URL` (see [CONTRIBUTING.md](CONTRIBUTING.md)). Every change is a commit, so `git log -p status/<board>.yml` shows the history.
