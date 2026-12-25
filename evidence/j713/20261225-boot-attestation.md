# J713 saved-default & paired enforcing boot attestation on 25 December 2026

**Partial.** Live remote SEP attestation passed on both the **saved production default** (`7.3.0-89.fc45.aurora.aarch64` + Aura `1.0.0b23.2-1-g831207e2`) and on the **paired enforcing Secure Boot trials** (`v1.0.0b23-15-gc106f72f` + `7.3.0-89.fc45.aurora.aarch64`, paired with the same-day `j713` 8-stage `secure-boot` `working` matrix). Status remains `partial` because the saved production default still boots in advisory mode (`policy=u-boot off, stage2 off, stage1 off`, `lockdown=[none]`, `sig_enforce=N`, `kexec_load_disabled=0`, no `/dev/tpm0`), without Apple `dcrt` key provenance or release-signed CoRIM admission. See [tracking issue #57](https://github.com/aurora-silicon/aurora-platform/issues/57).

## Saved-default boot environment

Collected read-only on `boot_id=d2baa125-2196-4fef-9505-67cce1841e81` with zero writes to the Mac and zero reboots. Both pre- and post-collection invariant checks confirmed `SELinux=Enforcing`, `0` failed systemd units, empty `next_entry`, and `/boot/efi/aura-try` absent.

| Property | Observed value |
|---|---|
| Kernel | `7.3.0-89.fc45.aurora.aarch64` (`97e6863748ac`) |
| Stage 1 | `1.0.0b20-179-gb8c198bd` (`stage1_flavour=dev`) |
| Stage 2 | `1.0.0b23.2-1-g831207e2` (`aura-1.0.0~b23.2-1.fc45`, `aurora,sep-handoff` active) |
| U-Boot / Platform | `uboot-aurora-2026.07-34.fc45.aarch64`, `aurora-platform-44-95.fc45.noarch` |
| SEP / TPM devices | `/dev/sep-attest`, `/dev/sep-bio`, `/dev/sep-bio-rearm`, `/dev/sep-key`, `/dev/sep-pnon`; no `/dev/tpm*` |
| Boot security record | `policy=u-boot off, stage2 off, stage1 off`, `state=unverified`, `advisory=1`, `uefi_secure_boot=off` |
| Runtime hardening | `lockdown=[none]`, `sig_enforce=N`, `kexec_load_disabled=0`, `27` DMA IOMMU groups |

## Independent witnesses matched against `AURMBL01`

The 5-event sealed measured boot log (`dtb`, `kernel`, `prev-stage-0`, `stage1-info`, `secboot-policy`; slot flags `0x6`, locked) matched independent SHA-384 witnesses read directly from the Mac's installed kernel and U-Boot packages:

| Component | Source on Mac | Size (B) | SHA-384 | Verdict |
|---|---|---:|---|---|
| `dtb` | `/usr/lib/modules/7.3.0-89.fc45.aurora.aarch64/dtb/apple/t8132-j713.dtb` | 125,603 | `4ff2ae040ef673e485ff33e1c9e45fcec0b7d4a14ea03858360733f891099eabaf2b4520b571528c80911fe3cc4cde87` | `6` (measured) |
| `kernel` (U-Boot) | `/usr/share/uboot/apple_m1/u-boot-nodtb.bin` | 868,536 | `2dc08ec8d4b5be31098f6d3e8a97015567debdbbea2e4fc5a879cbe722fccc01825ee07a9f07c56e069c8a6b36e71469` | `6` (measured) |
| `prev-stage-0` | Stage 1 handoff record | — | `eb39aa34aff4619af98bdd4ff0c88ddf107b317086547a0825c92d610aaa23ee6cb02c6e7a643ddd1fa28f83ef835330` | `5` (unsigned) |
| `stage1-info` | Booted Stage 1 LocalPolicy COIH | — | `8f69840b85c38420a5ef56639c04e209531f7aaa3199b0b0dcc7870b69cb2ce3c158749867c70ee72688d45bf70c56e2` | `6` (measured) |
| `secboot-policy` | Stage 2 policy string | — | `571ad683ab897ef2f88688a80066a093418c003c57e222ec76a226f5149d40a0cbfd7fac38bb0ed6ecf20ca0dcc8b2a7` | `6` (measured) |

## Live remote challenge and negative controls

The buildbox generated fresh 32-byte and 16-byte random nonces, streamed `aurora-platform@66623cc` `attestation/aurora-attest-collect` (`dc58ce944a30f47d...`) over SSH stdin, and verified both quotes against the pinned 17 December J713 hardware DAK (continuity check across reboots and OS upgrades):

| Challenge | Elapsed | Chip / `AONSecurity` | DAK ECDSA | LocalPolicy TBPM | Sealed log & slot lock | `sep-csr/1` lab CoRIM | Negative controls refused |
|---|---:|---|---|---|---|---|---|
| Fresh 32 B | 1.245 s | `0x8132` / `0x800002f` | 4/4 PASS | Match | Match (`0x6`, locked) | PASS (`release_authorized=false`) | Wrong nonce, wrong DTB, wrong U-Boot, 1-bit outer sig, 1-bit MBL framing, 5/5 component SHA-384 flips |
| Fresh 16 B | 1.086 s | `0x8132` / `0x800002f` | 4/4 PASS | Match | Match (`0x6`, locked) | PASS (`release_authorized=false`) | Wrong nonce, wrong DTB, wrong U-Boot, 1-bit outer sig, 1-bit MBL framing, 5/5 component SHA-384 flips |

## Paired enforcing Secure Boot + live remote SEP attestation (`v1.0.0b23-15-gc106f72f`)

Paired with the same-day `j713` 8-stage enforcing Secure Boot pass (`e2-unsigned`, `e3-stranger`, `e4-tampered-uki`, and `e5-tampered-stage2` all physically refused and self-reverted), Stage 2 enforcing (`e1-signed`) and re-signed 1-bit `apple,j713` DTB tamper-control (`e5c-tamperctl`) images were built from `j713`'s live `/boot/efi/aura/stage2.bin` (`e245739f...`, carrying installed `7.3.0-89` `t8132-j713.dtb` and `868,536 B` `uboot-aurora-2026.07-34`) and booted via `aura-try` (`owner` test keys, `release_authorized=false`):

| Trial | Enforcing state | Live remote SEP attestation (`32 B` / `16 B`) | Cross-boot negative control |
|---|---|---|---|
| `e1-signed` (`boot_id=5e7f3ffa...`) | `SecureBoot=1`, `SetupMode=0`, `lockdown=integrity`, `sig_enforce=Y`, `kexec_load_disabled=1`, `27` DMA IOMMU groups, signed addon applied, unsigned/stranger addons rejected, 7/7 runtime refusals + signed `dummy.ko` PASS | **4/4 DAK ECDSA ACCEPT** (`1.302 s` / `1.123 s`), exact `t8132-j713.dtb` (`4ff2ae04...`) + seeded enforcing U-Boot (`062c3d0e...`) SHA-384 witness match, `secboot-policy` enforcing (`7e121acd...`), `prev-stage-0` verdict `6`, lab `sep-csr/1` CoRIM PASS | Saved advisory boot **REJECTED** (`witness SHA-384 mismatch for kernel`) |
| `e5c-tamperctl` (`boot_id=6e552932...`) | `SecureBoot=1`, `SetupMode=0`, `lockdown=integrity`, `sig_enforce=Y`, `kexec_load_disabled=1`, 7/7 runtime refusals PASS | **4/4 DAK ECDSA PASS on own pins** (`dtb` `c6fc454c...`, `1.308 s` / `1.080 s`) | **EXPLICITLY REJECTED against `e1-signed` golden enforcing CoRIM** (`REJECTED: witness SHA-384 mismatch for dtb`, both `32 B` and `16 B`) |
| `final-prod` (`boot_id=6ce5a3f0...`) | Saved `aura/stage2.bin` (`e245739f...`) and `BOOTAA64.EFI` (`24320d31...`) byte-exact restored, `marker=none`, `trial=none`, `SELinux=Enforcing`, `0` failed units | — | — |

## Honest limits

- `kernel` in the Stage 2 `AURMBL01` log measures U-Boot, not the Linux kernel/initramfs/cmdline; the saved boot runs in advisory mode with UEFI Secure Boot and lockdown off.
- Key continuity is anchored to the lab-pinned J713 DAK (no Apple `dcrt` chain against an adversarial owner).
- No resident EL2 `TPM_GUEST` (`/dev/tpm0`), no P3 DMA isolation proof, and no production release-signed CoRIM.
- Lab receipts: `traces/boot/20261225-eac-saved-attest/j713-saved-attest.json` and `traces/boot/20261225-eac-enforce-j713/` (`SHA256SUMS` verified).
