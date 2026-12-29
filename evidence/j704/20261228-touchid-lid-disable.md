# J704 (Apple MacBook Pro 14" M5, T8142) — touchid-lid-disable on 28 December 2026

system firmware: 27.2

**Working.** Real lid-close test: `systemd-inhibit --what=handle-lid-switch` held for the window; `fprintd-list` polled every 2 s while the lid was physically closed and reopened.

Environment: kernel `7.3.0-1-100-ARCH`, Aura `1.0.0b23.2`, fprintd + `50-libfprint-lid-switch.conf` drop-in. TouchID device present at `/net/reactivated/Fprint/Device/0` (0 fingers enrolled — presence/absence check only, matching the j316s approach).

## Observed timeline (UTC)

| Time | `Internal Mic Jack` | fprintd devices |
|---|---|---|
| 12:18:19–12:18:41 | `on` | **1** (`/net/reactivated/Fprint/Device/0`) |
| 12:18:43–12:19:13 | **`off`** | **0** — TouchID device gone while lid closed (~30 s) |
| 12:19:15+ | `on` | **1** — device back on reopen |

TouchID is disabled while the lid is closed and restored on open — consistent with the libfprint lid-switch drop-in and Apple Silicon behaviour. Raw log: `secboot-j704/evidence/touchid-lid-20261228-121819.log` (local).
