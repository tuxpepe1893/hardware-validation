# J715: Omarchy edge validation pass on linux-aurora 7.3.0.aurora21-1

MacBook Air 15-inch, M4 (`apple,j715`, `apple,t8132`). macOS OS firmware / stub `26.6.2` (`asahi,system-fw-version: 27.2`, `asahi,iboot1-version: mBoot-20457.41.3`, `asahi,iboot2-version: mBoot-18000.161.10`).

Software under test (2026-12-22):
- Omarchy edge (`omarchy-dev` `4.6.0.r9549.g832a10b-1`, `omarchy-mac` `0.2.14-5`), Hyprland `0.57.2-26` on Wayland.
- `linux-aurora` `7.3.0.aurora21-1` (`7.3.0-21-1-ARCH`, built from `omacom/linux-aurora` commit `d3727d6d65b1`, synced to `aurora-silicon/linux` `rtb-1` `87d21ba70286`).
- Aura `1.0.0b21-gb31fa7f6` (stage 1 `1.0.0b18-gbddf4541`, stage 2 `1.0.0b21-gb31fa7f6`, package `aura` `1.0.0b21.3-1`), kernel's own `t8132-j715.dtb`.
- `mesa-aurora` `1:27.0.0_devel.20261220.243657.d3ab9bb2a08-3` (Vulkan `1.4.370`).
- Default Omarchy kernel command line (`user4k=on`).

All checks below were run live on an owner J715 unit on 2026-12-22 (19:11Z–19:45Z).

## Working rows

- **Notch (`notch`):**
  - Device tree exposes `asahi,show-notch: 1`.
  - Kernel logs: `apple-dcp 30ae00000.dcp: Detected display with notch of 64 pixel (shown)`.
  - Hyprland reports `eDP-1` at `2880x1864@60`, scale `2` (`1440x932` logical), with top reserved inset `reserved: [0, 28, 0, 0]` keeping desktop windows below the notch while using the full panel.

- **GPU hardware ray tracing + mesh shading (`gpu-rt-mesh`):**
  - Direct Vulkan enumeration against `libvulkan.so.1` (`aurora_icd.aarch64.json`, `mesa-aurora 27.0.0-devel 20261220`) reports `Apple M4 (G16G B0)` (`Vulkan 1.4.370`, 201 device extensions) exposing all four extensions:
    - `VK_EXT_mesh_shader`
    - `VK_KHR_acceleration_structure`
    - `VK_KHR_ray_query`
    - `VK_KHR_ray_tracing_pipeline`

- **Touch ID, built-in sensor (`touchid-internal`):**
  - `fprintd` device online at `/net/reactivated/Fprint/Device/0` (`Apple secure enclave fingerprint sensor (press)`) with 1 enrolled finger (`right-index-finger`).
  - Kernel SEP biometric restore survived reboot cleanly:
    - `apple_sep 3aa600000.sep: Touch ID: restored 1 enrolled identity/identities; enrolment survived reboot`
    - `apple_sep 3aa600000.sep: Touch ID: unlock preflight gate passed for user 1000`
  - Live verification match confirmed in kernel log:
    - `apple_sep 3aa600000.sep: verify: match operation opened (OPERATION_DEVICE_LIST, 1 device(s))`
    - `apple_sep 3aa600000.sep: verify: enclave matched identity <redacted> (host index present)`

- **Secure Enclave (`sep`):**
  - `apple_sep 3aa600000.sep: SEP platform profile: T8132/J713/J715`
  - `apple_sep 3aa600000.sep: xART: APFS-resolved .gl extent (base 0x4d4000); 170 slots, 11 live records, max revision 8237, 0 malformed, 0 duplicate, 0 repaired; writes ENABLED`
  - `apple_sep 3aa600000.sep: trusted-keys: registering "trusted" key type backed by the SEP ref-key seal`
  - `apple_sep 3aa600000.sep: ready in 3116 ms: 12 endpoints (cntl sbio scrd sse hdcp xars sks xarm hibe pnon skdl stac), key store open`
  - Hardware TRNG active: `/sys/class/misc/hw_random/rng_current` = `apple-sep` (`rng_available`: `apple-sep none`).

- **SMC: sensors/thermals, AC adapter, lid + power button, RTC (`smc`):**
  - `macsmc_hwmon-isa-0000` live readings verified via `sensors`: Battery Voltage (`12.91 V`), Charger Input Voltage (`20.01 V`), Battery Hotspot (`+32.6°C`), Charge Regulator (`+38.4°C`), NAND Flash (`+37.6°C`), WiFi/BT Module (`+39.7°C`), 15 SoC die sensors (`Te05`/`Te09`/`Te0H`/`Te0S`, `Tp01`–`Tp1R`, `+48.7°C` to `+51.9°C`), AC Input Power (`10.63 W`), 3.8 V Rail Power (`5.94 W`), Total System Power (`8.37 W`), AC Input Current (`531 mA`), Display Supply Current (`4 mA`).
  - Additional live hwmon devices: `macsmc_soc_die` (`+52.4°C`), `macsmc_ac`, `macsmc_battery`, `apple_pmp` (`+54.2°C`), `apple_pmp_power` (P/E/GPU rails), `apple_aon_ptd`.
  - J715 (MacBook Air) is fanless (no fan hardware).
  - `Apple SMC power/lid events` input device active; `systemd-logind` recorded real `Lid closed.` and `Lid opened.` transitions cleanly.
  - Both RTCs online with valid `since_epoch`: `rtc0` (`macsmc-rtc`) and `rtc1` (`apple-pmu-rtc`). Note: unattended RTC `wakealarm` wakeup was not exercised during this active session.

- **Power profiles (`power-profiles`):**
  - `powerprofilesctl` exposes `power-saver`, `balanced`, and `performance` (`CpuDriver: cpufreq`, `Degraded: no`).
  - Live switching verified across all three profiles and restored:
    - `power-saver` -> `schedutil`, policy0 max `4104000 kHz`
    - `balanced` -> `schedutil`, policy0 max `4464000 kHz`
    - `performance` -> `performance`, policy0 max `4464000 kHz`

- **USB-C Power Delivery (`usb-pd`):**
  - All 3 Type-C ports live under `/sys/class/typec/`:
    - `port0`: `power_role=[sink]`, `data_role=[device]`, `op_mode=default` (unconnected)
    - `port1`: `power_role=[source] sink`, `data_role=[host] device`, `op_mode=usb_power_delivery`, `port1-partner` active, sourcing `5.00 V / 250 mA` (max `1.50 A`) via `tps6598x-source-psy-1-0c`
    - `port2`: `power_role=source [sink]`, `data_role=[host] device`, `op_mode=usb_power_delivery`, `port2-partner` active, charging at `20.00 V / 1.75 A` (35 W PD) via `tps6598x-source-psy-1-0a` (`macsmc-ac` `online=1`, `macsmc-battery` `Full 100%`).

## Observed, left untested

- **Arm SME (`sme`):** `CONFIG_ARM64_SME=y` is compiled in, and SME is intentionally default-off on `rtb-1` (`8832a5fd3af3`), so `sme` is not advertised in `/proc/cpuinfo` on default cmdline; left untested.
- **Wi-Fi 6 GHz (`wifi-6ghz`):** `iw phy` advertises Band 4 (6 GHz channels `6015–6235+ MHz`, `no IR`), currently associated on 5 GHz ch44; left untested until tested against a 6 GHz AP.
- **MagSafe 3 (`magsafe`):** Charging was exercised over USB-C PD (`port2`) rather than MagSafe 3; left untested.
