# J704 (Apple MacBook Pro 14" M5, T8142) — saved-default boot attestation on 26 December 2026

system firmware: 27.2

**Partial.** Zero-reboot live SEP attestation material collected on the **saved production default** installation (`7.3.0-1-100-ARCH` linux-aurora + Aura `1.0.0b23.2`). Status remains `partial` because the saved default still boots advisory (`policy=u-boot off, stage2 off, stage1 off`, `uefi_secure_boot=off`, `lockdown=[none]`, `sig_enforce=N`, `kexec_load_disabled=0`), there is no `/dev/tpm*` monitor TPM or `/dev/aurora-attest` v1 bundle, no Apple `dcrt` provenance, and no release-signed CoRIM admission yet. Tracking: [aurora-platform#57](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Saved-default boot environment

Collected read-only on `boot_id=5c8cfcbb-b102-4d4b-ad54-04022987c5cf` (booted 15:00 UTC) with zero writes to the boot chain and zero reboots.

| Property | Observed value |
|---|---|
| Kernel | `7.3.0-1-100-ARCH` (`linux-aurora 7.3.0.aurora1-100`, ALARM) |
| Stage 1 | `1.0.0b23` (`stage1_flavour=dev`) |
| Stage 2 | `1.0.0b23.2` (`m1n1/boot-ctxr.bin` == `boot.bin`, sha256 `8bf182453d0b…`) |
| Bootloader slot | Limine 12.12.0 in `EFI/BOOT/BOOTAA64.EFI`; UKI via `Aurora/limine/linux-aurora/linux.efi` |
| SEP / TPM devices | `/dev/sep-attest`, `/dev/sep-bio`, `/dev/sep-bio-rearm`, `/dev/sep-key`, `/dev/sep-pnon`; `apple_sep 30a600000.sep` ready, 12 endpoints, `handoff_active=1`; no `/dev/tpm*`, no `/dev/aurora-attest` |
| Boot security record | `policy=u-boot off, stage2 off, stage1 off`, `state=unverified`, `advisory=1`, `uefi_secure_boot=off`, `lp_coih=dd2bacab9cba…` |
| Runtime hardening | `lockdown=[none]`, `sig_enforce=N`, `kexec_load_disabled=0`, `bpf_lsm_active=true` |
| Kernel cmdline | `root=UUID=<redacted> arm64.nomte …` — no SECURE_TOKENS |

## Sealed measured boot log (`AURMBL01`, 728 B, slot flags `0x6` locked)

Parsed from `/sys/devices/platform/soc/30a600000.sep/measured_boot_log`; the `--sep-csr` blob is byte-identical to the sysfs file. Slot UUID present, slot digest matches `csr_digest` sysfs.

| Event | Type | Verdict | Len (B) | SHA-384 | Independent witness |
|---|---|---:|---:|---|---|
| `dtb` | 4 | 6 (measured) | 100,673 | `a0104b2c3ade489871a265fd6535dd437e09da266964ebe3562b9f101e925e4973f3230a157047530150f44042dfe912` | **MATCH** — `/usr/lib/modules/7.3.0-1-100-ARCH/dtbs/t8142-j704.dtb` |
| `kernel` (U-Boot) | 5 | 6 (measured) | 868,528 | `52d799d2220a6f71709f4072466be84e7e2a5b77a2ee612e0bf14d2efe4a6c2cd367fa68cbb1a66dc033d6fa41cb3133` | **MATCH** — `/usr/lib/aurora-boot/u-boot-nodtb.bin` |
| `prev-stage-0` | 2 | 5 (unsigned) | 114 | `5c118fea0d451fe3c0eda797dd1044a387be6ccb1bed627e11727d28f624ec3ea952c2257c4457c96970b4105426466e` | Stage 1 handoff record (not on disk) |
| `stage1-info` | 1 | 6 (measured) | 48 | `6e4eea26bb18e0104a7824e084d17bcd77cfafb5e88827b7ad991e1adeb70c0adcfaa05545bcc268b92e1865e9df72c8` | Booted Stage 1 LocalPolicy COIH |
| `secboot-policy` | 8 | 6 (measured) | 52 | <redacted> | Identical digest to j473's advisory policy string (`u-boot off, stage2 off, stage1 off`) |

## Live SEP challenge material (`aurora-attest-collect` 0.1.13-27)

Run as root at 15:33 UTC with fresh 32-byte nonce `d645928a…0efd` (`evidence/attest/nonce-prod.txt`); raw JSON `evidence/attest/collect-prod-20261226-153342.json` (contains blobs — keep private, not committed).

| Item | Result |
|---|---|
| `sep_csr` (`/dev/sep-attest`, ABI 1) | `available`, `collected`; slot_flags `0x6` (locked); `oska(DAK)` 1,469 B read; MBL 728 B; booted LocalPolicy IM4M 2,914 B |
| `sep_syskeys` (`/dev/sep-key` v4, features `0xe7`) | SIK/UIK/OIK/DAK/SDAK public keys read; DAK present |
| `sep_pnon` (`/dev/sep-pnon`) | blessed digest op `0x0E` ok (48 B); OIC op `0x26` ok (2,024 B); booted LocalPolicy op `0x36` ok — IM4M **byte-identical** to the `sep_csr` policy blob |
| `--monitor` (`/dev/aurora-attest`) | device absent — v1 monitor bundle not collected |

## Honest limits

- The `oska(DAK)` quote and `booted_local_policy` were **collected** but not yet ECDSA-appraised against a signed `sep-csr/1` CoRIM — no j704 release directory/CoRIM exists yet; verification is pending the same lab release material other boards used.
- Advisory boot: UEFI Secure Boot off, lockdown none, `prev-stage-0` verdict 5 (unsigned Stage 1→Stage 2 handoff). Key continuity is anchored to the device DAK read live, not an Apple `dcrt` chain.
- No resident EL2 `TPM_GUEST` (`/dev/tpm0`), no P3 DMA isolation proof, no production release-signed CoRIM.
- `kernel` in the MBL measures the seeded U-Boot, not the Linux kernel/initramfs/cmdline.
