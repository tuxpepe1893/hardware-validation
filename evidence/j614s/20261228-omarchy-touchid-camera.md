# J614s Touch ID and camera on Omarchy (Arch Linux ARM), 2026-12-28

MacBook Pro 14" M4 Pro (`j614s`, 12-core CPU). Sanitized: usernames, hostnames,
identity hashes, serials and local paths are left out.

## Identity

| Item | Value |
| --- | --- |
| System | Arch Linux ARM with Omarchy (`omarchy 4.6.0.r9917.g115a307-1`, `omarchy-mac 0.2.14-6`, `omarchy-mac-boot 20261219-1`) |
| Kernel | `linux-aurora 7.3.0.aurora22-1` = `06e433eff82483c8dfcc2b41e2780637d8b3050c`, built 2026-12-24 |
| Aura | stage 1 `1.0.0b21`, stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`) |
| Firmware | OS FW 26.6.2, iBoot1 `mBoot-20457.61.4`, iBoot2 `mBoot-18000.161.10`, U-Boot `2026.07-g84382f65f672-dirty` |
| fprintd | `fprintd 1.94.5-2`, `libfprint-git 1:1.94.100.r10.g6f9479c-7` |

## Touch ID (built-in sensor)

Enrolment was done on this kernel at 21:20 through the Omarchy security setup
(`omarchy-setup-security-fingerprint-enroll enroll right-index-finger`, which runs
`fprintd-enroll`): the `apple_sep` driver logged `enrolment operation opened` and
accepted the touches. One finger is enrolled.

`fprintd-list <user>`:

```
found 1 devices
Device at /net/reactivated/Fprint/Device/0
Using device /net/reactivated/Fprint/Device/0
Fingerprints for user <user> on Apple secure enclave fingerprint sensor (press):
 - #0: right-index-finger
```

`/run/omarchy-mac/touchid` reads `ready`; `/dev/sep-bio` is present (crw-------, major 10 minor 265).

PAM configuration on this install:

```
/etc/pam.d/sudo:                    auth sufficient pam_fprintd.so
/etc/pam.d/polkit-1:                auth sufficient pam_fprintd.so
/etc/pam.d/omarchy-lock-fingerprint: auth required pam_fprintd.so
```

Sudo, tested at 23:09:21 with the sudo timestamp cleared (`script -q -e -c "sudo -k true"`):
the terminal printed `Legen Sie Ihren rechten Zeigefinger auf den Fingerabdruckleser`,
the enrolled finger was placed on the sensor once, no password was typed, and the command
exited 0 after 14 s. Journal:

```
23:09:21 sudo[32306]: pam_exec(sudo:auth): /usr/bin/omarchy-hw-laptop-closed failed: exit code 1
23:09:22 kernel: apple_sep 406600000.sep: verify: match operation opened (OPERATION_DEVICE_LIST, 1 device(s))
23:09:22 kernel: apple_sep 406600000.sep: verify: match mode 0x88, user 1000, credential length 16, image init length 0xa7, match context generation 7
23:09:35 kernel: apple_sep 406600000.sep: verify: enclave matched identity (redacted) (host index present)
23:09:35 kernel: apple_sep 406600000.sep: verify: match operation ended (MATCH_CANCEL)
23:09:35 kernel: apple_sep 406600000.sep: scrd: unlock policy after the match: satisfied true, generation 7
23:09:35 sudo[32306]: <user> : TTY=<redacted> ; PWD=<redacted> ; USER=root ; COMMAND=/usr/bin/true
23:09:35 sudo[32306]: pam_unix(sudo:session): session opened for user root(uid=0) by (uid=1000)
23:09:35 sudo[32306]: pam_unix(sudo:session): session closed for user root
```

Lock screen, observed by the owner at 22:58:39. The Omarchy lock screen ran its PAM
subprocess with config `omarchy-lock-fingerprint`, showed the same finger prompt, the
SEP reported a match, and the session unlocked without a password. Journal:

```
22:58:39 omarchy-shell[16341]: quickshell.service.pam.subprocess: Starting pam session for user "<user>" with config "omarchy-lock-fingerprint" in dir "/etc/pam.d"
22:58:39 omarchy-shell[16341]: quickshell.service.pam.subprocess: Relaying pam message: "Legen Sie Ihren rechten Zeigefinger auf den Fingerabdruckleser" echo: 1 error: 0 responseRequired: 0
22:58:40 kernel: apple_sep 406600000.sep: verify: match operation opened (OPERATION_DEVICE_LIST, 1 device(s))
22:58:40 kernel: apple_sep 406600000.sep: verify: match mode 0x88, user 1000, credential length 16, image init length 0xa7, match context generation 5
22:58:41 kernel: apple_sep 406600000.sep: verify: enclave matched identity (redacted) (host index present)
22:58:41 kernel: apple_sep 406600000.sep: verify: match operation ended (MATCH_CANCEL)
22:58:41 kernel: apple_sep 406600000.sep: scrd: unlock policy after the match: satisfied true, generation 5
```

Not tested: polkit authorisation by finger, suspend/resume, and whether the enrolment
survives a reboot (no reboot after enrolment).

## Camera

The camera is the built-in `apple-isp` device. `/sys/bus/platform/drivers/apple-isp/580000000.isp`
is bound, and `/dev/video0` reports driver `apple-isp`, card `MacBook Pro Camera`,
bus `platform:580000000.isp`, driver version 7.3.0.

Formats reported by `v4l2-ctl -d /dev/video0 --list-formats-ext`: NV12 at 1920x1080,
1760x1328, 1280x720 and 640x480, with 60/30/25/24/20/15 fps intervals.

PipeWire lists the source `MacBook Pro Camera (V4L2)` (`wpctl status`: Video → Sources).

A 5-frame capture with `v4l2-ctl -d /dev/video0 --stream-mmap --stream-count=5 --stream-to=<file>`
produced 15,552,000 bytes = 5 frames of 1920x1080 NV12. Per-frame luma (Y plane):
frames 0-2 mean 16.5-17.0 (max 27, sensor warm-up); frames 3-4 mean 31.3-31.7,
max 108-110, 107-111 distinct luma values, so the stream contains live image data.
The owner also saw the live image in the camera app.

The owner reports the image quality is not great; no denoise filter was installed or
tested, and Center Stage / alternate modes were not tested.
