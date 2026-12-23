# J615 (MacBook Air 15" M3, T8122) — Default Fedora 45 Testing (`7.3.0-86`, `461837dc`) Verification Sweep

- **Date:** 2026-12-22
- **Machine:** Apple MacBook Air 15" M3 (`apple,j615`, `apple,t8122`, `G15G C0`)
- **Kernel:** `7.3.0-86.fc45.aurora.aarch64` (`linux` commit `461837dc`, `/sys/kernel/notes` SHA-256 prefix `3e124e9ae40e176c`)
- **Firmware / Boot chain:** OS FW `27.2`, System FW `27.2`, Stage 1 `1.0.0b20-179-gb8c198bd`, Stage 2 `dev-8785b07e4bf4`, U-Boot `2026.07-g5c0d5fe1a222`
- **Packages:** `kernel-aurora-7.3.0-86.fc45.aurora.aarch64`, `mesa-aurora-{dri,vulkan}-drivers-27.0.0-17.fc45.aurora.aarch64` (`Mesa 27.0.0-devel git-ede6b1ff5d`), `gstreamer1-plugins-good-1.28.10-2.fc45.aurora2.aarch64`, `gnome-shell-51.2-1.fc45.aurora2.aarch64`, `speakerguardd-v2-1.0.0~alpha.2-0.90.20261221git8fda6b077471.fc45.aarch64`, `aura-1.0.0~b23.1-1.fc45.aarch64`, `uboot-aurora-2026.07-33.fc45.aarch64`, `aurora-audio-4.1-36.fc45.noarch`, `aurora-gnome-topbar-44-93.fc45.noarch`, `aurora-platform-44-93.fc45.noarch`, `aurora-firstboot-0.1.13-23.fc45.noarch`
- **Cmdline:** default Fedora 45 (`ro rootflags=subvol=root rhgb quiet loglevel=3 rd.udev.log_level=3 systemd.show_status=auto panic=10 systemd.watchdog_sec=60`)
- **Boot health:** `SELinux=Enforcing`, `0` failed systemd units (pre and post sleep), `aurora-sep.service=active`, `boot_id=5e5cb77a-f3ab-4653-9058-d208d710459f`, `saved_entry=69a6cf506c21409daae09715a0f96ba4-7.3.0-86.fc45.aurora.aarch64`, `0` kernel oops/BUG/WARNING/ChannelError/DART faults.

## Summary of Verified Subsystems

1. **Boot, Reboot & Stub 27.2 (`boot`, `reboot`, `stub-27.2`):**
   - Upgraded via `dnf -y upgrade --refresh` from published Fedora 45 Testing (`7.3.0-84` -> `7.3.0-86`), clean reboot in 25 s, `SELinux=Enforcing`, `0` failed units.
   - `OS_FW=27.2`, `SYS_FW=27.2`, `STAGE2=dev-8785b07e4bf4`.

2. **Display, Notch & Backlight (`display-internal`, `notch`, `backlight`, `privacy-overlay`):**
   - `card1-eDP-1`: `connected`, `enabled`, `dpms=On`, `6` modes, `2880x1864` active pre- and post-deep sleep.
   - `apple-panel-bl`: `actual=31`, `max=500`, `power=0` pre- and post-deep sleep.
   - `SHOW_NOTCH_DT=00000031`; V27 DCP panel interfaces (`ep 2b iface 1/3/5`) opened cleanly.

3. **GPU — Borealis Vulkan, RT/Mesh & Gallium GLES (`gpu-vulkan`, `gpu-rt-mesh`, `gpu-opengl`, `gpu-gles`):**
   - Borealis (`Mesa 27.0.0-devel git-ede6b1ff5d`, `apiVersion=1.4.370`, `Apple M3 (G15G C0)`): `VK_EXT_mesh_shader`, `VK_KHR_acceleration_structure`, `VK_KHR_cooperative_matrix`, `VK_KHR_ray_query`, `VK_KHR_ray_tracing_pipeline` advertised.
   - Borealis probes (`MESA_SHADER_CACHE_DISABLE=1`): `VK_PROBE_3505` `96/96` PASS, `VK_PROBE_3506` `4096/4096` PASS, `PROBE_3493` `48` devices / `1152` BOs PASS, `RENDERPACK_3366` `16/16` PASS.
   - Gallium GLES 3.2: `GL_PROBE_3496` `128/128` PASS, `GL_PROBE_3497` `64/64` PASS, `GL_PROBE_3498` `458/458` PASS (`fds 8->8`, `srv_wait=1`), `GL_QUERY_3501` `256/256` PASS (`has_timer=1`).

4. **CPU, cpufreq, cpuidle, Perf PMU & Crypto AES (`cpu`, `cpufreq`, `cpuidle`, `perf-pmu`, `crypto-aes`):**
   - `8` CPUs (`aarch64`, CPU parts `0x042`/`0x043`), `apple-cpufreq` (`policy0 696000..4056000`, `policy1 744000..2748000`).
   - `cpuidle`: `apple_idle`, `S0=15159->17698`, `S1=13406->19098` across sweep + sleep.
   - PMU: `apple_t8122_pmu` present and `perf stat -e cycles` succeeds.
   - Crypto: `27` AES drivers in `/proc/crypto`; `AF_ALG` `cbc(aes)` + `xts(aes)` encrypt/decrypt roundtrip `PASS`.

5. **SMC, Power, MagSafe, USB-PD, Power Profiles, Kbd Backlight & NVRAM (`smc`, `battery`, `magsafe`, `usb-pd`, `power-profiles`, `kbd-backlight`, `nvram`):**
   - `RTC_DEV=rtc1` (`apple-pmu-rtc`), `15` hwmon devices.
   - `macsmc-ac` (`Mains`, `online=1`), `macsmc-battery` (`Full`, `cap=100`), `tps6598x-source-psy-1-{08,0a,0c}` (`3` Type-C ports, `2` partners).
   - `powerprofilesctl`: `balanced -> power-saver -> balanced`.
   - Keyboard backlight: `max=255`, `77 -> 32 -> 77`.
   - `aurora-nvram read`: `37` NVRAM variables read cleanly.

6. **Wi-Fi, 6 GHz, WoWLAN, Bluetooth, NFC, Sensors, USB, Input & NVMe (`wifi`, `wifi-6ghz`, `wake-on-lan`, `bluetooth`, `nfc`, `sensors-aop`, `usb`, `input`, `nvme`):**
   - `wld0` `UP`/`LOWER_UP` + `ping 10.1.1.240` OK before and after `s2idle` + `deep x2`; `WIFI_6GHZ_CHANNELS=50`; `WoWLAN` enabled (`wake up on magic packet`).
   - Bluetooth `Powered: yes` before and after `deep x2`.
   - NFC `apple-stockholm 4-09`: `NCI 1.0 controller, manufacturer 0x04, firmware 41010160, 0 RF interfaces; parked off`.
   - `IIO_DEVS=6` (`aop-sensors-{als-temp,devmotion6,las,als,accel,gyro}`).
   - USB/Thunderbolt: `6` `dwc3-apple` nodes, `2` Thunderbolt domains (`thunderbolt0 UP`), Apple MTP keyboard + Force Click multi-touch trackpad present; NVMe root disk (`APPLE SSD AP0256Z`) healthy.

7. **SEP, Touch ID, ANE & Security (`sep`, `touchid-internal`, `ane`, `device-security`, `secure-boot`, `boot-attestation`):**
   - `/dev/sep-{attest,bio,bio-rearm,key,pnon}` present; `aurora-sep.service=active`; `fprintd-list user` reports enrolled `Apple secure enclave fingerprint sensor (press)` (`2` prints).
   - `/dev/accel/accel0` present.
   - `fwupdmgr security --force`: Secure Enclave driver Found, Stage 1 manifest hash Found, fwupd plugins Untainted, Linux kernel Untainted; `BOOT_MEAS=5`, `LOCKDOWN=[none] integrity confidentiality` (`secure-boot` & `boot-attestation` stay `partial`).

8. **Audio & Microphones (`mics`, `speakers` silent check only):**
   - Quiet-hours compliant: no built-in speaker playback performed (volume muted/3% ceiling). `speakerguardd-v2.service` `active`, `0` errors in journal; PipeWire `sgv2.speaker.j615`/`sgv2.sense.j615` filter active (`speakers` stays `partial` pending authorized playback window).
   - Microphones: `arecord -D plughw:0,0 -f S16_LE -r 48000 -c 2 -d 1` captured `192044` B cleanly.

9. **Camera, Video Encode/Decode, AV1, Scaler, JPEG & ProRes (`camera`, `video-enc`, `video`, `av1`, `scaler`, `jpeg`, `prores`):**
   - FaceTime HD Camera (`2a4000000.isp`, `/dev/video0`): `10` frames captured pre-sleep (`31104000` B) and post-deep sleep (`31104000` B).
   - AVE hardware encode: `ffmpeg` `h264_v4l2m2m` (`68531` B) & `hevc_v4l2m2m` (`32400` B); GStreamer `v4l2h264enc` 1080p30 (`515996` B) & `v4l2h265enc` 1080p30 (`620125` B).
   - AVD hardware decode: `v4l2slh264dec` PASS, `v4l2slh265dec` PASS, `v4l2slav1dec` PASS.
   - Scaler (`31d000000.scaler`, `v4l2convert`): `1866240` B PASS.
   - JPEG (`299000000.jpeg`/`299008000.jpeg`, `v4l2jpegenc ! v4l2jpegdec`): PASS.
   - ProRes (`321000000.video-codec`, `/dev/video15`, `/dev/video16`): device nodes present, `2301799` B source encode PASS.

10. **Suspend & Deep Sleep (`s2idle`, `deep-sleep`):**
    - `MEM_SLEEP=s2idle [deep]`, `SUSPEND_BEFORE=0/0` -> `s2idle` (`1/0`) -> `deep #1` (`2/0`) -> `deep #2` (`3/0`), `DEEP_ENTRY_COUNT=2`.
    - Post-deep: `eDP-1` `connected`/`On`, `apple-panel-bl` `31/500`, camera `31104000` B, `wld0` `UP` + `ping 10.1.1.240` OK, Bluetooth `Powered: yes`, `aurora-sep` `active`, `FAILED_POST=0`, `SWEEP_DMESG_FAULTS=0`.

## Benchmarks (`bench-cpu`, `bench-gpu`, 2026-12-22 22:24 AEDT)

- Kernel: `7.3.0-86.fc45.aurora.aarch64` (`461837dc`), Aura `dev-8785b07e4bf4`, Mesa `27.0.0-devel git-ede6b1ff5d`, `profile=balanced`, `SELINUX=Enforcing`, `FAILED_PRE=0`, `FAILED_POST=0`, `BENCH_DMESG_FAULTS=0`.
- Geekbench 6.7.1 CPU: https://browser.geekbench.com/v6/cpu/19626875
- Geekbench 6.7.1 Vulkan (`Apple M3 (G15G C0)`, Borealis): https://browser.geekbench.com/v6/compute/7024109
- Geekbench 6.7.1 OpenCL (`rusticl`, `Apple M3 (G15G C0)`): https://browser.geekbench.com/v6/compute/7024111
