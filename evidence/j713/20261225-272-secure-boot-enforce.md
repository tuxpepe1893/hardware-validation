# J713 (Apple MacBook Air (13-inch, M4, 2025), T8132) — 27.2 Secure Boot Enforce Chain Verification

- **Date:** 2026-12-25 (AEDT)
- **Board:** `j713` (Apple MacBook Air (13-inch, M4, 2025), T8132)
- **Kernel:** `7.3.0-89.fc45.aurora.aarch64` (`97e6863748ac`)
- **Bootloader:** Stage 1 `1.0.0b20-179-gb8c198bd` (unchanged); production Stage 2 `1.0.0b23.2-1-g831207e2` (`m1n1/boot-ctxr.bin` `3c491419e1bf68ec`); trial Stage 2 head built from Aura `v1.0.0b23.3` (`c106f72ff012`, `1.0.0b23-15-gc106f72f`) with `ESP_STAGE2=1 CHAINLOADING=1 SECBOOT=enforce SECBOOT_FLAVOUR=secure` (`aacd92b9f392647f`) composed onto the live J713 DTB and the Mac's installed `uboot-aurora 2026.07-34.fc45` (`/usr/lib/asahi-boot/u-boot-nodtb.bin` `6844e40384a7f478`) seeded with disposable owner TEST PK/KEK/db keys via `aurora-secboot` (`aurora-platform` `main` `66623cc`).
- **Method:** Guarded `aura-try` one-shot trials (production Stage 1, LocalPolicy, and `m1n1/boot-ctxr.bin` untouched). Each negative trial self-reverts to production Stage 2 when refused; `BOOTAA64.EFI` (saved shim `24320d316702ae9a`) and `/boot/efi/aura-try` restored after every trial, and all disposable test keys and trial files removed before the final plain reboot.

## Summary Matrix

| Trial | Image / UKI | Outcome | Boot time / `boot_id` | Key observations |
|---|---|---|---|---|
| `prod-control` | Production Stage 2 `1.0.0b23.2` + shim/GRUB | Baseline | `2258e3fa` | `SecureBoot=0`, `SetupMode=1`, `lockdown=[none]`, `NEG module-unsigned ALLOWED` |
| `e1-signed` | `j713-enforce.bin` (`03ce0d0b`) + `uki-signed.efi` (`257c6fef`) + 3 cmdline addons | **PASS (ON TRIAL)** | `31 s` / `8f875732` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `lockdown=UEFI Secure Boot`, `aurora.vendorfw=sha256:17fc7fe1...` bound, `16` DMA + `1` identity (MTP) IOMMU groups, signed addon applied (`verified`), unsigned & stranger addons excluded (`bad-signature`), **7/7 runtime refusals PASS**, signed `dummy.ko` control loads |
| `e2-unsigned` | `j713-enforce.bin` + `uki-unsigned.efi` (`2f01c2f3`) | **PASS (REFUSED)** | `51 s` / `1d44505c` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e3-stranger` | `j713-enforce.bin` + `uki-stranger.efi` (`62423072`) | **PASS (REFUSED)** | `51 s` / `003baee0` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e4-tampered-uki` | `j713-enforce.bin` + `uki-tampered.efi` (`67c81c50`, `.cmdline` `lockdown=integrity` -> `lockdown=none`) | **PASS (REFUSED)** | `51 s` / `cc65b0b9` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5-tampered-stage2` | `j713-tamper.bin` (`22c82e61`, 1-byte flip `"model"` -> `"Model"` in J713 DTB strings under payload sig, valid outer trailer) + `uki-signed.efi` | **PASS (REFUSED)** | `51 s` / `5097c867` | Refused by enforcing Stage 2 payload verification; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5c-tamperctl` | `j713-tamperctl.bin` (`013f4557`, same 1-byte DTB flip re-signed) + `uki-signed.efi` | **PASS (ON TRIAL)** | `31 s` / `c8717a19` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, **7/7 runtime refusals PASS** — proves `e5` refusal was signature verification, not DTB corruption |
| `final-prod` | Plain reboot after restore & key/kit deletion | **PASS (RESTORED)** | `31 s` / `d2baa125` | `m1n1/boot-ctxr.bin` `3c491419e1bf68ec`, `BOOTAA64.EFI` `24320d316702ae9a`, `aura-try=none`, `SecureBoot=0`, `lockdown=[none]`, `Enforcing`, `failed=0` |

## Runtime Refusals Verified on `e1-signed` and `e5c-tamperctl`

- `NEG module-unsigned`: `REFUSED` (`insmod: ERROR: could not insert module ... unsigned.ko: Key was rejected by service`)
- `NEG module-tampered`: `REFUSED` (`insmod: ERROR: could not insert module ... tampered.ko: Bad message`)
- `POS module-signed`: `loaded (control)` (`dummy.ko`, unloaded cleanly)
- `NEG kexec_file_load`: `REFUSED` (`Operation not permitted`)
- `NEG kexec_load`: `REFUSED` (`Function not implemented`)
- `NEG lockdown-lift` (`echo none > /sys/kernel/security/lockdown`): `REFUSED` (`Operation not permitted`)
- `NEG devmem-read` (`dd if=/dev/mem`): `REFUSED` (`Operation not permitted`)
- `NEG kexec-reenable` (`sysctl -w kernel.kexec_load_disabled=0`): `REFUSED` (`Invalid argument`)
- Cmdline hardening: `lockdown=integrity`, `module.sig_enforce=1`, `sysctl.kernel.kexec_load_disabled=1`, `iommu.passthrough=0`, `aurora.vendorfw=sha256:17fc7fe1e6d52f6076b1a10d862aff42000e08c11cb79545e2fa99e0f55b7589`, `aurora.sbtest_addon_signed=1` present; `aurora.sbtest_addon_unsigned=1`, `aurora.sbtest_addon_stranger=1`, and all rescue words absent.

## Notes

- `uboot-aurora 2026.07-34.fc45` populates `/sys/firmware/aurora/boot_security/uefi_secure_boot=enforcing` and `policy=u-boot enforce, stage2 enforce, stage1 off`, with `measurements` recording `verified` for the signed UKI + signed addon and `bad-signature` for the unsigned and stranger-signed addons.
- Production default remains dev Stage 1 (no LocalPolicy/Stage 1 enrolment change); full shipping enablement (enforcing Stage 1 enrolment, release keys, installer option, read-only root) remains tracked in `aurora-platform#57`.
