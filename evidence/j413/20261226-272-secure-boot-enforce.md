# J413 (MacBook Air 13-inch, M2, 2022, T8112) — 27.2 Secure Boot Enforce Chain Verification

- **Date:** 2026-12-26
- **Board:** `j413` (MacBook Air 13-inch, M2, 2022, `T8112`, 8 CPU / 10 GPU cores)
- **Kernel:** `7.3.0-12-aurora` (`1ce5def3908e`, Debian testing)
- **Bootloader:** Stage 1 `aura 1.0.0b23` (`dev` flavour, unchanged); production Stage 2 (`m1n1/boot.bin` `0c0fb9091c8c70bc`, `uboot-aurora 2026.07.aurora16-3`); trial Stage 2 head built from Aura `v1.0.0b23.3` (`c106f72ff012`) with `BUILDSTD=1 RELEASE=1 CHAINLOADING=1 ESP_STAGE2=1 SECBOOT=enforce SECBOOT_FLAVOUR=secure` composed onto the live J413 DTBs and U-Boot seeded with disposable owner TEST PK/KEK/db keys via `aurora-secboot` (`0.1.13-25`), carrying both inner payload signature (`aura_sig`) and outer image trailer (`AURSIGT1`, key id `8ee45408642abf05`, secver `1`).
- **Method:** Guarded `aura-try` one-shot trials (production Stage 1, LocalPolicy, and `m1n1/boot.bin` untouched). Each negative trial self-reverts to production Stage 2 when refused; `BOOTAA64.EFI` (`e6bd5614455797da`) restored and all disposable test keys, addons, and trial files removed before the final plain reboot.

## Summary Matrix

| Trial | Image / UKI | Outcome | `boot_id` | Key observations |
| --- | --- | --- | --- | --- |
| `prod-control` | Production Stage 2 + GRUB (`e6bd5614`) | Baseline | `4f0af2bd` | `SecureBoot=0`, `SetupMode=1`, `lockdown=[none]`, `policy=u-boot off, stage2 off, stage1 off` |
| `e1-signed` | `j413-enforce.bin` (`e886c3a1`) + `uki-signed.efi` + 3 cmdline addons | **PASS (ON TRIAL)** | `a0ffd274` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `policy=u-boot enforce, stage2 enforce, stage1 off`, `lockdown=UEFI Secure Boot`, `stage2 enforce payloads verified 05828c6b`, `aurora.vendorfw=sha256:8b513c63...` bound, signed addon applied (`aurora.sbtest_addon_signed=1`, `verified`), unsigned & stranger addons excluded (`bad-signature`), **7/7 runtime refusals PASS**, signed `dummy.ko` control loads |
| `e2-unsigned` | `j413-enforce.bin` + `uki-unsigned.efi` | **PASS (REFUSED)** | `581f213d` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`0c0fb909`, `SecureBoot=0`) |
| `e3-stranger` | `j413-enforce.bin` + `uki-stranger.efi` | **PASS (REFUSED)** | `8906b792` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`0c0fb909`, `SecureBoot=0`) |
| `e4-tampered-uki` | `j413-enforce.bin` + `uki-tampered.efi` (`.cmdline` `lockdown=integrity` -> `lockdown=none`) | **PASS (REFUSED)** | `4bbb1207` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`0c0fb909`, `SecureBoot=0`, `lockdown=[none]`) |
| `e5-tampered-stage2` | `j413-tamper.bin` (`d5ac153c`, 1-byte flip `"model"` -> `"Model"` in first DTB under payload sig, valid outer trailer) + `uki-signed.efi` | **PASS (REFUSED)** | `98501a02` | Refused by enforcing Stage 2 payload verification; self-fell-back to production Stage 2 (`0c0fb909`, `SecureBoot=0`) |
| `e5c-tamperctl` | `j413-tamperctl.bin` (`a46c348c`, same 1-byte DTB flip re-signed) + `uki-signed.efi` | **PASS (ON TRIAL)** | `5fb329bf` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `stage2 enforce payloads verified 4beef985`, **7/7 runtime refusals PASS** — proves `e5` refusal was signature verification, not DTB corruption |
| `final-prod` | Plain reboot after restore & key/kit deletion | **PASS (RESTORED)** | `0b9bf16e` | `m1n1/boot.bin` `0c0fb9091c8c70bc`, `BOOTAA64.EFI` `e6bd5614455797da`, `aura-try` absent, `SecureBoot=0`, `lockdown=[none]`, `failed=0` |

## Runtime Refusals Verified on `e1-signed` and `e5c-tamperctl`

- `NEG module-unsigned`: `REFUSED` (`insmod: ERROR: could not insert module ... dummy-unsigned.ko: Key was rejected by service`)
- `NEG module-tampered`: `REFUSED` (`insmod: ERROR: could not insert module ... dummy-tampered.ko: Key was rejected by service`)
- `POS module-signed`: `LOADED OK` (`dummy.ko`, unloaded cleanly)
- `NEG lockdown-lift` (`echo none > /sys/kernel/security/lockdown`): `REFUSED` (`Operation not permitted`)
- `NEG devmem-read` (`dd if=/dev/mem`): `REFUSED` (`Operation not permitted`)
- `NEG kexec-reenable` (`sysctl -w kernel.kexec_load_disabled=0`): `REFUSED` (`Invalid argument`)
- `NEG kexec_load` (syscall 104): `REFUSED` (`Function not implemented`)
- `NEG kexec_file_load` (syscall 294): `REFUSED` (`Operation not permitted`)
- DMA audit (`aurora-dma-audit`): 23/24 DMA IOMMU groups active, plus the expected single `mtp-live-v1` boot-keyboard handoff identity group.

## Notes

- Production default remains dev Stage 1 (no LocalPolicy/Stage 1 enrolment change); full shipping enablement (enforcing Stage 1 enrolment, release keys, installer option, read-only root) remains tracked in `aurora-platform#57`.
