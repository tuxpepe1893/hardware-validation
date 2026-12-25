# J615 saved-default & paired enforcing boot attestation on 25 December 2026

**Partial.** Live remote SEP attestation passed on both the **saved production default** (`7.3.0-88.fc45.aurora.aarch64` + Aura `1.0.0b23.1-1-g839d6986`) and on the **paired 8-stage enforcing Secure Boot matrix** (`v1.0.0b23-15-gc106f72f` + `7.3.0-88.fc45.aurora.aarch64`, promoting `j615/secure-boot` to `working`). Status remains `partial` because the saved production default still boots in advisory mode (`policy=u-boot off, stage2 off, stage1 off`, `lockdown=[none]`, `sig_enforce=N`, `kexec_load_disabled=0`, no `/dev/tpm0`), without Apple `dcrt` key provenance or release-signed CoRIM admission. See [tracking issue #57](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Saved-default boot environment

Collected read-only on `boot_id=113c4f3e-7f83-4ee7-907b-0b8ec77a1a74` with zero writes to the Mac and zero reboots. Both pre- and post-collection invariant checks confirmed `SELinux=Enforcing`, `0` failed systemd units, empty `next_entry`, and `/boot/efi/aura-try` absent.

| Property | Observed value |
|---|---|
| Kernel | `7.3.0-88.fc45.aurora.aarch64` (`ad6dc4f4`) |
| Stage 1 | `1.0.0b20-179-gb8c198bd` (`stage1_flavour=dev`) |
| Stage 2 | `1.0.0b23.1-1-g839d6986` (`aura-1.0.0~b23.1-1.fc45`, `aurora,sep-handoff` active) |
| U-Boot / Platform | `uboot-aurora-2026.07-34.fc45.aarch64`, `aurora-secboot-0.1.13-23.fc45.noarch` |
| SEP / TPM devices | `/dev/sep-attest`, `/dev/sep-bio`, `/dev/sep-bio-rearm`, `/dev/sep-key`, `/dev/sep-pnon`; no `/dev/tpm*` |
| Boot security record | `policy=u-boot off, stage2 off, stage1 off`, `state=unverified`, `advisory=1`, `uefi_secure_boot=off` |
| Runtime hardening | `lockdown=[none]`, `sig_enforce=N`, `kexec_load_disabled=0`, `26` DMA + `1` identity IOMMU groups |

## Independent witnesses matched against `AURMBL01`

The 5-event sealed measured boot log (`dtb`, `kernel`, `prev-stage-0`, `stage1-info`, `secboot-policy`; slot flags `0x6`, locked) matched independent SHA-384 witnesses read directly from the Mac's installed kernel and U-Boot packages:

| Component | Source on Mac | Size (B) | SHA-384 | Verdict |
|---|---|---:|---|---|
| `dtb` | `/usr/lib/modules/7.3.0-88.fc45.aurora.aarch64/dtb/apple/t8122-j615.dtb` | 103,147 | `0ad43d67cde3b686472ba788bfe2110948d9855f47e7da49e5d67d1481e8faef9a6eca1f5fec817075183b15a9e8dbbc` | `6` (measured) |
| `kernel` (U-Boot) | `/usr/share/uboot/apple_m1/u-boot-nodtb.bin` | 868,536 | `2dc08ec8d4b5be31098f6d3e8a97015567debdbbea2e4fc5a879cbe722fccc01825ee07a9f07c56e069c8a6b36e71469` | `6` (measured) |
| `prev-stage-0` | Stage 1 handoff record | — | `b6fe4ea2c8e8b74f2082ade1c5f0bcb42a0f537fda32e945e44badd3518f473f5bcb9236aa6fa8c61f0eb8318ad85d6e` | `5` (unsigned) |
| `stage1-info` | Booted Stage 1 LocalPolicy COIH | — | `c04a0ecb674f8e6c52c766ee66d6eaf5981913fece9fe20d908526a620afb8991fb3de975094bd0fafb4b90f7c5e4aa1` | `6` (measured) |
| `secboot-policy` | Stage 2 policy string | — | `571ad683ab897ef2f88688a80066a093418c003c57e222ec76a226f5149d40a0cbfd7fac38bb0ed6ecf20ca0dcc8b2a7` | `6` (measured) |

## Live remote challenge and negative controls

The buildbox generated fresh 32-byte and 16-byte random nonces, streamed `aurora-platform@66623cc` `attestation/aurora-attest-collect` (`dc58ce944a30f47d...`) over SSH stdin, and verified both quotes against the pinned 17 December J615 hardware DAK (continuity check across reboots and OS upgrades):

| Challenge | Elapsed | Chip / `AONSecurity` | DAK ECDSA | LocalPolicy TBPM | Sealed log & slot lock | `sep-csr/1` lab CoRIM | Negative controls refused |
|---|---:|---|---|---|---|---|---|
| Fresh 32 B | 1.114 s | `0x8122` / `0x2f` | 4/4 PASS | Match | Match (`0x6`, locked) | PASS (`release_authorized=false`) | Wrong nonce, wrong DTB, wrong U-Boot, 1-bit outer sig, 1-bit MBL framing, 5/5 component SHA-384 flips |
| Fresh 16 B | 1.089 s | `0x8122` / `0x2f` | 4/4 PASS | Match | Match (`0x6`, locked) | PASS (`release_authorized=false`) | Wrong nonce, wrong DTB, wrong U-Boot, 1-bit outer sig, 1-bit MBL framing, 5/5 component SHA-384 flips |

## Paired 8-stage enforcing Secure Boot + live remote SEP attestation (`v1.0.0b23-15-gc106f72f`)

Running the full 8-stage enforcing Secure Boot matrix from live `/boot/efi/aura/stage2.bin` (`cecdc60d...`, owner test keys, `release_authorized=false`; `e2-unsigned`, `e3-stranger`, `e4-tampered-uki`, and `e5-tampered-stage2` all physically refused and self-reverted in `50-51 s`):

| Trial | Enforcing state | Live remote SEP attestation (`32 B` / `16 B`) | Cross-boot negative control |
|---|---|---|---|
| `e1-signed` (`boot_id=4fe900c5...`) | `SecureBoot=1`, `SetupMode=0`, `lockdown=integrity`, `sig_enforce=Y`, `kexec_load_disabled=1`, `26` DMA + `1` identity IOMMU groups, signed addon applied, unsigned/stranger rejected, 7/7 runtime refusals + signed `dummy.ko` PASS | **4/4 DAK ECDSA ACCEPT** (`1.497 s` / `1.078 s`), exact `t8122-j615.dtb` (`0ad43d67...`) + seeded enforcing U-Boot (`062c3d0e...`) SHA-384 witness match, `secboot-policy` enforcing (`7e121acd...`), `prev-stage-0` verdict `6`, lab `sep-csr/1` CoRIM PASS | Saved advisory boot **REJECTED** (`witness SHA-384 mismatch for kernel`) |
| `e5c-tamperctl` (`boot_id=a87baaff...`) | `SecureBoot=1`, `SetupMode=0`, `lockdown=integrity`, `sig_enforce=Y`, `kexec_load_disabled=1`, 7/7 runtime refusals PASS | **4/4 DAK ECDSA PASS on own pins** (`dtb` `a2a306c3...`, `1.260 s` / `1.017 s`) | **EXPLICITLY REJECTED against `e1-signed` golden enforcing CoRIM** (`REJECTED: witness SHA-384 mismatch for dtb`, both `32 B` and `16 B`) |
| `final-prod` (`boot_id=bfcc0aba...`) | Saved `aura/stage2.bin` (`cecdc60d...`) and `BOOTAA64.EFI` (`24320d31...`) byte-exact restored, `marker=none`, `trial=none`, `SELinux=Enforcing`, `0` failed units | — | — |

## Honest limits

- `kernel` in the Stage 2 `AURMBL01` log measures U-Boot, not the Linux kernel/initramfs/cmdline; the saved boot runs in advisory mode with UEFI Secure Boot and lockdown off.
- Key continuity is anchored to the lab-pinned J615 DAK (no Apple `dcrt` chain against an adversarial owner).
- No resident EL2 `TPM_GUEST` (`/dev/tpm0`), no P3 DMA isolation proof, and no production release-signed CoRIM.
- Lab receipts: `traces/boot/20261225-eac-saved-attest/j615-saved-attest.json` and `traces/boot/20261225-eac-enforce-j615/` (`SHA256SUMS` verified).
