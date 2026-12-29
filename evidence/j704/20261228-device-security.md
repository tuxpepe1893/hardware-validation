# J704 (Apple MacBook Pro 14" M5, T8142) — Device Security / HSI attrs on 28 December 2026

system firmware: 27.2

**Working.** `fwupdmgr security --force --json` on ALARM `7.3.0-1-100-ARCH` + Aura `1.0.0b23.2`, fwupd `2.1.10-2.5` (installed for this test; daemon activated on demand).

| Check | Result |
|---|---|
| HSI attributes | **17 attrs** covering all Apple Silicon IDs — `Apple.Sep=found`, `Apple.Stage1Manifest=found`, `Apple.Stage2=not-found`, `Apple.BootChain`/`FullSecurity`/`CtrrPolicy`=`not-enabled` (advisory default boot, expected) |
| `Iommu` | `enabled` |
| `Kernel.Tainted` / `Fwupd.Plugins` | `not-tainted` |
| `Uefi.SecureBoot` | `not-enabled` (saved default advisory — matches boot record `uefi_secure_boot=off`) |
| `Uefi.BootserviceVars` | `locked` |
| `Tpm.Version20` | `not-found` (no monitor TPM — consistent with attestation evidence) |
| `Mtd.Locked` | `not-supported` |

Consistent with the saved-default advisory posture documented in `20261226-boot-attestation.md`. GNOME Settings "Device Security" panel not exercised (no GNOME session on this install); CLI HSI coverage is the same data source.
