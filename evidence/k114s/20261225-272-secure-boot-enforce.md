# K114s (Apple MacBook Pro (14-inch PROLED XDR, M5 Pro, 2026), T6050) — 27.2 Secure Boot Enforce Chain & Paired SEP Attestation Verification

- **Date:** 2026-12-25 (AEDT)
- **Board:** `k114s` (Apple MacBook Pro (14-inch PROLED XDR, M5 Pro, 2026), T6050)
- **Kernel:** Ubuntu `7.3.0-10-aurora`
- **Bootloader:** Stage 1 `1.0.0b23` (unchanged); production Stage 2 `1.0.0b23.2` (`m1n1/boot-ctxr.bin` `8a3bb7ea3ff4af35`, U-Boot `2026.07-aurora-src.20261223153824-ge42101402032` `871cf4186bb4a500`); trial Stage 2 head built from Aura `v1.0.0b23.3` (`c106f72ff012`, `1.0.0b23-15-gc106f72f`) with `ESP_STAGE2=1 CHAINLOADING=1 SECBOOT=enforce SECBOOT_FLAVOUR=secure` (`aacd92b9f392647f`) composed onto the live K114s DTB (`t6050-k114s.dtb`, `256,001 B`) and live U-Boot seeded with disposable owner TEST PK/KEK/db keys via `aurora-secboot` (`aurora-platform` `main` `66623cc`).
- **Method:** Guarded `aura-try` one-shot trials (production Stage 1, LocalPolicy, and `m1n1/boot-ctxr.bin` untouched). Each negative trial self-reverts to production Stage 2 when refused; `BOOTAA64.EFI` (saved shim `9841f7bad6519fef`) and `/boot/efi/aura-try` restored after every trial, and all disposable test keys and trial files removed before the final plain reboot. Paired live remote SEP attestation (`AURMBL01` + 4/4 DAK ECDSA + fresh 32 B / 16 B challenges + independent DTB/U-Boot SHA-384 witnesses) collected live on `e1-signed` and `e5c-tamperctl`.

## Summary Matrix

| Trial | Image / UKI | Outcome | Boot time / `boot_id` | Key observations |
|---|---|---|---|---|
| `prod-control` | Production Stage 2 `1.0.0b23.2` + shim/GRUB | Baseline | `1428016c` | `SecureBoot=0`, `SetupMode=1`, `lockdown=[none]`, `NEG module-unsigned ALLOWED` |
| `e1-signed` | `k114s-enforce.bin` (`41411366`) + `uki-signed.efi` (`655851cb`) + 3 cmdline addons | **PASS (ON TRIAL)** | `50 s` / `90d42006` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `lockdown=UEFI Secure Boot`, `aurora.vendorfw=sha256:86d5b7cb...` bound, **`44/44` DMA IOMMU groups**, signed addon applied (`verified`), unsigned & stranger addons excluded (`bad-signature`), **7/7 runtime refusals PASS**, signed `dummy.ko` control loads; **paired live SEP attestation ACCEPT** (`4/4` DAK ECDSA, `aaBlob` present, `0x6050`/`0x800002f`, `t32=0.751 s`/`t16=0.632 s`, exact DTB & U-Boot SHA-384 witness match, advisory boot REJECTED) |
| `e2-unsigned` | `k114s-enforce.bin` + `uki-unsigned.efi` (`a12606c1`) | **PASS (REFUSED)** | `64 s` / `e25d2c74` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e3-stranger` | `k114s-enforce.bin` + `uki-stranger.efi` (`9c08ff0d`) | **PASS (REFUSED)** | `64 s` / `29ea2c64` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e4-tampered-uki` | `k114s-enforce.bin` + `uki-tampered.efi` (`31f507f2`, `.cmdline` `lockdown=integrity` -> `lockdown=none`) | **PASS (REFUSED)** | `65 s` / `0415948e` | Refused by enforcing U-Boot; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5-tampered-stage2` | `k114s-tamper.bin` (`899777cf`, 1-byte flip `"model"` -> `"Model"` in `apple,k114s` DTB strings under payload sig, valid outer trailer) + `uki-signed.efi` | **PASS (REFUSED)** | `51 s` / `f75fcc62` | Refused by enforcing Stage 2 payload verification; self-fell-back to production Stage 2 (`trial=none`, `SecureBoot=0`) |
| `e5c-tamperctl` | `k114s-tamperctl.bin` (`c79db6ea`, same 1-byte `apple,k114s` DTB flip re-signed) + `uki-signed.efi` | **PASS (ON TRIAL)** | `43 s` / `2dbe7671` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `44/44` DMA IOMMU, **7/7 runtime refusals PASS** — proves `e5` refusal was signature verification, not DTB corruption; **paired live SEP attestation** `4/4` DAK ECDSA (`t32=0.702 s`/`t16=0.616 s`) and **explicitly REJECTED against golden `e1-signed` CoRIM (`witness SHA-384 mismatch for dtb`, both 32 B and 16 B)** |
| `final-prod` | Plain reboot after restore & key/kit deletion | **PASS (RESTORED)** | `30 s` / `fd308620` | `m1n1/boot-ctxr.bin` `8a3bb7ea3ff4af35`, `BOOTAA64.EFI` `9841f7bad6519fef`, `aura-try=none`, `SecureBoot=0`, `lockdown=[none]`, `failed=0`, `testdir=GONE`, `guard=not-found` |

## Runtime Refusals Verified on `e1-signed` and `e5c-tamperctl`

- `NEG module-unsigned`: `REFUSED` (`insmod: ERROR: could not insert module ... unsigned.ko: Key was rejected by service`)
- `NEG module-tampered`: `REFUSED` (`insmod: ERROR: could not insert module ... tampered.ko: Bad message`)
- `POS module-signed`: `loaded (control)` (`dummy.ko`, unloaded cleanly)
- `NEG kexec_file_load`: `REFUSED` (`Operation not permitted`)
- `NEG kexec_load`: `REFUSED` (`Function not implemented`)
- `NEG lockdown-lift` (`echo none > /sys/kernel/security/lockdown`): `REFUSED` (`I/O error`, lockdown unchanged `[integrity]`)
- `NEG devmem-read` (`dd if=/dev/mem`): `REFUSED` (`Permission denied`)
- `NEG kexec-reenable` (`sysctl -w kernel.kexec_load_disabled=0`): `REFUSED` (`Invalid argument`)
- Cmdline hardening: `lockdown=integrity`, `module.sig_enforce=1`, `sysctl.kernel.kexec_load_disabled=1`, `iommu.passthrough=0`, `aurora.vendorfw=sha256:86d5b7cb002c7a38bee2315b75187f239e75f9ff047e94e590a91253e71a9e94`, `aurora.sbtest_addon_signed=1` present; `aurora.sbtest_addon_unsigned=1`, `aurora.sbtest_addon_stranger=1`, and all rescue words absent.

## Notes

- All `44/44` IOMMU groups on `k114s` (`T6050`) remain DMA-translated under `iommu.passthrough=0`.
- Production default remains dev Stage 1 (no LocalPolicy/Stage 1 enrolment change); full shipping enablement (enforcing Stage 1 enrolment, release keys, installer option, read-only root) remains tracked in `aurora-platform#57`.
