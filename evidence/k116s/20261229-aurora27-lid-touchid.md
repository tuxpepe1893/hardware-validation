# K116s: lid close, microphone and Touch ID

29 December 2026, MacBook Pro 16-inch M5 Pro (`Mac17,12`), Arch Linux ARM Minimal with Hyprland 0.57.2 and hyprlock 0.9.8.

- Kernel `7.4.0-aurora27` (`ec75a78e4884`), Stage 2 `1.0.0b23.2-2-gf9939cd4`, OS firmware 27.2
- One real lid close for 28 seconds with sleep held off (`handle-lid-switch` inhibitor), built-in display only. States were read four times a second

| | Lid open | Closed | Open again |
|---|---|---|---|
| `Internal Mic Jack` | on | off | on |
| Fingerprint readers listed by fprintd | 1 | 0 | 1 |
| Capture from the processed microphone (`sgv2.mic.k116`) | sound | the stream ends as the lid closes | a new stream has sound |

- The running stream was opened with `node.dont-reconnect`, so it could not move to another source. It ended and did not come back on its own.
- Only the processed microphone was recorded. The raw array was not, so silence of the hardware itself was not measured.
- After opening, `fprintd-verify` matched the enrolled finger.
- hyprlock with its `auth:fingerprint` option on: the finger unlocked the session (`verify-match`, "Unlocking session"). The option is off by default in hyprlock and was set in a temporary configuration.
