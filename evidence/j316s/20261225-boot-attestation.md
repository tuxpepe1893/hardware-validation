# J316s saved-default & paired enforcing boot attestation on 25 December 2026

**Partial.** Live remote SEP attestation passed (M1 `3/3` present ECDSA signatures; strict `4/4` `aaBlob` REJECT preserved) on both the **saved production default** (`7.3.0-89.fc45.aurora.aarch64` + Aura `1.0.0b23.1-1-g839d6986`) and on the **paired enforcing Secure Boot trials** (`v1.0.0b23-15-gc106f72f` + `7.3.0-89.fc45.aurora.aarch64`, paired with the same-day `j316s` 8-stage enforce pass `8f08b6bc`), superseding the [21 December broken saved-boot status](20261221-saved-boot-status.md). Status remains `partial` because: (1) M1-family SEP quotes omit `aaBlob` (`3/3` present ECDSA signatures pass; strict `4/4` `aaBlob` check remains rejected pending M1 equal-assurance verifier policy), (2) the saved default runs in advisory mode (`policy=u-boot off, stage2 off, stage1 off`, `lockdown=[none]`, `sig_enforce=N`, `kexec_load_disabled=0`, no `/dev/tpm0`), and (3) Apple `dcrt` key provenance and release-signed CoRIM admission remain open. See [tracking issue #57](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Saved-default boot environment

Collected read-only on `boot_id=648332ab-0d7c-4bb6-a436-882d5e3bad61` with zero writes to the Mac and zero reboots. Both pre- and post-collection invariant checks confirmed `SELinux=Enforcing`, `0` failed systemd units, empty `next_entry`, and `/boot/efi/aura-try` absent.

| Property | Observed value |
|---|---|
| Kernel | `7.3.0-89.fc45.aurora.aarch64` (`97e6863748acd7516f61c81fd59a2125e1e99534`) |
| Stage 1 | `1.0.0b20-179-gb8c198bd` (`stage1_flavour=dev`) |
| Stage 2 | `1.0.0b23.1-1-g839d6986` (`aura-1.0.0~b23.1-1.fc45.aarch64`, cold-started SEP `aurora,sep-handoff` active) |
| U-Boot | `uboot-aurora-2026.07-34.fc45.aarch64` |
| SEP / TPM devices | `/dev/sep-attest`, `/dev/sep-bio`, `/dev/sep-bio-rearm`, `/dev/sep-key`, `/dev/sep-pnon`; no `/dev/tpm*` |
| Boot security record | `policy=u-boot off, stage2 off, stage1 off`, `state=unverified`, `advisory=1`, `uefi_secure_boot=off` |
| Runtime hardening | `lockdown=[none]`, `sig_enforce=N`, `kexec_load_disabled=0`, `28` DMA IOMMU groups |

## Independent witnesses matched against `AURMBL01`

The 5-event sealed measured boot log (`dtb`, `kernel`, `prev-stage-0`, `stage1-info`, `secboot-policy`; slot flags `0x6`, locked) matched independent SHA-384 witnesses read directly from the Mac's installed kernel and U-Boot packages:

| Component | Source on Mac | Size (B) | SHA-384 | Verdict |
|---|---|---:|---|---|
| `dtb` | `/usr/lib/modules/7.3.0-89.fc45.aurora.aarch64/dtb/apple/t6000-j316s.dtb` | 140,900 | `aaa57d810769ffb1f4eddc96d3ca9d28bbf863c96a27f35d45867de0f8992dbde4df8bbf8c9314a88d192fdaf93d86a7` | `6` (measured) |
| `kernel` (U-Boot) | `/usr/share/uboot/apple_m1/u-boot-nodtb.bin` | 868,536 | `2dc08ec8d4b5be31098f6d3e8a97015567debdbbea2e4fc5a879cbe722fccc01825ee07a9f07c56e069c8a6b36e71469` | `6` (measured) |
| `prev-stage-0` | Stage 1 handoff record | — | `aeceea93bceaf5a363ad9998e53c88cc8738310fb28217982ddc03fca3a01a9412820c624c2217de868a768f35f05d37` | `5` (unsigned) |
| `stage1-info` | Booted Stage 1 LocalPolicy COIH | — | `734140ffe34fc022e9cdefd5d9a0cfd6203a4a1c89670a336b826f071a4118f3cdb453c76a223c0ecb7a6d3100a9961d` | `6` (measured) |
| `secboot-policy` | Stage 2 policy string | — | `571ad683ab897ef2f88688a80066a093418c003c57e222ec76a226f5149d40a0cbfd7fac38bb0ed6ecf20ca0dcc8b2a7` | `6` (measured) |

## Live remote challenge and negative controls

The buildbox generated fresh 32-byte and 16-byte random nonces, streamed `aurora-platform@66623cc` `attestation/aurora-attest-collect` (`dc58ce944a30f47d...`) over SSH stdin, and verified both quotes against the pinned 17 December J316s hardware DAK:

| Challenge | Elapsed | Chip / `AONSecurity` | M1 ECDSA (present) | Strict 4/4 `aaBlob` | LocalPolicy TBPM | Sealed log & slot lock | `sep-csr/1` lab CoRIM | Negative controls refused |
|---|---:|---|---|---|---|---|---|---|
| Fresh 32 B | 1.173 s | `0x6000` / `0x2f` | 3/3 PASS (`osk`, `self`, `outer`) | REJECT (`aaBlob` absent) | Match | Match (`0x6`, locked) | PASS (`release_authorized=false`) | Strict 4/4, wrong nonce, wrong DTB, wrong U-Boot, 1-bit outer sig, 1-bit MBL framing, 5/5 component SHA-384 flips |
| Fresh 16 B | 0.902 s | `0x6000` / `0x2f` | 3/3 PASS (`osk`, `self`, `outer`) | REJECT (`aaBlob` absent) | Match | Match (`0x6`, locked) | PASS (`release_authorized=false`) | Strict 4/4, wrong nonce, wrong DTB, wrong U-Boot, 1-bit outer sig, 1-bit MBL framing, 5/5 component SHA-384 flips |

## Paired enforcing Secure Boot + live remote SEP attestation (`v1.0.0b23-15-gc106f72f`)

Paired with the same-day `j316s` 8-stage enforcing Secure Boot pass (`8f08b6bc`; `e2-unsigned`, `e3-stranger`, `e4-tampered-uki`, and `e5-tampered-stage2` all physically refused and self-reverted), Stage 2 enforcing (`e1-signed`) and re-signed 1-bit `apple,j316s` DTB tamper-control (`e5c-tamperctl`) images were booted via `aura-try` (`owner` test keys, `release_authorized=false`), proving M1 cold-start SEP handoff works inside enforcing Secure Boot:

| Trial | Enforcing state | Live remote SEP attestation (`32 B` / `16 B`) | Cross-boot & strict negative controls |
|---|---|---|---|
| `e1-signed` (`boot_id=905b2c63...`, `50 s`) | `SecureBoot=1`, `SetupMode=0`, `lockdown=integrity`, `sig_enforce=Y`, `kexec_load_disabled=1`, `28` DMA IOMMU groups, signed addon applied, unsigned/stranger rejected, 7/7 runtime refusals + signed `dummy.ko` PASS | **M1 3/3 ECDSA ACCEPT** (`1.101 s` / `0.890 s`), exact `t6000-j316s.dtb` (`aaa57d81...`) + seeded enforcing U-Boot (`062c3d0e...`) SHA-384 witness match, `secboot-policy` enforcing (`7e121acd...`), `prev-stage-0` verdict `6`, lab `sep-csr/1` CoRIM PASS | **Strict 4/4 `aaBlob` REJECT preserved**; saved advisory boot **REJECTED** (`witness SHA-384 mismatch for kernel`) |
| `e5c-tamperctl` (`boot_id=19bb0a80...`, `46 s`) | `SecureBoot=1`, `SetupMode=0`, `lockdown=integrity`, `sig_enforce=Y`, `kexec_load_disabled=1`, 7/7 runtime refusals PASS | **M1 3/3 ECDSA PASS on own pins** (`dtb` `bea9a504...`, `1.134 s` / `0.890 s`) | **Strict 4/4 `aaBlob` REJECT preserved**; **EXPLICITLY REJECTED against `e1-signed` golden enforcing CoRIM** (`REJECTED: witness SHA-384 mismatch for dtb`, both `32 B` and `16 B`) |
| `final-prod` (`boot_id=ddb610db...`, `38 s`) | Saved `m1n1/boot.bin` (`ed5469b1...`) and `BOOTAA64.EFI` (`24320d31...`) byte-exact restored, `marker=none`, `trial=none`, `SELinux=Enforcing`, `0` failed units | — | — |

## Honest limits

- M1-family (`0x6000`) SEP quotes carry no `aaBlob` and report `AONSecurity = 0x2f` (shared with M2/M3); the default strict `SepCsrVerifierService` rejects them pending M1 equal-assurance verifier policy (`docs/eac-linux/20261218-m1-equal-assurance.md`).
- `kernel` in the Stage 2 `AURMBL01` log measures U-Boot, not the Linux kernel/initramfs/cmdline; the saved boot runs in advisory mode with UEFI Secure Boot and lockdown off.
- Key continuity is anchored to the lab-pinned J316s DAK (no Apple `dcrt` chain against an adversarial owner); no resident EL2 `TPM_GUEST` (`/dev/tpm0`), no P3 DMA isolation proof, and no production release-signed CoRIM.
- Lab receipts: `traces/boot/20261225-eac-saved-attest/j316s-saved-attest.json` and `traces/boot/20261225-eac-enforce-j316s/` (`SHA256SUMS` verified).
