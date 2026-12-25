# J316s (Apple MacBook Pro (16-inch, M1 Pro, 2021), T6000) — Secure Boot Enforce Chain Verification

- **Date:** 2026-12-25 (AEDT)
- **Board:** `j316s` (Apple MacBook Pro (16-inch, M1 Pro, 2021), T6000)
- **Kernel:** `7.3.0-89.fc45.aurora.aarch64` (`97e6863748ac`)
- **Bootloader:** Stage 1 `1.0.0b20-179-gb8c198bd` (unchanged); production Stage 2 `1.0.0b23.1-1-g839d6986` (`m1n1/boot.bin` `ed5469b17af31ae5`, `uboot-aurora 2026.07-34.fc45`); trial Stage 2 head built from Aura `v1.0.0b23.3` (`c106f72ff012`, `1.0.0b23-15-gc106f72f`) with `ESP_STAGE2=1 CHAINLOADING=1 SECBOOT=enforce SECBOOT_FLAVOUR=secure` (`aacd92b9f392647f`) composed onto the live J316s DTBs and U-Boot seeded with disposable owner TEST PK/KEK/db keys via `aurora-secboot` (`aurora-platform` `main` `66623cc`).
- **Method:** Guarded `aura-try` one-shot trials (production Stage 1, LocalPolicy, and `m1n1/boot.bin` untouched). Each negative trial self-reverts to production Stage 2 when refused; `BOOTAA64.EFI` (saved shim `24320d316702ae9a`) and `/boot/efi/aura-try` restored after every trial, and all disposable test keys and trial files removed before the final plain reboot.

## Summary Matrix

| Trial | Image / UKI | Outcome | Boot time / `boot_id` | Key observations |
|---|---|---|---|---|
| `prod-control` | Production Stage 2 `1.0.0b23.1` + shim/GRUB | Baseline | `86eb8769` | `SecureBoot=0`, `SetupMode=1`, `lockdown=[none]`, `NEG module-unsigned ALLOWED` |
| `e1-signed` | `j316s-enforce.bin` (`e3bf5cd7`) + `uki-signed.efi` (`4d47eb8a`) + 3 cmdline addons | **PASS (ON TRIAL)** | `51 s` / `3aa2a111` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `lockdown=UEFI Secure Boot`, `aurora.vendorfw=sha256:95165aff...` bound, `28/28` DMA IOMMU groups, signed addon applied (`verified`), unsigned & stranger addons excluded (`bad-signature`), **7/7 runtime refusals PASS**, signed `dummy.ko` control loads |
| `e2-unsigned` | `j316s-enforce.bin` + `uki-unsigned.efi` (`3ae3d2ef`) | **PASS (REFUSED)** | `66 s` / `ab1ee0a4` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e3-stranger` | `j316s-enforce.bin` + `uki-stranger.efi` (`5602ebfa`) | **PASS (REFUSED)** | `77 s` / `e2394dd0` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e4-tampered-uki` | `j316s-enforce.bin` + `uki-tampered.efi` (`ce4e96a5`, `.cmdline` `lockdown=integrity` -> `lockdown=none`) | **PASS (REFUSED)** | `77 s` / `d075a0c5` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5-tampered-stage2` | `j316s-tamper.bin` (`5142fd6d`, 1-byte flip `"model"` -> `"Model"` in first DTB strings under payload sig, valid outer trailer) + `uki-signed.efi` | **PASS (REFUSED)** | `54 s` / `7d15321d` | Refused by enforcing Stage 2 payload verification; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5c-tamperctl` | `j316s-tamperctl.bin` (`ba41a89c`, same 1-byte DTB flip re-signed) + `uki-signed.efi` | **PASS (ON TRIAL)** | `38 s` / `91f783af` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, **7/7 runtime refusals PASS** — proves `e5` refusal was signature verification, not DTB corruption |
| `final-prod` | Plain reboot after restore & key/kit deletion | **PASS (RESTORED)** | `648332ab` | `m1n1/boot.bin` `ed5469b17af31ae5`, `BOOTAA64.EFI` `24320d316702ae9a`, `aura-try=none`, `SecureBoot=0`, `lockdown=[none]`, `Enforcing`, `failed=0` |

## Runtime Refusals Verified on `e1-signed` and `e5c-tamperctl`

- `NEG module-unsigned`: `REFUSED` (`insmod: ERROR: could not insert module ... unsigned.ko: Key was rejected by service`)
- `NEG module-tampered`: `REFUSED` (`insmod: ERROR: could not insert module ... tampered.ko: Bad message`)
- `POS module-signed`: `loaded (control)` (`dummy.ko`, unloaded cleanly)
- `NEG kexec_file_load`: `REFUSED` (`Operation not permitted`)
- `NEG kexec_load`: `REFUSED` (`Function not implemented`)
- `NEG lockdown-lift` (`echo none > /sys/kernel/security/lockdown`): `REFUSED` (`Operation not permitted`)
- `NEG devmem-read` (`dd if=/dev/mem`): `REFUSED` (`Operation not permitted`)
- `NEG kexec-reenable` (`sysctl -w kernel.kexec_load_disabled=0`): `REFUSED` (`Invalid argument`)
- Cmdline hardening: `lockdown=integrity`, `module.sig_enforce=1`, `sysctl.kernel.kexec_load_disabled=1`, `iommu.passthrough=0`, `aurora.vendorfw=sha256:95165aff07db8f956d3004c9a8f1705937c90490416359e5f394f7e3db09bf7a`, `aurora.sbtest_addon_signed=1` present; `aurora.sbtest_addon_unsigned=1`, `aurora.sbtest_addon_stranger=1`, and all rescue words absent.

## Notes

- `uboot-aurora 2026.07-34.fc45` populates `/sys/firmware/aurora/boot_security/uefi_secure_boot=enforcing` and `policy=u-boot enforce, stage2 enforce, stage1 off`, with `measurements` recording `verified` for the signed UKI + signed addon and `bad-signature` for the unsigned and stranger-signed addons.
- Kept `partial` on the hardware validation board pending M1 attestation-verifier (`aaBlob`) policy decision (matching `j274` and `j313` in `hardware-validation#278`); full shipping enablement remains tracked in `aurora-platform#57`.
