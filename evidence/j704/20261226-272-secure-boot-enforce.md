# J704 (Apple MacBook Pro 14" M5, T8142) — 27.2 Secure Boot Enforce Chain Verification

system firmware: 27.2

- **Date:** 2026-12-26 (UTC)
- **Board:** `j704` (Apple MacBook Pro (14-inch, M5, 2025), Mac17,2, T8142, os-fw `27.2`, system-fw `27.2`)
- **Kernel:** `7.3.0-1-100-ARCH` (`linux-aurora 7.3.0.aurora1-100`, ALARM/Omarchy install, LUKS-free btrfs root)
- **Bootloader:** Stage 1 `1.0.0b23` (dev flavour, unchanged); production Stage 2 `1.0.0b23.2` (`m1n1/boot-ctxr.bin` == `boot.bin`, sha256 `8bf182453d0b…`, `uboot-aurora 2026.07.aurora15-19`); trial Stage 2 head built from Aura `v1.0.0b23` with `CHAINLOADING=1 ESP_STAGE2=1 SECBOOT=enforce SECBOOT_FLAVOUR=secure` (`head-enforce.bin` `860d0da4a17307cd`) composed onto the live J704 DTB/UKI set via `aurora-secboot stage2 hook`, U-Boot seeded with disposable owner TEST PK/KEK/db keys (`aurora-secboot 0.1.13-27`, stage2 key id `494ef10cdbafce3c`).
- **Method:** Guarded `aura-try` one-shot trials on the ALARM/Limine install. `EFI/BOOT/BOOTAA64.EFI` holds Limine 12.12.0 in production; for trials it was swapped to a `*-2` UKI variant (built by `46-uki-fixed.sh` with the production fstab-derived cmdline — workaround for the `secure_cmdline()` `/proc/cmdline` fallback bug filed as `aurora-platform#215`). **`aurora-stage2-commit.service` was masked for the entire trial session**, so every refused trial self-fell-back to production Stage 2 (the j813-proven mechanism on the same SoC). This guarded procedure was written after two earlier boot loops on this board; raw per-trial captures are retained by the tester.

## Summary Matrix

| Trial | Image / UKI | Outcome | Boot time / `boot_id` | Key observations |
|---|---|---|---|---|
| `prod-control` | Production Stage 2 `1.0.0b23.2` + Limine/fallback UKI | Baseline | `17:58` / `9731648c` | `SecureBoot=0`, `SetupMode=1`, `lockdown=[none]`, `uefi_secure_boot=off`, state `unverified` |
| `e1-signed2-safe` | `stage2-clean.bin` (`74ea71294ad9`) + `uki-signed2.efi` (`6c4d4414cb37`) | **PASS (ON TRIAL)** | `13:55` / `800e20df` | `SecureBoot=1`, `SetupMode=0`, `lockdown=[integrity]`, `uefi_secure_boot=enforcing`, `policy=u-boot enforce, stage2 enforce, stage1 off`, `efi-image verified`, `payloads verified`, cmdline carries `lockdown=integrity module.sig_enforce=1 kexec_load_disabled=1 iommu.passthrough=0 aurora.vendorfw=sha256:6e03118d…`, **all runtime refusals PASS**, signed `ifb.ko` control loads |
| `e2-unsigned-refused` | same stage2 + `uki-unsigned2.efi` (`8272b9a78f6b`) | **PASS (REFUSED)** | `13:58` / `f4fc66f4` | Enforcing U-Boot refused the unsigned UKI; self-fell-back to production Stage 2 (`SecureBoot=0`, `efi-image measured`, `aura-stage2-version 1.0.0b23.2`) |
| `e3-stranger-refused` | same stage2 + `uki-stranger2.efi` (`0a9f22c0b961`) | **PASS (REFUSED)** | `14:02` / `6dd8132f` | Stranger-key UKI refused; fallback to production (`SecureBoot=0`) |
| `e4-tampered-uki-refused` | same stage2 + `uki-tampered2.efi` (`d36406dd22b7`, `.cmdline` `lockdown=integrity` → `lockdown=none`) | **PASS (REFUSED)** | `14:03` / `8e9588aa` | Tampered UKI refused; fallback to production (`SecureBoot=0`) |
| `e5-tampered-stage2` | `stage2-tamper.bin` (`2911a8b33b09`, byte flipped inside gzipped U-Boot payload, stale payloads signature, fresh outer trailer) + `uki-signed2.efi` | **PASS (REFUSED)** | `14:07` / `fc9867c5` | Armed stage2 trial with bad payloads signature refused; self-fell-back to production (`SecureBoot=0`) |
| `e5c-tamperctl` | `stage2-tamper-resign.bin` (`cd6bf578af87`, same payload flip re-signed: both records cover the tampered bytes) + `uki-signed2.efi` | **INCONCLUSIVE (FELL BACK)** | `14:09` / `df864a7b` | Re-signed control also fell back — the tamper lives inside the executable U-Boot gzip stream, so the corrupt payload cannot produce an enforcing boot. Bad stage2 still never enforces, but this board has no ON-TRIAL positive control (see note below). |
| `final-prod` | Plain reboot after restore; keys/config/sudoers removed | **PASS (RESTORED)** | `15:00` / `5c8cfcbb` | Prod cmdline (no SECURE_TOKENS), `aurora: boot chain unverified, advisory … uefi secure boot off`, `integrity: secureboot mode disabled`, 0 failed units; `aurora-stage2-commit.service` masked, `/var/lib/aurora/secboot/keys` and `/etc/aurora/secboot.conf` deleted, temporary sudoers grants removed |

## Runtime Refusals Verified on `e1-signed2-safe` (enforcing boot)

- `NEG module-unsigned`: `REFUSED` (`insmod: ERROR: could not insert module … unsigned.ko: Key was rejected by service`)
- `NEG module-tampered`: `REFUSED` (`insmod: ERROR: could not insert module … tampered.ko: Key was rejected by service`)
- `POS module-signed`: `ifb.ko` loaded cleanly (signed control)
- `NEG kexec_file_load` (syscall 294): `REFUSED` (`errno=1` EPERM)
- `NEG kexec_load` (syscall 104): `REFUSED` (`errno=38` ENOSYS, compiled out)
- `NEG lockdown-lift` (`echo none > /sys/kernel/security/lockdown`): `REFUSED` (`Operation not permitted`)
- `NEG devmem-read` (`dd if=/dev/mem`): `REFUSED` (`Operation not permitted`)
- `NEG kexec-reenable` (`sysctl -w kernel.kexec_load_disabled=0`): `REFUSED` (`Invalid argument`)

## Notes

- Measurement cross-check: `e1` records `u-boot enforce efi-image verified 6c4d4414…` (= `uki-signed2.efi` sha256), `stage2 enforce payloads verified`; refused UKI trials record `efi-image measured <uki sha256>` under the production `u-boot off` stage — matching `8272b9a7…`/`0a9f22c0…`/`d36406dd…` for unsigned/stranger/tampered respectively.
- **e5/e5c difference vs j813:** j704's `verify_ctxr_selection` refuses armed trials whose DTBs differ from the installed kernel's, so the stage2 tamper was placed inside the gzipped U-Boot payload (`tamper_gz`) instead of a DTB string. `tamper-resign` re-signs both the payloads record and the image trailer, so signatures verify — but the flipped deflate byte corrupts U-Boot itself, which cannot boot to enforce. The control therefore also self-fell-back; the security property (no tampered stage2 ever reaches enforcing state) still holds, but unlike j813 there is no ON-TRIAL re-signed control on this board.
- Two earlier same-day attempts (`12:32`, `12:40`) looped the machine because the enforce stage2 was auto-committed by `aurora-stage2-commit.service` while an unsigned UKI sat in `BOOTAA64.EFI`; detailed forensics are retained by the tester. The masked-commit + Limine-restore procedure above is the durable fix; issue `aurora-platform#215` tracks the `secure_cmdline()` fallback bug.
- `aurora-stage2-commit.service` remains **masked** as belt-and-suspenders hardening (test keys are deleted, so no trial can commit anyway); unmask only if a future trial session intentionally commits.
- Production default remains dev Stage 1 / advisory boot (`policy=u-boot off, stage2 off, stage1 off`); full shipping enablement remains tracked in `aurora-platform#57`.
