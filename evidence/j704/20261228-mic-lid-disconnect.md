# J704 (Apple MacBook Pro 14" M5, T8142) — mic-lid-disconnect on 28 December 2026

system firmware: 27.2

**Working.** Real lid-close test (not fake uinput): `systemd-inhibit --what=handle-lid-switch` held for the window so the machine stayed awake; `parecord` captured `sgv2.mic.j704` continuously while the lid was physically closed and reopened.

Environment: kernel `7.3.0-1-100-ARCH`, Aura `1.0.0b23.2`, speakerguardd-v2 `1.0.0alpha.2-48`, card `AppleJ704Mic` (aop_audio).

## Observed timeline (UTC)

| Time | `Internal Mic Jack` (amixer card 0 numid=1) | `sgv2.mic.j704` source | Mic level |
|---|---|---|---|
| 12:09:29–12:09:50 | `on` | present | ambient −40…−70 dBFS |
| 12:09:52–12:10:15 | **`off`** | **gone** | **digital silence −99 dBFS (exact zero), seconds 22–47 of capture** |
| 12:10:17–12:10:19 | `off`→`on` | back | resumes |
| 12:10:21+ | `on` | present | ambient levels restored |

Capture: 44.1 kHz stereo WAV, ~249 s. Seconds 22–47 are bit-exact silence while the lid was closed (~25 s); audio returns immediately on reopen. Mic hardware disconnect on lid close and clean recovery on open — matches Apple's Platform Security "hardware microphone disconnect" behaviour.

Artifacts: `secboot-j704/evidence/mic-lid-real-20261228-120929.{log,wav}` (raw, local).
