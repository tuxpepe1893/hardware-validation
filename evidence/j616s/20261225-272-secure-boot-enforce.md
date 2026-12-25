# J616s (M4 Pro) 8-Stage Enforcing Secure Boot + Paired Live Remote SEP Attestation (25 December 2026)

**`secure-boot`: working.** Full 8-stage enforcing Secure Boot chain plus all 4 negative refusal trials, re-signed board-DTB tamper control (`e5c-tamperctl`), 7/7 runtime refusals + signed `dummy.ko` control, and **paired live remote SEP attestation** (`4/4` DAK ECDSA ACCEPT on `e1-signed`, explicit cross-boot REJECT on `e5c-tamperctl` and saved advisory boot) passed on `j616s` (`7.3.0-89.fc45.aurora.aarch64` + Aura `v1.0.0b23-15-gc106f72f` enforcing Stage 2 + owner test keys). Clean plain-reboot restoration to saved production default verified (`boot-ctxr.bin` and `BOOTAA64.EFI` SHA-256 unchanged, `marker=none`, `trial=none`, `SELinux=Enforcing`, `failed=0`, `testdir=GONE`, `guard=off`).

## Enforcing boot (`e1-signed`, `boot_id=89a4dc7c`)

- **UEFI Secure Boot & lockdown:** `SecureBoot=1`, `SetupMode=0`, `AuditMode=0`, `DeployedMode=0`, `lockdown=none [integrity] confidentiality`, `record.policy=u-boot enforce, stage2 enforce, stage1 off`, `record.uefi_secure_boot=enforcing`, `SELinux=Enforcing`, `failed=0`.
- **Hardened UKI & addons:** `module.sig_enforce=1` (`sig_enforce=Y`), `sysctl.kernel.kexec_load_disabled=1` (`kexec_load_disabled=1`), `iommu.passthrough=0` (`32` DMA IOMMU groups), `aurora.vendorfw=sha256:710c8bd9...`; signed addon applied, unsigned and stranger-signed addons rejected by enforcing U-Boot (`bad-signature`).
- **Runtime refusals (7/7 + control):** `module-unsigned` REFUSED (`Key was rejected by service`), `module-tampered` REFUSED (`Bad message`), `module-signed` (`dummy.ko`) LOADED, `kexec_file_load` REFUSED (`Operation not permitted`), `kexec_load` REFUSED (`Function not implemented`), `lockdown-lift` REFUSED (`Operation not permitted`), `devmem-read` REFUSED (`Operation not permitted`), `kexec-reenable` REFUSED (`Invalid argument`).
- **Live remote SEP attestation on `e1-signed`:** Fresh buildbox 32 B (`1.225 s`) and 16 B (`1.018 s`) challenges via `aurora-platform@66623cc` `aurora-attest-collect --sep-csr` -> **4/4 DAK ECDSA ACCEPT** (`0x6040`, `AONSecurity=0x800002f`), hardware DAK continuity matched against 17 Dec lab pin, exact `t6040-j616s.dtb` (`ec09dce7…`) and seeded enforcing U-Boot (`062c3d0e…`) SHA-384 witness match, `secboot-policy` enforcing (`7e121acd…`), `prev-stage-0` verdict `6`, `sep-csr/1` lab CoRIM PASS (`release_authorized=false`), saved-default advisory boot **REJECTED** (`witness SHA-384 mismatch for kernel`).

## Negative refusal & tamper-control matrix

| Trial | Modification | Outcome |
|---|---|---|
| `e2-unsigned` | Unsigned UKI | **REFUSED & SELF-REVERTED** (52 s -> production Stage 2) |
| `e3-stranger` | Stranger-signed UKI | **REFUSED & SELF-REVERTED** (51 s -> production Stage 2) |
| `e4-tampered-uki` | 1-bit `.cmdline` tamper in signed UKI | **REFUSED & SELF-REVERTED** (51 s -> production Stage 2) |
| `e5-tampered-stage2` | Unsigned 1-bit `apple,j616s` DTB flip in Stage 2 | **REFUSED & SELF-REVERTED** (50 s -> production Stage 2) |
| `e5c-tamperctl` | Re-signed 1-bit `apple,j616s` DTB flip in Stage 2 + signed UKI | **BOOTED ENFORCING** (31 s, `SecureBoot=1`, `lockdown=integrity`, 7/7 refusals PASS); live remote SEP quote (`1.217 s` / `1.002 s`) **EXPLICITLY REJECTED against `e1-signed` golden enforcing CoRIM** (`REJECTED: witness SHA-384 mismatch for prev-stage-0`, both 32 B and 16 B) |
| `final-prod` | Plain reboot after cleanup | **RESTORED & VERIFIED** (`boot-ctxr.bin` `93fda0a2…` + `BOOTAA64.EFI` `24320d31…` unchanged, `marker=none`, `trial=none`, `SELinux=Enforcing`, `failed=0`, `testdir=GONE`, `guard=off`) |

## Honest limits

- Enforcing proof uses guarded `aura-try` with owner test keys (`release_authorized=false`); saved production default stays advisory until opt-in enrollment and Ryan's production Stage 1 / CoRIM key ceremony (`aurora-platform#57`).
- No Apple `dcrt` key attestation, no resident `/dev/tpm0`, and P3 DMA isolation remains unproven.
- Lab evidence: `traces/boot/20261225-eac-enforce-j616s/`.
