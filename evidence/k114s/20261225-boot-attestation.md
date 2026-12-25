# K114s saved-default & paired enforcing boot attestation on 25 December 2026

**Partial.** Live remote SEP attestation passed on both the **saved production default** Ubuntu installation (`7.3.0-10-aurora` + `stage1=1.0.0b23` + `stage2=1.0.0b23.2`) and on the **paired 8-stage enforcing Secure Boot matrix** (`v1.0.0b23-15-gc106f72f` + `7.3.0-10-aurora`, co-executed with `SECBOOT-SHIP`'s `k114s` 8-stage enforcing pass). Status remains `partial` because the saved default still boots in advisory mode (`policy=u-boot off, stage2 off, stage1 off`, `lockdown=[none]`, `sig_enforce=N`, `kexec_load_disabled=0`, no `/dev/tpm0`), without Apple `dcrt` key provenance or release-signed CoRIM admission. See [tracking issue #57](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Saved-default boot environment

Collected read-only on `boot_id=5c14ff8a-5ece-4a98-8a67-9e6f4654f513` with zero writes to the Mac and zero reboots. Both pre- and post-collection invariant checks confirmed `0` failed systemd units, empty `next_entry`, and `/boot/efi/aura-try` absent.

| Property | Observed value |
|---|---|
| Kernel | `7.3.0-10-aurora` (Ubuntu) |
| Stage 1 | `1.0.0b23` |
| Stage 2 | `1.0.0b23.2` (`aura=1.0.0~b23.2-1`, `aurora,sep-handoff` active) |
| U-Boot / Platform | `uboot-aurora=2026.07.aurora16-3`, `aurora-firstboot=0.1.13-23` |
| SEP / TPM devices | `/dev/sep-attest`, `/dev/sep-bio`, `/dev/sep-bio-rearm`, `/dev/sep-key`, `/dev/sep-pnon`; no `/dev/tpm*` |
| Boot security record | `policy=u-boot off, stage2 off, stage1 off`, `state=unverified`, `advisory=1`, `uefi_secure_boot=off` |
| Runtime hardening | `lockdown=[none]`, `sig_enforce=N`, `kexec_load_disabled=0`, `44` DMA IOMMU groups |

## Independent witnesses matched against `AURMBL01`

The 5-event sealed measured boot log (`dtb`, `kernel`, `prev-stage-0`, `stage1-info`, `secboot-policy`; slot flags `0x6`, locked) matched independent SHA-384 witnesses read directly from the Mac's installed kernel DTB and Stage 2 U-Boot payload:

| Component | Source on Mac | Size (B) | SHA-384 | Verdict |
|---|---|---:|---|---|
| `dtb` | `/usr/lib/modules/7.3.0-10-aurora/dtb/apple/t6050-k114s.dtb` | 256,001 | `26ba67683732e8482365d5d64dafb574603c1377d8db4c9d951d3fe8a4af9752dd77f340b79681b0f63dbf53e3609d09` | `6` (measured) |
| `kernel` (U-Boot) | `/boot/efi/m1n1/boot-ctxr.bin:gz0` | 870,928 | `0b610e4bf47da026c37c848b3f4d9722ed5b90cc1ae0810972a87ac8abba9d5669232b27413a53bc0058df6e7278257d` | `6` (measured) |
| `prev-stage-0` | Stage 1 handoff record | — | `2d32bdc5b681daf8fb6477b9c3a8c6505283ecec6ea59a8bd6e17c00f5da3a172b361d26b4dc352fb226dfade17e1252` | `5` (unsigned) |
| `stage1-info` | Booted Stage 1 LocalPolicy COIH | — | `d66d14934e63c2aaaa7b0625ed890338930a5ec553e4b008c802777fae521560f9cfdf0327cd09f2c37a4b139011b09a` | `6` (measured) |
| `secboot-policy` | Stage 2 policy string | — | `571ad683ab897ef2f88688a80066a093418c003c57e222ec76a226f5149d40a0cbfd7fac38bb0ed6ecf20ca0dcc8b2a7` | `6` (measured) |

## Live remote challenge and negative controls

The buildbox generated fresh 32-byte and 16-byte random nonces, streamed `aurora-platform@66623cc` `attestation/aurora-attest-collect` (`dc58ce944a30f47d...`) over SSH stdin, and verified both quotes against the pinned 17 December K114s hardware DAK (continuity check across reboots and OS upgrades):

| Challenge | Elapsed | Chip / `AONSecurity` | DAK ECDSA | LocalPolicy TBPM | Sealed log & slot lock | `sep-csr/1` lab CoRIM | Negative controls refused |
|---|---:|---|---|---|---|---|---|
| Fresh 32 B | 0.768 s | `0x6050` / `0x800002f` | 4/4 PASS | Match | Match (`0x6`, locked) | PASS (`release_authorized=false`) | Wrong nonce, wrong DTB, wrong U-Boot, 1-bit outer sig, 1-bit MBL framing, 5/5 component SHA-384 flips |
| Fresh 16 B | 0.659 s | `0x6050` / `0x800002f` | 4/4 PASS | Match | Match (`0x6`, locked) | PASS (`release_authorized=false`) | Wrong nonce, wrong DTB, wrong U-Boot, 1-bit outer sig, 1-bit MBL framing, 5/5 component SHA-384 flips |

## Paired 8-stage enforcing Secure Boot + live remote SEP attestation (`v1.0.0b23-15-gc106f72f`)

Co-executed inside the `k114s` 8-stage enforcing Secure Boot matrix (`e2-unsigned`, `e3-stranger`, `e4-tampered-uki`, and `e5-tampered-stage2` all physically refused and self-reverted in `51 s`; `owner` test keys, `release_authorized=false`):

| Trial | Enforcing state | Live remote SEP attestation (`32 B` / `16 B`) | Cross-boot negative control |
|---|---|---|---|
| `e1-signed` (`boot_id=90d42006...`, `50 s`) | `SecureBoot=1`, `SetupMode=0`, `lockdown=integrity`, `sig_enforce=Y`, `kexec_load_disabled=1`, `44` DMA IOMMU groups, `aurora.vendorfw` bound, signed addon applied, unsigned/stranger rejected, 7/7 runtime refusals + signed `dummy.ko` PASS | **4/4 DAK ECDSA ACCEPT** (`0.751 s` / `0.632 s`), exact `t6050-k114s.dtb` (`26ba6768...`) + seeded enforcing Ubuntu U-Boot (`cd588832...`, `870,928 B`) SHA-384 witness match, `secboot-policy` enforcing (`7e121acd...`), `prev-stage-0` verdict `6`, lab `sep-csr/1` CoRIM PASS | Saved advisory boot **REJECTED** (`witness SHA-384 mismatch for kernel`) |
| `e5c-tamperctl` (`boot_id=2dbe7671...`, `43 s`) | `SecureBoot=1`, `SetupMode=0`, `lockdown=integrity`, `sig_enforce=Y`, `kexec_load_disabled=1`, 7/7 runtime refusals PASS | **4/4 DAK ECDSA PASS on own pins** (`dtb` `ee8a3c66...`, `0.702 s` / `0.616 s`) | **EXPLICITLY REJECTED against `e1-signed` golden enforcing CoRIM** (`REJECTED: witness SHA-384 mismatch for dtb`, both `32 B` and `16 B`) |
| `final-prod` (`boot_id=fd308620...`, `30 s`) | Saved `m1n1/boot-ctxr.bin` (`8a3bb7ea...`) and `BOOTAA64.EFI` (`9841f7ba...`) byte-exact restored, `marker=none`, `trial=none`, `0` failed units | — | — |

## Honest limits

- `kernel` in the Stage 2 `AURMBL01` log measures U-Boot, not the Linux kernel/initramfs/cmdline; the saved boot runs in advisory mode with UEFI Secure Boot and lockdown off.
- Key continuity is anchored to the lab-pinned K114s DAK (no Apple `dcrt` chain against an adversarial owner).
- No resident EL2 `TPM_GUEST` (`/dev/tpm0`), no P3 DMA isolation proof, and no production release-signed CoRIM.
- Lab receipts: `traces/boot/20261225-eac-saved-attest/k114s-saved-attest.json` and `traces/boot/20261225-eac-enforce-k114s/` (`SHA256SUMS` verified).
