# J704 (Apple MacBook Pro 14" M5, T8142) — NVRAM read test on 28 December 2026

system firmware: 27.2

**Working** (read path). `aurora-nvram` against `/dev/mtd/by-name/nvram` (`mtd3`, 1 MiB, 4 KiB erase) on kernel `7.3.0-1-100-ARCH` + Aura `1.0.0b23.2`.

| Check | Result |
|---|---|
| `/proc/mtd` layout | `mtd0=aura_stage1.log`, `mtd1=aura_stage2.log`, `mtd2=adt`, `mtd3=nvram` — same layout as j473/j316s |
| `aurora-nvram --version` | `0.2.5-aurora.1` |
| `aurora-nvram read` (as root) | rc=0, **44 variables** listed: `system:boot-volume`, `system:boot-command=fsboot`, `system:auto-boot=true`, `system:bootdelay=0`, `system:upgrade-boot-volume`, `system:boot-breadcrumbs` (full boot trace ending `<DONE> <COMMIT>`), `system:battery-health`, `common:supervised=false`, `common:prev-lang:kbd=it`, `system:krn.*` secrets, `common:usbc,version,rid*` etc. |
| Write/delete path | **not exercised** — read-only pass; other boards (j274/j313/j813) already cover write+reboot-to-macOS flows |

Raw dump kept private (contains device tokens/serials) — not committed.
