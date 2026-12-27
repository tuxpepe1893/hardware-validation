# J414s Omarchy (Arch Linux ARM) kernel 7.3.0.aurora1-92 sweep 2 delta report

Follow-up delta hardware validation report for a 14-inch MacBook Pro M2 Pro (`j414s`, `Mac14,9`, SoC `t6020`) running Arch Linux ARM / Omarchy with Hyprland Wayland on `linux-aurora 7.3.0-1-92-ARCH` and the `27.2` stub.

This sweep-2 update records only 3 validation rows in `status/j414s.yml` (`gpu`, `boot-attestation`, and `hdcp`). All other rows in `status/j414s.yml` are left untouched.

## Environment

| Field | Value |
| --- | --- |
| Board | MacBook Pro 14-inch M2 Pro (`apple,j414s`, `apple,t6020`), 10-core CPU, 16-core G14S B1 GPU, 32 GB RAM, APPLE SSD AP1024Z (`931.8G`) |
| Distribution | Omarchy Arch Linux ARM (`aarch64`), Hyprland Wayland |
| Kernel | `linux-aurora 7.3.0-1-92-ARCH` (`aurora-silicon/linux` commit `ecade607cd56`), default cmdline |
| Boot / Firmware | OS fw `27.2` (`mBoot-20457.61.4`), Aura `1.0.0b23.1` |
| Userspace | Mesa `27.0.0-devel` (`git-2ab6c2b129`, Borealis), `aurora-sep` PASS (`23` pass, `0` warn, `0` fail) |
| System health | 0 failed systemd units, 0 kernel errors across tested subsystems |
| Date / Tester | `2026-12-26` / `JJRPF` |

## Delta rows updated in `status/j414s.yml`

| Feature | State | Summary |
| --- | --- | --- |
| `gpu` | `working` | Upgraded from `partial`: G14S B1 (`rev 0x11`, 16 active cores, `1398 MHz` max clock via `DRM_IOCTL_ASAHI_GET_PARAMS` and DT `opp-table-gpu`), OpenGL 4.6 / GLES 3.2 and Borealis Vulkan 1.4.370 accelerated, Geekbench 6.7.2 Vulkan `62334` (`8/8` workloads), 0 GPU faults |
| `boot-attestation` | `partial` | Read-only live `/dev/sep-attest` + `/dev/sep-pnon` challenges verified with `sep_stage1/verifier.py` (ECDSA + 5-event sealed `AURMBL01` + independent SHA-384 witness matches) with Touch ID healthy; default boot remains advisory with `lockdown=none` and no `/dev/tpmrm0` (`aurora-platform#57`) |
| `hdcp` | `partial` | `CONFIG_DRM_APPLE_HDCP=y` and `CONFIG_APPLE_SEP_HDCP_INTERFACE=y` active with SEP `hdcp` endpoint and external connector properties exposed; active KMS `Desired -> Enabled` authentication not exercised while Hyprland holds DRM master |

### GPU full clocks + GL/Vulkan (`gpu`, upgraded from `partial` to `working`)

- `DRM_IOCTL_ASAHI_GET_PARAMS` on `/dev/dri/renderD128` (`aurora 406400000.gpu`, G14 firmware `27.2`):
  - `G14S B1` (`rev 0x11`, `chip_id 0x6020`), 2 clusters, 16 active cores (`core_masks 0x1ef` / `0x1ef`)
  - `max_frequency_khz`: `1398000` (`1398 MHz`; DT `/proc/device-tree/opp-table-gpu` spans `444`-`1398 MHz` across `opp01`..`opp08`)
- Direct OpenGL `4.6` (Core and Compatibility), OpenGL ES `3.2`, and Borealis Vulkan `1.4.370` (`Mesa 27.0.0-devel git-2ab6c2b129`).
- Geekbench `6.7.2` Vulkan GPU compute scored `62334` (`8/8` workloads, https://browser.geekbench.com/v6/compute/7028820) with 0 GPU faults in the kernel log.

### Remote boot attestation (`boot-attestation`, `partial`)

- Read-only live `/dev/sep-attest` and `/dev/sep-pnon` challenges (fresh `32 B` nonce in `0.937 s`, fresh `16 B` nonce in `0.936 s`) verified with `aurora-platform/attestation/sep_stage1/verifier.py`:
  - `chip 0x6020`, `AONSecurity 0x2f`, nonce match, `LocalPolicy` TBPM match
  - self-SPKI ECDSA PASS, outer OSK ECDSA PASS
  - 5-event sealed `AURMBL01` measured boot log (`728 B`, `slot_flags=0x6`, locked, streaming SHA-384 replay match)
- Independent SHA-384 witness matches in `AURMBL01`:
  - `dtb` (`/usr/lib/modules/7.3.0-1-92-ARCH/dtbs/t6020-j414s.dtb`, `137,145 B`, SHA-384 `6d836ddc1628b432b5b4651ab9b9acf1bf11ac1f2dd3ca19ec7a15bae31798aafc76406afa83804f59498a9efcec4bac`, verdict `6`)
  - `kernel` (`/usr/lib/aurora-boot/u-boot-nodtb.bin`, `868,384 B`, SHA-384 `1bd3b75ab9a207e82852d2a1139ea5a69ea64964ee2344019f0b641a0cde21ccf4f5e32da05ca9709d16833d631e91ce`, verdict `6`)
  - `prev-stage-0` (verdict `5`), `stage1-info` (verdict `6`), `secboot-policy` (verdict `6`)
- Touch ID coexistence verified post-challenge: `aurora-sep status` PASS (`23` pass, `0` warn, `0` fail; keystore open, `touchid` ready, restore restored, 0 log errors).
- Known gap (remains `partial` fleet-wide, https://github.com/aurora-silicon/aurora-platform/issues/57): default boot is advisory (`stage1_flavour=dev`, `policy="u-boot off, stage2 off, stage1 off"`, `state=unverified`, `uefi_secure_boot=off`, `lockdown=none`, no `/dev/tpmrm0`).

### HDCP 2.2 on external outputs (`hdcp`, `partial`)

- Kernel built with `CONFIG_DRM_DISPLAY_HDCP_HELPER=y`, `CONFIG_DRM_APPLE_HDCP=y`, and `CONFIG_APPLE_SEP_HDCP_INTERFACE=y`.
- `apple_sep 396400000.sep` ready with the `hdcp` endpoint present.
- `modetest -M apple -c` confirms external connectors `HDMI-A-1` (`94`), `DP-1` (`106`), `DP-2` (`114`), and connected `DP-3` (`122`, `3840x2160@143.99 Hz` via TB4 dock) expose `Content Protection` (`Undesired=0`, `Desired=1`, `Enabled=2`) and `HDCP Content Type` (`HDCP Type0=0`, `HDCP Type1=1`); internal `eDP-1` (`49`) omits them as expected.
- Known gap: active `Content Protection` `Desired -> Enabled` KMS authentication was not exercised while Hyprland holds DRM master (`hdcp` marked `partial`).
