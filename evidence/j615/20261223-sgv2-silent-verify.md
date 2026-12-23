# J615 (MacBook Air 15" M3): Silent SpeakerGuard v2 Selfcheck Verification (23 December 2026)

- **Mac:** MacBook Air 15-inch, M3 (`J615`, `T8122`), firmware `27.2`, Fedora 45, Stage 2 `dev-8785b07e4bf4`.
- **Saved default boot:** `7.3.0-86.fc45.aurora.aarch64` (`461837dc`), `boot_id=a941150b-f949-4ae9-8e28-949da598e828`, SELinux `Enforcing`, `failed_units=0`.
- **Packages:** `speakerguardd-v2-1.0.0~alpha.2-0.91.20261223git476fea54b0df.fc45.aarch64`, `pipewire-1.6.12-1.fc45.aurora2.aarch64`, `wireplumber-0.5.19-1.fc45.aarch64`, `aurora-audio-4.1-36.fc45.noarch`.
- **Silent condition:** default sink muted (`Volume: 0.03 [MUTED]` before and after), no audible playback, no reboot, no sleep.
- **Trace:** `traces/audio/20261223-j615-sgv2-415-recheck/verify.log`.

## Result

`/usr/libexec/speakerguardd-v2/speakerguardd-selfcheck verify --params /var/lib/speakerguardd/params.bin` exited `0`:

- `verify kernel: pass: AppleJ615: both interfaces (Speaker Protection Interface)`
- `verify hardware: pass: j615 7.3.0-86.fc45.aurora.aarch64 wiring a46e56034fa096f0 (derived)`
- `verify voicing: pass: tuning 2e5f6426411b (AID21): worst louder +0.017 dB, quieter -0.017 dB vs macOS 25G83 Audio Units; at volume sliders 0.7, 0.46, 0.25: worst louder +0.005 dB, quieter -0.011 dB`
- `verify graph: pass: 512-frame quantum locked; 5 silent pilot starts, no xrun on sgv2.sense.j615, sgv2.speaker.j615; real-time speaker loop`
- `verify: pass (j615, 7.3.0-86.fc45.aurora.aarch64)`
- `verify mic: pass: 3 microphones at 48000 Hz, blob version 2, plugin health 0`

Audible speaker playback remains held pending an authorized window.
