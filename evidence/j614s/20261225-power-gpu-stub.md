# J614s power profiles, ray query, mesh shaders and 27.2 stub, 2026-12-25

MacBook Pro 14" M4 Pro (`j614s`), the 14-core CPU version, 48 GB. Sanitized: serial numbers, local
paths and network details are left out.

## Identity

| Item | Value |
| --- | --- |
| System | Arch Linux ARM with Omarchy Aurora (`omarchy-aurora 4.6.1-7.219`) |
| Kernel | `linux-aurora 7.3.0.aurora1-100` = linux `1ce5def3908e21552866975449f133e45f7e7183`, built 2026-12-24 |
| Aura | stage 1 `1.0.0b23`, stage 2 `1.0.0b23.2` |
| Mesa | `mesa-aurora 27.0.0-devel` (git-6e98bc6c87), Borealis, Vulkan 1.4.370 |
| GPU | Apple M4 Pro (G16S B1) |
| CPU | 14 cores online: 10 performance (two clusters of 5), 4 efficiency |

The kernel commit is the `_commit` pinned for `pkgrel=100` in
[alarm-aurora](https://github.com/aurora-silicon/alarm-aurora/blob/70498a3386a15dd04747a85aa72237ff85657368/packages/linux-aurora/PKGBUILD).
The version is `m4-pro-14c20g` from the CPU core count. The GPU core count was not read.

## Stub

From `/proc/device-tree/chosen`:

| Property | Value |
| --- | --- |
| `aurora,os-fw-version` | 27.2 |
| `aurora,iboot2-version` | mBoot-20457.41.3 |
| `aurora,system-fw-version` | unknown |
| `aurora,iboot1-version` | mBoot-20457.61.4 |

The stub is on 27.2. The system firmware is newer than 27.2; the open pull request
[adt-collection#20](https://github.com/aurora-silicon/adt-collection/pull/20) maps
mBoot-20457.61.4 to 27.3. The Mac runs the desktop on this combination.

## Power profiles

`powerprofilesctl` switched the `apple-clpc` platform profile, and the kernel readback matched each time.
Load: 14 threads of an integer loop for 7 s, two rounds per profile, on AC power with the desktop in use.
Clocks and "Total System Power" (SMC) are averages of 8 samples per run.

| Profile | Kernel profile | P clusters | E cluster | Work, billion loops/s | System power |
| --- | --- | --- | --- | --- | --- |
| power-saver | low-power | 2616 MHz | 2592 MHz | 5.83, 5.83 | 16.4 W, 16.2 W |
| balanced | balanced | 4512 MHz | 2592 MHz | 7.37, 7.57 | 28.1 W, 28.7 W |
| performance | performance | 4512 MHz | 2592 MHz | 7.66, 7.19 | 28.7 W, 28.6 W |

Performance and balanced did not differ beyond run-to-run variation in this short CPU load. The profile
was set back to balanced afterwards. Not tested: battery power, GPU load and long sustained load.

## Ray query and mesh shaders

The driver exposes `VK_KHR_acceleration_structure`, `VK_KHR_ray_query`, `VK_KHR_ray_tracing_pipeline`
and `VK_EXT_mesh_shader` (task and mesh). Two small purpose-written Vulkan tests were run:

| Test | Result |
| --- | --- |
| Ray query in a compute shader: 64 triangles, 2 instances, 20 runs of 65536 rays. Hit or miss, triangle, instance and distance compared with a CPU calculation | 951660 hits and 359060 misses, 0 wrong |
| Task and mesh shaders: 4 task and 64 mesh workgroups draw an 8x8 grid, 20 runs of 65536 pixels, exact colour compare | 0 wrong |

No GPU messages appeared in the kernel log. Not tested: the ray tracing pipeline, Vulkan CTS, validation
layers and real applications.
