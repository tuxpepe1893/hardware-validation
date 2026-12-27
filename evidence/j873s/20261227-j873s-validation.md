# J873s (Mac mini M5 Pro, T6050) Hardware Validation Evidence

- **Date:** 2026-12-27
- **Hardware:** Apple Mac mini (M5 Pro, 2026), `Mac17,16` / `apple,j873s` / `apple,t6050`, 18 CPU cores (2x6 M-cores + 6 P-cores), 20-core `G17S B1` GPU, 64 GB RAM, 1 TB NVMe, 10 GbE
- **System / OS Firmware:** `27.2` (`mBoot-20457.61.4` / `mBoot-20457.41.3`)
- **Bootloader:** Aura Stage 1 `1.0.0b23`, Stage 2 `1.0.0b23-130-g41789925` (`aurora-silicon/aura#1099`), U-Boot `0a3f6ab86666` (`aurora-silicon/u-boot#178`)
- **Kernel:** `7.4.0-j873s-audio-usb+` (integration build combining `aurora-silicon/linux#7835` front USB-C, `aurora-silicon/linux#8596` speakers/HDMI/DP audio at `31bdeb4573cd`, and `aurora-silicon/linux#8781` HDMI-CEC at `5d0fa6f9c801`)
- **Userspace:** Debian Testing (ARM64), Mesa `27.0.0~devel.202612232225.6e98bc6c876-1` (Borealis)

## Hardware Parts Read Live

- **NVRAM NOR flash (`mtd3`, `spi0.0`):** GigaDevice `GD25UF64E` (`nor-c88317`, JEDEC `c88317`)
- **Internal NVMe (`nvme0n1`):** Apple `SSD AP1024Z` (`ssd-ap1024z`, FW `241.60.3`)
- **Memory vendor (live ADT `dram-vendor`):** Samsung (`memory-samsung`)
- **Ethernet (`end0`, PCI `10ec:8127`):** Realtek `RTL8127A` 10 GbE (`rtl8127a`, `r8169`)

## Boot, Display, Audio, and Bootloader Input

- **boot / stub-272:** Boots to Sway Wayland in `12.393 s` (`292 ms` kernel + `2.810 s` initrd + `9.290 s` userspace), `0` failed systemd units.
- **hdmi-out / ext-display / ext-display-max:**
  - Stage 2 Aura (`1.0.0b23-130-g41789925`, `aura#1099`) publishes `1920x1080` `x2r10g10b10` HDMI framebuffer (Aura and GRUB visible on HDMI) with clean handoff to `apple-drm`.
  - Simultaneous `HDMI-A-1` (`1920x1200@100`, Dell P2425E) and USB-C `DP-1` (`1920x1080@120`, Dell U2424H) active; 3 simultaneous displays (2x USB-C + 1x HDMI, Apple's maximum count) verified all lit.
- **hdcp:** DRM connector `HDMI-A-1` (`dcp@2b2e00000`) `Content Protection` transitioned `Undesired (0) -> Desired (1) -> Enabled (2)` with `HDCP Content Type = Type 0` (`apple-dcp 2b2e00000.dcp: HDCP: encrypted, type 0 (repeater)`) and tore down cleanly back to `Undesired (0)`.
- **hdmi-cec (`linux#8781`, `5d0fa6f9c801`):** With `apple,hdmi-cec;` on `&dcpext0`, `/dev/cec0` registers on `2b2e00000.dcp` (`card 1, connector 88`), reads `Physical Address: 1.0.0.0` from Dell P2425E HDMI EDID, allocates `Logical Address 4 (Playback Device 1)`, and transmits frames via `cec-ctl` cleanly (`Tx, Not Acknowledged` on non-CEC PC monitor; `pending transmits: 0`, `0` kernel errors).
- **speakers / display-audio / headphones (`linux#8596`, `31bdeb4573cd`):**
  - Protected internal speaker ladder (`0.25` / `0.60` / `1.00` via `speakerguardd v2` `sgv2.voicing.j873`) + post-`s2idle` re-qualification (`Amp Fault Status = 0,0,0`) + live ear-check PASS.
  - HDMI/DP audio (`plughw:8,0`) playback pre- and post-`s2idle` PASS.
  - 3.5 mm headphone jack (CS42L84) live ear-check PASS.
- **boot-kbd-usb (`u-boot#178`, `0a3f6ab86666`):** Interactive USB keyboard navigation in GRUB verified on both the front USB-C hub (`05ac:800f`) and rear USB-C port (`sn201202x`), followed by clean Linux boot (`0` failed units).

## CPU, Memory, Security, and Platform

- **cpu-info / cpufreq / cpuidle:** All 18 CPUs online (`policy0` cpu 0-5 `300-4380 MHz`, `policy6` cpu 6-11 `300-4380 MHz`, `policy12` cpu 12-17 `300-4608 MHz`); all 3 clusters reached max frequency under load and entered deep idle (`state1` >117 s residency).
- **perf-pmu:** Direct `perf_event_open` hardware `cycles` and `instructions` counters verified on cpu0 (`2.00M` / `12.00M`), cpu6 (`2.00M` / `12.00M`), and cpu12 (`2.00M` / `12.00M`).
- **mte:** Userspace `PROT_MTE` `irg`/`stg` tagged write/read PASS (`tag=0xc`, `val=0x5a`) and synchronous tag-mismatch fault PASS (`SIGSEGV`, `si_code=9` `SEGV_MTESERR`).
- **sme:** One-shot boot with `id_aa64pfr1.sme=2` detected `SME2` with `SVL = 64 bytes` (`sme`, `sme2`, `sme2p1`, `smef32f32`, `smef64f64`, `smei8i32`, `smei16i64`, etc.); userspace `SMSTART` / `RDSVL` / `FMOPA` / `SMSTOP` passed `16/16` exact (`c[0]=6.0`), `0` failed units.
- **crypto-aes:** `ctr`/`cbc`/`ecb-aes-apple-sio` (`apple_aes`) selftests passed; `AF_ALG cbc(aes)-256` 16x64 KiB encrypt+decrypt roundtrip PASS at `1698.4 MB/s`.
- **smc / power-profiles / reboot:** `macsmc_hwmon` (234 temps, 1 fan at `999 RPM`, 3 power), `macsmc_soc_die`, `rtc0` (`macsmc-rtc`), `rtc1` (`apple-pmu-rtc` wakealarm), `/dev/watchdog0`; `powerprofilesctl` cycles `power-saver` / `balanced` / `performance`; multiple clean reboots.
- **sep / nfc / device-security:** SEP ready in `416 ms` with 12 endpoints, `/dev/hwrng` (`apple-sep`) TRNG reads verified, `xART` writes enabled, `trusted_key: source 'applesep'` registered; `apple-stockholm` NCI 1.0 controller (`0x04`, fw `45010160`) probed and parked off; `fwupdmgr security` (`fwupd 2.1.10-1+aurora2`) reports all Aurora Apple HSI attributes cleanly.
- **boot-attestation (`partial`, `aurora-platform#57`):** Read-only live remote SEP attestation (`aurora-attest-collect 0.1.13-25 --sep-csr --sep-pnon --include-blobs`, verified offline with `aurora-platform/attestation/sep_stage1/verifier.py`) passed on fresh 32 B (`0.435 s`) and 16 B (`0.420 s`) challenges (`chip 0x6050`, `chip_rev 0x11`, `AONSecurity 0x0800002f`, `custom_os_code=true`): nonce match, booted LocalPolicy IM4M `TBPM` match, `self_blob_by_self_spki` and `outer_tbs_by_osk_spki` ECDSA PASS, 5-event sealed `AURMBL01` (`728 B`, `slot_flags=0x6`, locked) streaming SHA-384 replay matched signed CSR slot, and independent SHA-384 witnesses matched `dtb` (`t6050-j873s.dtb`, `139,289 B`, `d53057fc...4738a4`) and `kernel` (U-Boot `0a3f6ab86666`, `1,148,168 B`, `72a92ee7...f79bbd13`). Remains `partial` fleet-wide because default boot is advisory (`stage1_flavour=dev`, `policy=u-boot off, stage2 off, stage1 off`, `lockdown=none`, no `/dev/tpm0`, no Apple `dcrt` chain or release CoRIM).
- **nvram / nvme:** `aurora-nvram read` reads `mtd3` cleanly; internal `nvme0n1` (`APPLE SSD AP1024Z`) 256 MiB direct I/O achieved `1.8 GB/s` write (`oflag=direct conv=fsync`) and `11.0 GB/s` read (`iflag=direct`), bit-exact SHA-256 PASS, discard enabled.

## GPU, Neural Engine, and Hardware Media Engines

- **gpu:** `Apple M5 Pro (G17S B1)` (20 cores) — OpenGL 4.6 Core / ES 3.2, Vulkan 1.4.370, OpenCL (`rusticl`, 20 compute units).
- **gpu-neural:** `VK_KHR_cooperative_matrix` exposes 29 modes; live `16x16x16` `fp16*fp16+fp32` `coopMatMulAdd` compute dispatch passed `256/256` bit-exact (`97.0`), `0` GPU faults.
- **gpu-rt-mesh:** Live `VK_KHR_acceleration_structure` + `VK_KHR_ray_query` BLAS/TLAS hit (`1, t=1.0000`) & miss (`0, t=-1.0`) PASS; live `VK_EXT_mesh_shader` `16x16` render passed `256/256` exact RGBA `(255,128,64,255)`, `0` GPU faults.
- **ane:** H17 ANE (`/dev/accel/accel0`, ABI 3, fw 27.2 `26B123/26B8125`) executed 10 frames of `h17-320x240` inference (`640x480` NV12) via `aurora-camera-denoise-bench -b ane` at `0.64 ms` p50 latency after two `s2idle` cycles, `0` faults.
- **video / av1 (AVD hw `40020`, `/dev/video17`):** GStreamer `v4l2codecs` (`640x480@30`, 15 frames each, `0` faults):
  - H.264 (`v4l2slh264dec`): `46.63 dB` PSNR PASS
  - HEVC (`v4l2slh265dec`): `45.39 dB` PSNR PASS
  - VP9 (`v4l2slvp9dec`): `50.01 dB` PSNR PASS
  - AV1 (`v4l2slav1dec`): `47.94 dB` PSNR PASS
- **video-enc (AVE fw `26B123`, `/dev/video16`):** `h264_v4l2m2m` and `hevc_v4l2m2m` encode `640x480@30` NV12 cleanly (`rc=0`, `0` faults).
- **jpeg (dual engines, HWREV `0x110010`):** Both engines (`/dev/video10->11` and `/dev/video14->15`) encoded bit-identical `152172 B` JPEGs (`SOI=ffd8`, `EOI=ffd9`) and decoded `460800 B` NV12 cleanly, `0` faults.
- **prores (id `0x40018`, `/dev/video12->13`):** Encoded `167414 B` ProRes (`icpf`) and decoded `614400 B` NV16 cleanly, `0` faults.
- **scaler (dual MSR23, `/dev/video18` & `/dev/video19`):** Both engines converted `640x480 AR24 -> 320x240 NV12` (`115200 B` exact), `0` faults.

## USB, Thunderbolt/USB4, Networking, and Sleep

- **usb / usb-pd (`linux#7835`):** Front VL822 USB-C hub (`05ac:800f`/`05ac:8010`) and 3 rear `sn201202x` USB-C/USB4 ports (`port0..2`, sourcing VBUS/VCONN + USB-PD) verified.
- **tb-p2p:** `thunderbolt0` UP to peer Linux MacBook Air (`1-1`); 5/5 bidirectional ICMP (`0.244 ms` / `0.343 ms` avg, `0%` loss), TCP throughput `15.85 Gbps` (`3962.6 MB` in `2.00 s`).
- **usb4-pcie:** USB4 `gen=4` `20.0 Gb/s x2` (`40 Gbps`) Ugreen ASM2464PD (`1b21:2463`) enclosure with Samsung SSD 980 PRO 2TB (`144d:a80a`, PCIe Gen4 x4 `16.0 GT/s`, 18/0/0 queues): read-only sequential direct read `2.6 GB/s` both pre- and post-`s2idle` with bit-identical 64 MiB SHA-256 and `0` PCIe/DART/NVMe errors.
- **ethernet / wake-on-lan:** `end0` (`r8169`, `RTL8127A`) active at `1000Mb/s Full` (`Wake-on: g`); magic packet from LAN peer woke `mini5` from `s2idle` in `7 s` (38 s before 45 s RTC fallback) with PCIe PME IRQ `141` incrementing `1 -> 2`.
- **wifi / bluetooth:** `wlp1s0f0` (`apple_centauri_t6050`) scans 2.4 GHz and 5 GHz SSIDs; `hci0` (`btcentauri_t6050`, BT 6.0 `version 17`) discovers nearby LE devices cleanly.
- **s2idle:** Multiple `rtcwake -d rtc1 -m mem` cycles passed cleanly with audio, ANE, WoL, and TB4 NVMe verified across sleep/wake (`0` failed units).

## Benchmarks (Geekbench 6.7.1 Preview Linux/AArch64)

- **bench-cpu:** `https://browser.geekbench.com/v6/cpu/19644907` (18 cores, 32/32 workloads, `rc=0`)
- **bench-gpu (Vulkan):** `https://browser.geekbench.com/v6/compute/7029337` (`Apple M5 Pro G17S B1`, 8/8 workloads, `rc=0`)
- **bench-gpu (OpenCL `rusticl`):** `https://browser.geekbench.com/v6/compute/7029339` (20 compute units, 8/8 workloads, `rc=0`)
