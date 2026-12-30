# K116s: raw microphones with the lid closed, storage across sleep, and TRIM

29 December 2026, MacBook Pro 16-inch M5 Pro (`Mac17,12`), Arch Linux ARM Minimal with Hyprland 0.57.2, on battery.

- Kernel `7.4.0-aurora27` (`ec75a78e4884`), Stage 2 `1.0.0b23.2-2-gf9939cd4`, OS firmware 27.2

One lid close: 14 seconds with sleep held off for the microphones, then deep sleep until the lid was opened.

## Raw microphones

All three channels of the raw array (`sgv2.mic.raw.k116`), four levels a second. No sound was saved.

| | `Internal Mic Jack` | Blocks | Level of the three microphones |
|---|---|---|---|
| Lid open | on | 86 | -88.5 to -77.3 dBFS |
| Closed, the stream that was already running | off | 34 | every sample exactly zero |
| Closed, a new stream | off | 31 | every sample exactly zero |
| Open again, after sleep | on | 15 | -87.4 to -80.3 dBFS |

The raw stream keeps running while the lid is closed, but carries only zeros. The processed microphone [ends its stream instead](20261229-aurora27-lid-touchid.md).

## Storage across deep sleep

- 2 GB of random data in two files, written and flushed (`fsync`) right before the sleep, next to 4 GB written a few minutes earlier
- About 55 seconds asleep (`PM: suspend entry (deep)` to `suspend exit`), woken by opening the lid, no suspend failures
- After waking, all six files were read directly from the drive (`O_DIRECT`): the same SHA-256 for each
- No NVMe or Btrfs errors in the kernel log

## TRIM

Btrfs with `discard=async`. 4 GB of files were deleted right next to the 4 GB that stayed:

- The drive got 82 discard requests, 4.56 GB in total, all accepted. Btrfs still had 37 MB waiting out of 4.58 GB.
- Btrfs sent nearly all of them more than two minutes after the files were deleted, which is how `discard=async` works.
- The four files that stayed read back with the same SHA-256 afterwards.
