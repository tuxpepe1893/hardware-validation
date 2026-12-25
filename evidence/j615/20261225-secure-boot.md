# J615 8-stage enforcing Secure Boot matrix on 25 December 2026

**Working.** Full guarded 8-stage enforcing Secure Boot matrix (`e1-signed`, `e2-unsigned`, `e3-stranger`, `e4-tampered-uki`, `e5-tampered-stage2`, `e5c-tamperctl`, and byte-exact `final-prod` restore) passed on `j615` (MacBook Air 15-inch, M3, `0x8122`) running Aura `v1.0.0b23-15-gc106f72f` + Fedora 45 `7.3.0-88.fc45.aurora.aarch64` (`ad6dc4f4`) + `uboot-aurora-2026.07-34.fc45.aarch64` with owner test keys (`aura-try` one-shot trials from live `/boot/efi/aura/stage2.bin`).

## Trial matrix

| Trial | Outcome | Observed state |
|---|---|---|
| `e1-signed` (`boot_id=4fe900c5...`, `31 s`) | **PASS (enforcing)** | `SecureBoot=1`, `SetupMode=0`, `AuditMode=0`, `DeployedMode=0`, `lockdown=integrity`, `sig_enforce=Y`, `kexec_load_disabled=1`, `26` DMA + `1` identity IOMMU groups, `aurora.vendorfw=sha256:71e05e13...` bound, signed addon applied (`aurora.sbtest_addon_signed=1`), unsigned & stranger addons rejected, 7/7 runtime refusals (`module-unsigned`, `module-tampered`, `kexec_file_load`, `kexec_load`, `lockdown-lift`, `devmem-read`, `kexec-reenable`) + signed `dummy.ko` control PASS; live 4/4 DAK ECDSA remote SEP attestation ACCEPT (`1.497 s` / `1.078 s`) |
| `e2-unsigned` (`51 s`) | **PASS (refused)** | Unsigned UKI refused; self-reverted to saved production (`trial=none`, `SecureBoot=0`) |
| `e3-stranger` (`51 s`) | **PASS (refused)** | Stranger-signed UKI refused; self-reverted to saved production (`trial=none`, `SecureBoot=0`) |
| `e4-tampered-uki` (`50 s`) | **PASS (refused)** | Tampered UKI refused; self-reverted to saved production (`trial=none`, `SecureBoot=0`) |
| `e5-tampered-stage2` (`51 s`) | **PASS (refused)** | 1-bit `apple,j615` DTB tamper in Stage 2 refused; self-reverted to saved production (`trial=none`, `SecureBoot=0`) |
| `e5c-tamperctl` (`boot_id=a87baaff...`, `31 s`) | **PASS (enforcing control)** | Re-signed 1-bit `apple,j615` DTB tamper control booted enforcing (`SecureBoot=1`, `lockdown=integrity`, 7/7 runtime refusals PASS) and was explicitly **REJECTED** against `e1-signed` golden enforcing CoRIM (`dtb` SHA-384 mismatch, both `32 B` and `16 B`) |
| `final-prod` (`boot_id=bfcc0aba...`, `33 s`) | **PASS (restored)** | Saved `/boot/efi/aura/stage2.bin` (`cecdc60d...`) and `BOOTAA64.EFI` (`24320d31...`) verified byte-exact, `marker=none`, `trial=none`, `SELinux=Enforcing`, `0` failed units, test dir deleted, trial guard off |

## Honest limits

- Enforcing trials use owner test keys via `aura-try`; the saved production default remains advisory (`SecureBoot=0`, `lockdown=[none]`, `policy=off`) until opt-in user enrollment / release keys ship.
- Stage 1 remains `1.0.0b20-179-gb8c198bd` (`stage1_flavour=dev`, `stage1 off`).
- Lab receipt: `traces/boot/20261225-eac-enforce-j615/` (`SHA256SUMS` verified).
