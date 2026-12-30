# J614s Touch ID disabled while the lid is closed on Omarchy (Arch Linux ARM), 2026-12-29

MacBook Pro 14" M4 Pro (`j614s`, T6040). Sanitized: usernames, hostnames, serial
numbers and local paths are left out.

## Identity

| Item | Value |
| --- | --- |
| System | Arch Linux ARM with Omarchy Mac |
| Kernel | `linux-aurora 7.3.0.aurora22-1` = `06e433eff82483c8dfcc2b41e2780637d8b3050c`, `7.3.0-22-1-ARCH` |
| Aura | stage 1 `1.0.0b21`, stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`), U-Boot `2026.07-g84382f65f672-dirty` |
| Firmware | OS FW 26.6.2 |
| fprintd | `fprintd 1.94.5-2`, `libfprint-git 1:1.94.100.r10.g6f9479c-7`, `aurora-touchid-rearm 20261128-1` |

`/usr/lib/systemd/system/fprintd.service.d/50-libfprint-aurora-touchid.conf` sets
`DeviceAllow=/dev/sep-bio rw` and `DeviceAllow=char-input r` on the fprintd service.

## Touch ID disabled while the lid is closed (real lid)

Real lid-close test in clamshell with the external display active:
`card1-DP-1` (Dell U3421WE) was connected and enabled throughout, AC power was
connected, and a `systemd-inhibit --what=handle-lid-switch:sleep --mode=block`
lock held for the window kept logind from suspending; the lid switch still
reached the input subsystem and libfprint. No kernel, cmdline or config changes
were made.

A watcher polled logind `LidClosed` and fprintd `Manager.GetDevices` every 0.5 s
and logged transitions (times CET):

```
2026-12-29T18:58:09.705+0100 LidClosed=false dev=([objectpath '/net/reactivated/Fprint/Device/0'],)
2026-12-29T18:58:34.420+0100 LidClosed=true dev=(@ao [],)
2026-12-29T18:59:17.573+0100 LidClosed=false dev=([objectpath '/net/reactivated/Fprint/Device/0'],)
```

While the lid was closed for ~43 s, fprintd reported 0 readers (`@ao []`), so no
fingerprint prompt could be offered. `systemd-logind` logged `Lid closed.` at
18:58:33 and `Lid opened.` at 18:59:17. On reopen the reader returned; it was
again `/Device/0` because fprintd was D-Bus activated anew after the lid had
been closed. `fprintd-list` listed the enrolled `right-index-finger`, and
`fprintd-verify` returned `Verify result: verify-match (done)` (rc 0). No
suspend occurred (boot time unchanged) and no kernel or SEP errors appeared.
