# J873s (Mac mini, M5 Pro, 2026, T6050) — 27.2 Secure Boot Enforce Chain Verification

- **Date:** 2026-12-27
- **Board:** `j873s` (Mac mini, M5 Pro, 2026, `Mac17,16`, `T6050`, 18 CPU / 20 GPU cores)
- **Kernel:** `7.4.0-j873s-audio-usb+` (`31bdeb4573cd`, Debian Testing)
- **Bootloader:** Stage 1 `aura 1.0.0b23` (`dev` flavour, unchanged); production Stage 2 (`m1n1/boot-ctxr.bin` `87390b47fc660e82`, U-Boot `0a3f6ab86666`); trial Stage 2 head built from Aura `v1.0.0b23-130-g41789925` (`41789925`, `aurora-silicon/aura#1099`) with `BUILDSTD=1 RELEASE=1 CHAINLOADING=1 ESP_STAGE2=1 SECBOOT=enforce SECBOOT_FLAVOUR=secure` composed onto the live J873s DTB and U-Boot seeded with disposable owner TEST PK/KEK/db keys via `aurora-secboot` (`0.1.13-25`), carrying both inner payload signature (`AURSIG01`) and outer image trailer (`AURSIGT1`, key id `4609f675c09b91d4`, secver `1`).
- **Method:** Guarded `aura-try` one-shot trials (production Stage 1, LocalPolicy, and `m1n1/boot-ctxr.bin` untouched). Each negative trial self-reverts to production Stage 2 when refused; `BOOTAA64.EFI` (`e6bd5614455797da`) restored and all disposable test keys, addons, and trial files removed before the final plain reboot.

## Summary Matrix

| Trial | Image / UKI | Outcome | `boot_id` | Key observations |
| --- | --- | --- | --- | --- |
| `prod-control` | Production Stage 2 + GRUB (`e6bd5614`) | Baseline | `cc032142` | `SecureBoot=0`, `SetupMode=1`, `lockdown=[none]`, `policy=u-boot off, stage2 off, stage1 off` |
| `e1-signed` | `j873s-enforce.bin` (`3bf2c798`) + `uki-signed.efi` (`33154202`) + 3 cmdline addons | **PASS (ON TRIAL)** | `eb51b3f0` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `policy=u-boot enforce, stage2 enforce, stage1 off`, `lockdown=UEFI Secure Boot`, `stage2 enforce payloads verified d8c94412`, `aurora.vendorfw=sha256:2d29fa6f...` bound, signed addon applied (`aurora.sbtest_addon_signed=1`, `verified`), unsigned & stranger addons excluded (`bad-signature`), **7/7 runtime refusals PASS**, signed `dummy.ko` control loads, `aurora-dma-audit` PASS (`36/36 DMA`, `findings: none`), `failed=0` |
| `e2-unsigned` | `j873s-enforce.bin` + `uki-unsigned.efi` (`16a81637`) | **PASS (REFUSED)** | `0805b0ba` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`87390b47`, `SecureBoot=0`, `policy=u-boot off, stage2 off, stage1 off`) |
| `e3-stranger` | `j873s-enforce.bin` + `uki-stranger.efi` (`67c8185a`) | **PASS (REFUSED)** | `7be0c355` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`87390b47`, `SecureBoot=0`) |
| `e4-tampered-uki` | `j873s-enforce.bin` + `uki-tampered.efi` (`82df8719`, `.cmdline` `lockdown=integrity` -> `lockdown=none`) | **PASS (REFUSED)** | `7071515e` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`87390b47`, `SecureBoot=0`, `lockdown=[none]`) |
| `e5-tampered-stage2` | `j873s-tamper.bin` (`8af1bc83`, 1-byte flip `"model"` -> `"Model"` in DTB under inner payload sig, valid outer trailer) + `uki-signed.efi` | **PASS (REFUSED)** | `54a3206f` | Refused by enforcing Stage 2 payload verification; self-fell-back to production Stage 2 (`87390b47`, `SecureBoot=0`) |
| `e5c-tamperctl` | `j873s-tamperctl.bin` (`fc8c5f95`, same 1-byte DTB flip re-signed) + `uki-signed.efi` | **PASS (ON TRIAL)** | `5a3995d0` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `stage2 enforce payloads verified 061b0050`, **7/7 runtime refusals PASS** + signed `dummy.ko` loads — proves `e5` refusal was signature verification, not DTB corruption |
| `final-prod` | Plain reboot after restore & key/kit deletion | **PASS (RESTORED)** | `d75f1db3` | `m1n1/boot-ctxr.bin` `87390b47fc660e82`, `BOOTAA64.EFI` `e6bd5614455797da`, `aura-try` absent, `SecureBoot=0`, `lockdown=[none]`, `failed=0` |

## Runtime Refusals Verified on `e1-signed` and `e5c-tamperctl`

- `NEG module-unsigned`: `REFUSED` (`insmod: ERROR: could not insert module ... dummy-unsigned.ko: Key was rejected by service`)
- `NEG module-tampered`: `REFUSED` (`insmod: ERROR: could not insert module ... dummy-tampered.ko: Key was rejected by service`)
- `POS module-signed`: `LOADED OK` (`dummy.ko`, unloaded cleanly)
- `NEG lockdown-lift` (`echo none > /sys/kernel/security/lockdown`): `REFUSED` (`I/O error` / `EPERM`)
- `NEG devmem-read` (`dd if=/dev/mem`): `REFUSED` (`Operation not permitted`)
- `NEG kexec-reenable` (`sysctl -w kernel.kexec_load_disabled=0`): `REFUSED` (`Invalid argument`)
- `NEG kexec_load` (syscall 104): `REFUSED` (`Function not implemented`)
- `NEG kexec_file_load` (syscall 294): `REFUSED` (`Operation not permitted`)
- DMA audit (`aurora-dma-audit`): `verdict: PASS`, `37` IOMMU controllers, `36/36` DMA IOMMU groups active, `5` PCI endpoints, `findings: none`.

## Notes

- Production default remains dev Stage 1 (no LocalPolicy/Stage 1 enrolment change); full shipping enablement (enforcing Stage 1 enrolment, release keys, installer option, read-only root) remains tracked in `aurora-platform#57`.
