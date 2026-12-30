# K116s: Neural Engine, ray tracing, storage and power modes

- Mac: MacBook Pro 16-inch M5 Pro (OLED), `Mac17,12`, board `k116s`
- Date: 2026-12-29
- Install: Aurora Installer 0.2.0 Beta 4.1, Arch Linux ARM, Minimal, with Hyprland 0.57.2 added
- Kernel: `7.4.0-aurora27` (`ec75a78e4884`), default command line
- Aura: Stage 2 `1.0.0b23.2-2-gf9939cd4`
- OS firmware: 27.2
- On battery, about 72%. Continues [20261229-arch-minimal.md](20261229-arch-minimal.md).

## Neural Engine

`aurora-camera-denoise-bench` 0.1.0-18 with its `ane` backend (`h17-960x540` program), 120 synthetic 1920x1080 NV12 frames with added noise:

- The driver's own counter went from 0 to 120 jobs, 337 ms busy. `wedged` stayed 0.
- 4.33 ms per frame (median), 4.92 ms at most.
- PSNR against the clean source: 25.6 dB before, 28.7 dB after. The CPU backend, a different filter, reaches 33.4 dB.
- Three runs gave the same MD5.
- Afterwards the kernel log shows the engine stopped, powered down and parked, without errors.
- Not tested: other models, a comparison with a reference result for the same model, and use after sleep.

## Ray tracing, mesh shaders and cooperative matrix

A small Vulkan program written for this test, on "Apple M5 Pro (G17S B1)", Vulkan 1.4.370, Mesa 27.0.0-devel (`6e98bc6c87`). Every result was compared with values worked out on the CPU.

| Test | Result |
|---|---|
| `VK_KHR_ray_query`: 65536 rays at two overlapping instances of a triangle; distance, barycentrics and instance checked | 0 wrong, 204 rays exactly on an edge skipped |
| `VK_EXT_mesh_shader`: 64 mesh workgroups, 128 triangles, 256x256 picture read back | 0 of 65536 pixels wrong |
| `VK_KHR_cooperative_matrix`: 29 configurations offered; float16 8x8x8 multiply-add | 0 of 64 values wrong |

No GPU errors in the kernel log. Not tested: ray tracing pipelines, task shaders, the other matrix types, the Vulkan CTS, and speed. The matrix test shows correct results, not that the per-core accelerators did the work.

## Internal storage

A 16 GiB file of random data, 4 MiB direct I/O, 8 threads, three rounds, on btrfs with compression and checksums off for that file:

| Round | Write, with fsync | Read, compared with what was written |
|---|---|---|
| 1 | 11.24 GB/s | 12.95 GB/s |
| 2 | 11.06 GB/s | 13.35 GB/s |
| 3 | 11.21 GB/s | 14.01 GB/s |

- All data matched. The drive's own counters show 51 GB written and 51 GB read, so nothing came from memory.
- The drive read 45.9 C afterwards.
- Not tested: small random I/O, TRIM, and flush across sleep.

## Power modes

`openssl speed` with AES-256-GCM on 6 threads for 8 seconds, two rounds per mode, on battery. Power is the mean "Total System Power".

| Mode | Speed | Power |
|---|---|---|
| power-saver | 29.8 and 31.4 GB/s | 18.6 and 21.7 W |
| balanced | 50.2 and 50.3 GB/s | 44.0 and 38.0 W |
| performance | 50.3 and 50.3 GB/s | 44.8 and 41.2 W |

Power saver clearly lowers speed and power. Performance and balanced made no measurable difference with this load. On the charger, and with other loads: not tested.

## Seen, not a full test

- NFC: `apple-stockholm 3-09: NCI 1.0 controller, manufacturer 0x04, firmware 45010160, 0 RF interfaces; parked off`. No tag was read.
- SME: `AT_HWCAP2` has no SME bit and `prctl(PR_SME_GET_VL)` returns `EINVAL`, so programs cannot use it on the default command line ([linux#6008](https://github.com/aurora-silicon/linux/pull/6008)). Not tried switched on.
- HDR: the kernel does not offer it on the built-in display: `HDR on the built-in panel isn't offered: not checked on this Mac and firmware yet`.
