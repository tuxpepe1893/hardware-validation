# K116s: video encoder with MCTF, 4K and Main10

29 December 2026, MacBook Pro 16-inch M5 Pro (`Mac17,12`), Arch Linux ARM Minimal with Hyprland.

- Kernel `7.4.0-aurora27` (`ec75a78e4884`), Stage 2 `1.0.0b23.2-2-gf9939cd4`, OS firmware 27.2, encoder firmware build 26B8125
- ffmpeg 9.1 with `h264_vaapi` and `hevc_vaapi`, as a normal user. Synthetic video only; other tests were running at the same time

## MCTF pre-filter

Driven through its own V4L2 node (1920x1080 only) with the kernel's `mctf-stream.py` and an added strength option. 90 frames of `testsrc2` with noise (`all_seed=1234:alls=24:allf=t`), compared with the clean clip:

| Strength | PSNR-Y | SSIM-Y |
|---|---|---|
| no filter | 25.61 dB | 0.289 |
| 0 | 25.61 dB | 0.289, bit-identical to the input |
| 16 (default) | 29.95 dB | 0.545, a second run is byte-identical |
| 24 | 30.83 dB | 0.615 |

90 of 90 frames each, about 8 ms per frame. Levels 25, 28 and 31 are accepted but filter almost nothing.

Encoding the same clip without and with the filter (strength 16), compared with the clean clip:

| Mode | Without | With |
|---|---|---|
| H.264 QP 28 | 54.6 MB, 27.49 dB | 27.1 MB, 33.12 dB |
| HEVC QP 28 | 57.8 MB, 27.09 dB | 20.2 MB, 33.61 dB |
| H.264 VBR 8 Mbit/s | 3.34 MB, 33.91 dB | 3.20 MB, 35.82 dB |
| HEVC VBR 8 Mbit/s | 3.24 MB, 36.64 dB | 3.14 MB, 37.15 dB |

## 4K and 10-bit

60 of 60 frames decoded each time, without decoder messages:

- 3840x2160 H.264: 51.92 dB at QP 22, 46.86 dB at 40 Mbit/s VBR
- 3840x2160 HEVC: 51.64 dB at QP 22, 48.95 dB at 40 Mbit/s VBR
- 1920x1080 HEVC Main10: 57.4 to 57.8 dB on `testsrc2`, 67.2 to 67.4 dB on a slow gradient. The same sources rounded to 8 bits reach 54.8 and 59.5 dB, so 10-bit data gets through

## Problem: H.264 constant quality on noisy video

Some H.264 keyframes have no SPS and PPS when encoding noisy video in constant-quality mode. In their place is 72 or 496 bytes of other data. Playing from the start works, but starting at such a keyframe does not.

```sh
ffmpeg -vaapi_device /dev/dri/renderD128 -f lavfi -i testsrc2=s=1920x1080:r=30:d=3 \
  -vf "format=yuv420p,noise=all_seed=1234:alls=24:allf=t,format=nv12,hwupload" \
  -c:v h264_vaapi -g 30 -bf 0 -rc_mode CQP -qp 28 out.h264
```

- Two runs give identical files, and the decoder reports bad parameter sets.
- Decoding from the start gives 90 of 90 frames. From the second keyframe it gives 0 of 60, and from the third 0 of 30.
- Direct V4L2 without VAAPI does the same: 4 of 90 buffers are affected, and 2 of 3 keyframes have no SPS.
- Not seen with H.264 VBR at 8, 20 and 50 Mbit/s, H.264 constant quality on clean video, or HEVC in the modes tried.

Likely cause: `ave_find_params()` in `ave-sess.c` takes the first `00 00 01` followed by an SPS type byte in the firmware's metadata, and a table of counters there can look the same. In all four affected buffers the bytes after `00 00 01` start like this:

```text
07 00 00 75 08 00 00 90 09 00 00 5e 0a 00 00 35 09 00 00
```

Read as 32-bit numbers from the `01` on, that is 0x701, 0x875, 0x990, 0xa5e and 0x935 (one buffer has other values of the same size). The real SPS in the first keyframe starts with `27 64 00 28`. The driver itself was not traced.

Once, a constant-quality encode of noisier video ended with an I/O error while two other encodes were running. It worked when run alone and was not investigated.
