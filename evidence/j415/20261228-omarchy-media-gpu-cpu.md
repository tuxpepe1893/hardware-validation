# J415 GPU, media engines, CPU topology, cpuidle, and AES crypto on Omarchy (Arch Linux ARM), 2026-12-28

MacBook Air 15" M2 (`j415`, 8-core CPU / 10-core GPU, T8112). Sanitized: usernames,
hostnames, serial numbers, and local paths are omitted.

## Identity

| Item | Value |
| --- | --- |
| System | Arch Linux ARM with Omarchy (`omarchy-dev 4.6.0.r9882.gcf2b4d8-1`, `omarchy-mac 0.2.14-6`) |
| Kernel | `linux-aurora 7.3.0.aurora22-1` (`7.3.0-22-1-ARCH`), pinned to `06e433eff82483c8dfcc2b41e2780637d8b3050c` |
| Aura | stage 1 `v1.6.1-dirty`, stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`), U-Boot `2026.07-g84382f65f672-dirty` |
| Firmware | OS FW `13.5`, system FW `27.3 beta`, iBoot1 `mBoot-20457.60.65.0.1`, iBoot2 `iBoot-8422.141.2` |
| Graphics / media | `mesa-aurora 1:27.0.0_devel.20261220.243657.d3ab9bb2a08-3`, `avd-fw 0.2.aurora4-1`, `libva-v4l2_request-avd 1.3.r11.r169.gc653eaa-2`, `ffmpeg 2:9.1-4` |

## GPU (`gpu`)

Verified in three consecutive runs in [Discussion #105](https://github.com/aurora-silicon/linux/discussions/105#discussioncomment-20824132):
OpenGL ES 3.2 (`Apple M2 (G14G B0)`) and Borealis Vulkan 1.4.370 both pass headless
rendering and compute checks without GPU faults or hangs.

## Video decode (`video`)

Verified in three consecutive runs in [Discussion #105](https://github.com/aurora-silicon/linux/discussions/105#discussioncomment-20823216)
and [Discussion #105 (media silicon)](https://github.com/aurora-silicon/linux/discussions/105#discussioncomment-20851091):
Apple Video Decoder (`apple-avd`) decoded 1280x720 H.264, HEVC, and VP9 (90/90 frames
each) plus 4K H.264 with NV12 frame checksums and timestamps matching software decode.

## Video encode (`video-enc`)

Verified in three consecutive runs in [Discussion #105](https://github.com/aurora-silicon/linux/discussions/105#discussioncomment-20851091):
`apple-ave` hardware-encoded H.264 (`41.28 dB` PSNR) and 8-bit HEVC (`40.95 dB` PSNR).
10-bit `V4L2_PIX_FMT_P010` HEVC Main 10 encode was also verified directly via V4L2
(`53.31 dB` PSNR) and via FFmpeg (`51.80 dB` 720p, `52.26 dB` 1080p, `863` unique 10-bit
luma levels on a 1024x128 ramp). MCTF pre-filter was not separately exercised.

## Hardware JPEG (`jpeg`)

Verified in three consecutive runs in [Discussion #105](https://github.com/aurora-silicon/linux/discussions/105#discussioncomment-20851091):
`apple-jpeg-enc` and `apple-jpeg-dec` hardware encode/decode roundtrip passed at
`40.62 dB` PSNR.

## Hardware ProRes (`prores`)

`apple-prores-encode` verified in three consecutive runs in
[Discussion #105](https://github.com/aurora-silicon/linux/discussions/105#discussioncomment-20851091).
`apple-prores-decode` was also verified via V4L2 M2M (`V4L2_EVENT_SOURCE_CHANGE`
handshake with explicit `plane_fmt[0].sizeimage` >= coded frame size), decoding ProRes
frames back to 16-bit `P216` at `68.99 dB` PSNR (`4,151 FPS`, `0.241 ms/frame`).

## Hardware scaler (`scaler`)

Verified in three consecutive runs in [Discussion #105](https://github.com/aurora-silicon/linux/discussions/105#discussioncomment-20851091):
`apple-scaler` M2M scaled 1280x720 to 640x360 cleanly with zero driver errors.

## CPU identification (`cpu-info`)

`lscpu` and `/sys/devices/system/cpu/cpufreq/policy*/`:

```
CPU(s):               8
On-line CPU(s) list:  0-7
Vendor ID:            Apple
Model name:           Blizzard-M2 (4 cores, policy0: cpus 0-3, 600000..2424000 kHz)
Model name:           Avalanche-M2 (4 cores, policy4: cpus 4-7, 660000..3504000 kHz)
```

## CPU idle states (`cpuidle`)

`/sys/devices/system/cpu/cpu*/cpuidle/state*` after normal desktop uptime:

```
cpu0: WFI=695671(55s) CPU PD=2470199(2149s)
cpu1: WFI=705134(56s) CPU PD=2384626(2156s)
cpu2: WFI=706431(56s) CPU PD=2338492(2187s)
cpu3: WFI=705662(56s) CPU PD=2228932(2202s)
cpu4: WFI=717965(49s) CPU PD=2463803(1922s)
cpu5: WFI=593308(44s) CPU PD=2102531(1983s)
cpu6: WFI=713063(49s) CPU PD=2152737(1989s)
cpu7: WFI=497415(36s) CPU PD=1711297(1927s)
```

All 8 cores enter deep `CPU PD` idle cleanly (>95% deep-idle residency).

## Hardware AES crypto engine (`crypto-aes`)

Platform driver `apple-sio-aes-crypto` is bound; `/proc/crypto` reports all three
`apple_aes` algorithms self-tested and passed:

```
name: ctr(aes)  driver: ctr-aes-apple-sio  module: apple_aes  priority: 150  selftest: passed
name: cbc(aes)  driver: cbc-aes-apple-sio  module: apple_aes  priority: 150  selftest: passed
name: ecb(aes)  driver: ecb-aes-apple-sio  module: apple_aes  priority: 150  selftest: passed
```
