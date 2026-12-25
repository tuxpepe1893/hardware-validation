# J473 saved-default boot attestation on 25 December 2026

**Partial.** Zero-reboot live remote SEP attestation passed on the **saved production default** installation (`7.3.0-86.fc45.aurora.aarch64` + Aura `1.0.0b23.1-1-g839d6986`). Status remains `partial` because the saved default still boots in advisory mode (`policy=u-boot off, stage2 off, stage1 off`, `lockdown=[none]`, `sig_enforce=N`, `kexec_load_disabled=0`, no `/dev/tpm0`), without Apple `dcrt` key provenance or release-signed CoRIM admission. See [tracking issue #57](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Saved-default boot environment

Collected read-only on `boot_id=cd0e958c-c7af-4f87-b128-77fdf7c60572` with zero writes to the Mac and zero reboots. Both pre- and post-collection invariant checks confirmed `SELinux=Enforcing`, `0` failed systemd units, empty `next_entry`, and `/boot/efi/aura-try` absent.

| Property | Observed value |
|---|---|
| Kernel | `7.3.0-86.fc45.aurora.aarch64` |
| Stage 1 | `1.0.0b20-179-gb8c198bd` (`stage1_flavour=dev`) |
| Stage 2 | `1.0.0b23.1-1-g839d6986` (`aura-1.0.0~b23.1-1.fc45`, `aurora,sep-handoff` active) |
| U-Boot / Platform | `uboot-aurora-2026.07-34.fc45.aarch64`, `aurora-platform-44-95.fc45.noarch` |
| SEP / TPM devices | `/dev/sep-attest`, `/dev/sep-bio-rearm`, `/dev/sep-key`, `/dev/sep-pnon`; no `/dev/tpm*` |
| Boot security record | `policy=u-boot off, stage2 off, stage1 off`, `state=unverified`, `advisory=1`, `uefi_secure_boot=off` |
| Runtime hardening | `lockdown=[none]`, `sig_enforce=N`, `kexec_load_disabled=0`, `25` DMA IOMMU groups |

## Independent witnesses matched against `AURMBL01`

The 5-event sealed measured boot log (`dtb`, `kernel`, `prev-stage-0`, `stage1-info`, `secboot-policy`; slot flags `0x6`, locked) matched independent SHA-384 witnesses read directly from the Mac's installed kernel and U-Boot packages:

| Component | Source on Mac | Size (B) | SHA-384 | Verdict |
|---|---|---:|---|---|
| `dtb` | `/usr/lib/modules/7.3.0-86.fc45.aurora.aarch64/dtb/apple/t8112-j473.dtb` | 101,438 | `186cb6b135e911236325cedb325ed2229e98a6db470fde62b0b9b5c237fc3b8cea7e9cd0b31e71c215b50f6632ccdb72` | `6` (measured) |
| `kernel` (U-Boot) | `/usr/share/uboot/apple_m1/u-boot-nodtb.bin` | 868,536 | `2dc08ec8d4b5be31098f6d3e8a97015567debdbbea2e4fc5a879cbe722fccc01825ee07a9f07c56e069c8a6b36e71469` | `6` (measured) |
| `prev-stage-0` | Stage 1 handoff record | — | `e41257434de8ba19a2946c18f369cbab4f4e144943100d1eb6ea80e74b02098303d33bec435742a766e1de432d7fa82b` | `5` (unsigned) |
| `stage1-info` | Booted Stage 1 LocalPolicy COIH | — | `1b3c25344923f529f8193ed3c1de3f7e857e4f8175d598aada850e3db29478610671871316777b87dfeee2b44c7cc5aa` | `6` (measured) |
| `secboot-policy` | Stage 2 policy string | — | `571ad683ab897ef2f88688a80066a093418c003c57e222ec76a226f5149d40a0cbfd7fac38bb0ed6ecf20ca0dcc8b2a7` | `6` (measured) |

## Live remote challenge and negative controls

The buildbox generated fresh 32-byte and 16-byte random nonces, streamed `aurora-platform@66623cc` `attestation/aurora-attest-collect` (`dc58ce944a30f47d...`) over SSH stdin, and verified both quotes against the pinned 17 December J473 hardware DAK (continuity check across reboots and OS upgrades):

| Challenge | Elapsed | Chip / `AONSecurity` | DAK ECDSA | LocalPolicy TBPM | Sealed log & slot lock | `sep-csr/1` lab CoRIM | Negative controls refused |
|---|---:|---|---|---|---|---|---|
| Fresh 32 B | 1.286 s | `0x8112` / `0x2f` | 4/4 PASS | Match | Match (`0x6`, locked) | PASS (`release_authorized=false`) | Wrong nonce, wrong DTB, wrong U-Boot, 1-bit outer sig, 1-bit MBL framing, 5/5 component SHA-384 flips |
| Fresh 16 B | 1.089 s | `0x8112` / `0x2f` | 4/4 PASS | Match | Match (`0x6`, locked) | PASS (`release_authorized=false`) | Wrong nonce, wrong DTB, wrong U-Boot, 1-bit outer sig, 1-bit MBL framing, 5/5 component SHA-384 flips |

## Honest limits

- `kernel` in the Stage 2 `AURMBL01` log measures U-Boot, not the Linux kernel/initramfs/cmdline; the saved boot runs in advisory mode with UEFI Secure Boot and lockdown off.
- Key continuity is anchored to the lab-pinned J473 DAK (no Apple `dcrt` chain against an adversarial owner).
- No resident EL2 `TPM_GUEST` (`/dev/tpm0`), no P3 DMA isolation proof, and no production release-signed CoRIM.
- Lab receipt: `traces/boot/20261225-eac-saved-attest/j473-saved-attest.json`.

## Paired enforcing-boot live remote SEP attestation (25 December 2026, 00:39–00:41 AEDT)

Paired with J473's same-day 8-stage enforcing Secure Boot pass ([20261225-272-secure-boot-enforce.md](20261225-272-secure-boot-enforce.md), `v1.0.0b23-15-gc106f72f` + `7.3.0-86`):
- **`e1-signed` (enforcing):** `SecureBoot=1`, `lockdown=integrity`, `sig_enforce=Y`, `kexec_load_disabled=1`, `25` DMA IOMMU, 7/7 runtime refusals + signed `dummy.ko` PASS, **4/4 DAK ECDSA ACCEPT** (`1.270 s` / `1.083 s`), exact `t8112-j473.dtb` + seeded enforcing U-Boot SHA-384 witness match, `secboot-policy` enforcing (`7e121acd…`), `prev-stage-0` verdict `6`, saved advisory boot **REJECTED** (`witness SHA-384 mismatch for kernel`).
- **`e5c-tamperctl` (re-signed 1-bit `apple,j473` DTB flip in Stage 2):** booted enforcing (`SecureBoot=1`, `lockdown=integrity`), live remote SEP quote (`1.292 s` / `1.103 s`) **EXPLICITLY REJECTED against `e1-signed` golden enforcing CoRIM** (`REJECTED: witness SHA-384 mismatch for prev-stage-0`, both 32 B and 16 B).
- `final-prod` restored and verified (`SELinux=Enforcing`, `failed=0`, `testdir=GONE`, `guard=off`). Status remains `partial` pending enforcing default, resident `/dev/tpm0`, release signing, and Apple `dcrt` key attestation.
