# J704 (Apple MacBook Pro 14" M5, T8142) — 3.5 mm headphone jack re-verify + hiz probe on 28 December 2026

system firmware: 27.2

Kernel `7.3.0-1-100-ARCH` + Aura `1.0.0b23.2`, codec `AppleJ704` (card 1, CS42L84 path per UCM).

## Plug/unplug cycle (TRRS earbuds, one driver broken — irrelevant to jack detection)

| Event (UTC) | `Headphone Jack` | `Headset Mic Jack` | `Headphone Switch` | `Jack Impedance` | PipeWire default sink |
|---|---|---|---|---|---|
| Baseline | off | off | off | 0 | `sgv2.voicing.j704` |
| Plug ~12:31 | **on** | **on** | **on** | **0** | `alsa_output.platform-sound.HiFi__Headphones__sink` |
| Unplug ~12:33:08 | off | — | — | 0 | back to `sgv2.voicing.j704` |

Detection, auto-routing to the HiFi headphone sink, and route-back to the internal path all pass on the current build.

## headphones-hiz finding

`Jack Impedance` (numid=10, read-only, 0–100000) exists but reads **0 ohm** continuously — during plug, during `speaker-test` playback to the headphone sink, and across a 10 s poll. On j615 the same control reports real DCID values (63 Ω). Either the T8142 codec path does not populate the measurement, or it needs a load above the consumer range to register. The test earbuds are far below the 150 Ω hi-Z threshold regardless, so **`headphones-hiz` remains untested** — needs >150 Ω headphones AND a driver that actually fills the readout (worth checking upstream whether DCID is implemented for J704's codec instance).
