# MacBook Pro 14" M5 Pro OLED (`k114s`): hardware video encode (`video-enc`) non-mod-16 verification, 25 Dec 2026

Installed Ubuntu 26.04.1 LTS on saved kernel `7.3.0-10-aurora` (Stage 2 `1.0.0b23.2`, U-Boot `ge42101402032`, stub `27.2`) with `gstreamer1.0-plugins-good 1.28.2-2ubuntu0.7+aurora1` (carrying the `ubuntu-aurora#75` non-mod-16 stride fix).

Encoded 30 frames each at both `640x360` (non-mod-16 height, previously segfaulting on Ubuntu) and `640x480` using `v4l2h264enc` and `v4l2h265enc`, then verified every bitstream with `ffprobe -count_frames` and `ffmpeg -v error -i <file> -f null -`:

| Stream | Bytes | `ffprobe` (`codec,w,h,frames`) | `ffmpeg` decode |
| --- | ---: | --- | --- |
| `640x360` H.264 (`v4l2h264enc`) | 430,083 | `h264,640,360,30` | PASS (rc=0) |
| `640x360` HEVC (`v4l2h265enc`) | 434,620 | `hevc,640,360,30` | PASS (rc=0) |
| `640x480` H.264 (`v4l2h264enc`) | 468,277 | `h264,640,480,30` | PASS (rc=0) |
| `640x480` HEVC (`v4l2h265enc`) | 479,755 | `hevc,640,480,30` | PASS (rc=0) |

Closes the `ubuntu-aurora#75` partial blocker on `k114s` `video-enc`.
