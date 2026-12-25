# J473 (Apple Mac mini (M2, 2023), T8112) — 27.2 Secure Boot Enforce Chain Verification

- **Date:** 2026-12-25 (AEDT)
- **Board:** `j473` (Apple Mac mini (M2, 2023), T8112)
- **Kernel:** `7.3.0-86.fc45.aurora.aarch64` (`461837dc6091`)
- **Bootloader:** Stage 1 `1.0.0b20-179-gb8c198bd` (unchanged); production Stage 2 `1.0.0b23.1-1-g839d6986` (`m1n1/boot.bin` `8df9f2ac7e5c12f4`, `uboot-aurora 2026.07-34.fc45`); trial Stage 2 head built from Aura `v1.0.0b23.3` (`c106f72ff012`, `1.0.0b23-15-gc106f72f`) with `ESP_STAGE2=1 CHAINLOADING=1 SECBOOT=enforce SECBOOT_FLAVOUR=secure` (`aacd92b9f392647f`) composed onto the live J473 DTBs and U-Boot seeded with disposable owner TEST PK/KEK/db keys via `aurora-secboot` (`aurora-platform` `main` `66623cc`).
- **Method:** Guarded `aura-try` one-shot trials (production Stage 1, LocalPolicy, and `m1n1/boot.bin` untouched). Each negative trial self-reverts to production Stage 2 when refused; `BOOTAA64.EFI` (saved shim `24320d316702ae9a`) and `/boot/efi/aura-try` restored after every trial, and all disposable test keys and trial files removed before the final plain reboot.

## Summary Matrix

| Trial | Image / UKI | Outcome | Boot time / `boot_id` | Key observations |
|---|---|---|---|---|
| `prod-control` | Production Stage 2 `1.0.0b23.1` + shim/GRUB | Baseline | `ee3c1c57` | `SecureBoot=0`, `SetupMode=1`, `lockdown=[none]`, `NEG module-unsigned ALLOWED` |
| `e1-signed` | `j473-enforce.bin` (`0c29876a`) + `uki-signed.efi` (`4900bfee`) + 3 cmdline addons | **PASS (ON TRIAL)** | `32 s` / `91c9b1c7` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `lockdown=UEFI Secure Boot`, `aurora.vendorfw=sha256:06fdd602...` bound, `25/25` DMA IOMMU groups, signed addon applied (`verified`), unsigned & stranger addons excluded (`bad-signature`), **7/7 runtime refusals PASS**, signed `dummy.ko` control loads |
| `e2-unsigned` | `j473-enforce.bin` + `uki-unsigned.efi` (`f2b48988`) | **PASS (REFUSED)** | `50 s` / `c2ef6219` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e3-stranger` | `j473-enforce.bin` + `uki-stranger.efi` (`050eda10`) | **PASS (REFUSED)** | `54 s` / `25d8d351` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e4-tampered-uki` | `j473-enforce.bin` + `uki-tampered.efi` (`ea92969d`, `.cmdline` `lockdown=integrity` -> `lockdown=none`) | **PASS (REFUSED)** | `55 s` / `58f35ce6` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5-tampered-stage2` | `j473-tamper.bin` (`c6ac980a`, 1-byte flip `"model"` -> `"Model"` in first DTB strings under payload sig, valid outer trailer) + `uki-signed.efi` | **PASS (REFUSED)** | `50 s` / `a3c53f17` | Refused by enforcing Stage 2 payload verification; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5c-tamperctl` | `j473-tamperctl.bin` (`44dbdb58`, same 1-byte DTB flip re-signed) + `uki-signed.efi` | **PASS (ON TRIAL)** | `31 s` / `1cb9834c` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, **7/7 runtime refusals PASS** — proves `e5` refusal was signature verification, not DTB corruption |
| `final-prod` | Plain reboot after restore & key/kit deletion | **PASS (RESTORED)** | `33 s` / `cd0e958c` | `m1n1/boot.bin` `8df9f2ac7e5c12f4`, `BOOTAA64.EFI` `24320d316702ae9a`, `aura-try=none`, `SecureBoot=0`, `lockdown=[none]`, `Enforcing`, `failed=0` |

## Runtime Refusals Verified on `e1-signed` and `e5c-tamperctl`

- `NEG module-unsigned`: `REFUSED` (`insmod: ERROR: could not insert module ... unsigned.ko: Key was rejected by service`)
- `NEG module-tampered`: `REFUSED` (`insmod: ERROR: could not insert module ... tampered.ko: Bad message`)
- `POS module-signed`: `loaded (control)` (`dummy.ko`, unloaded cleanly)
- `NEG kexec_file_load`: `REFUSED` (`Operation not permitted`)
- `NEG kexec_load`: `REFUSED` (`Function not implemented`)
- `NEG lockdown-lift` (`echo none > /sys/kernel/security/lockdown`): `REFUSED` (`Operation not permitted`)
- `NEG devmem-read` (`dd if=/dev/mem`): `REFUSED` (`Operation not permitted`)
- `NEG kexec-reenable` (`sysctl -w kernel.kexec_load_disabled=0`): `REFUSED` (`Invalid argument`)
- Cmdline hardening: `lockdown=integrity`, `module.sig_enforce=1`, `sysctl.kernel.kexec_load_disabled=1`, `iommu.passthrough=0`, `aurora.vendorfw=sha256:06fdd602883c89b46f7db999722991ad22f00406837c93d2b774b4cfb7839ec3`, `aurora.sbtest_addon_signed=1` present; `aurora.sbtest_addon_unsigned=1`, `aurora.sbtest_addon_stranger=1`, and all rescue words absent.

## Notes

- `uboot-aurora 2026.07-34.fc45` populates `/sys/firmware/aurora/boot_security/uefi_secure_boot=enforcing` and `policy=u-boot enforce, stage2 enforce, stage1 off`, with `measurements` recording `verified` for the signed UKI + signed addon and `bad-signature` for the unsigned and stranger-signed addons.
- Production default remains dev Stage 1 (no LocalPolicy/Stage 1 enrolment change); full shipping enablement (enforcing Stage 1 enrolment, release keys, installer option, read-only root) remains tracked in `aurora-platform#57`.
