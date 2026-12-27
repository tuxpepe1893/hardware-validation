# J413 (MacBook Air 13" M2, T8112, fw 27.2) saved-default SEP boot attestation refresh on `7.3.0-12-aurora` (`1ce5def3908e`)

**Partial.** Read-only live remote SEP attestation (`aurora-attest-collect --sep-csr --sep-pnon --include-blobs`, verified with `aurora-platform/attestation/sep_stage1/verifier.py`) passed on the stock saved Debian Aurora boot (`7.3.0-12-aurora`, Aura Stage 2 `1.0.0b23.2`, U-Boot `2026.07.aurora16-3` `ge42101402032`, `boot_id=99225268-dfa6-4c38-853d-fd7d59d203ad`) with Touch ID remaining fully operational on the same boot (superseding the 2026-12-17 Aura `1.0.0b22` Touch ID regression note). Status remains `partial` fleet-wide because default boot is advisory (`policy=u-boot off, stage2 off, stage1 off`, `lockdown=none`, no `/dev/tpm0`, no Apple `dcrt` chain or release CoRIM); see [aurora-platform#57](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Boot environment & Touch ID coexistence

- **Kernel:** `7.3.0-12-aurora` (`1ce5def3908e`), `0` failed systemd units.
- **Stage 2:** `aura 1.0.0b23.2`, `uboot-aurora 2026.07.aurora16-3` (`ge42101402032`, SHA-256 of `/boot/efi/m1n1/boot.bin` `0c0fb9091c8c70bc...`).
- **Posture:** `stage1_flavour=dev`, `policy=u-boot off, stage2 off, stage1 off`, `state=unverified`, `advisory=1`, `uefi_secure_boot=off`, `lockdown=none`, `bpf_lsm_active=true`, `tpmrm0_present=false`.
- **SEP & Touch ID coexistence:** `aurora-sep status` -> **PASS (23 pass, 0 warn, 0 fail)**: `apple_sep` bound to `25e400000.sep`, 12 endpoints, `keystore open`, `touchid ready`, `restore restored`, `log-errors 0`.

## Independent SHA-384 witnesses matched against sealed `AURMBL01`

5-event sealed measured boot log (`slot_flags=0x6`, locked, `728 B`, streaming SHA-384 replay matched signed Aurora CSR slot):

| Component | Source on J413 | Size (B) | SHA-384 | Verdict |
|---|---|---:|---|---|
| `dtb` | `/usr/lib/modules/7.3.0-12-aurora/dtb/apple/t8112-j413-fw27.dtb` | 108,731 | `5f788abcf5fe6882a6f0ddded99a313b44e05f323c107d6f682e88d8da718a91c928da2ca22788fdad2c5bc0e1f107ff` | `6` (measured) |
| `kernel` (U-Boot) | `/usr/lib/aurora-boot/u-boot-nodtb.bin` | 868,560 | `ba218d9b3d39181b4ce7a9dd3f4748e2fa0642aa8b7d27d3bd900d9e4193de7ac4f460260e34ad8b00aec94074f80e50` | `6` (measured) |
| `prev-stage-0` | Stage 1 handoff record | — | `45a15abe902fb13a73a31866ed773acb674a334b352291d169084214e58a93e8e341f2970070b3861f2a10e0fc6715c2` | `5` (unsigned) |
| `stage1-info` | Booted Stage 1 LocalPolicy COIH | — | `2db9690c3634dc78070db8cac80947a2e13b943c1aecfdf699b4d7e4f96a03d971a9ef125e4d62478b3db845fc892732` | `6` (measured) |
| `secboot-policy` | Stage 2 policy string | — | `571ad683ab897ef2f88688a80066a093418c003c57e222ec76a226f5149d40a0cbfd7fac38bb0ed6ecf20ca0dcc8b2a7` | `6` (measured) |

## Live remote challenges

| Challenge | Elapsed | Chip / `AONSecurity` | Nonce | LocalPolicy TBPM | Self-SPKI ECDSA | Sealed `AURMBL01` & slot lock | `dtb` & `kernel` SHA-384 |
|---|---:|---|---|---|---|---|---|
| Fresh 32 B | `1.957 s` | `0x8112` / `0x2f` | Match | Match | PASS | Match (`0x6`, locked) | Match |
| Fresh 16 B | `1.969 s` | `0x8112` / `0x2f` | Match | Match | PASS | Match (`0x6`, locked) | Match |
