# Board standardization Wall of Shame

Pick a checkbox, follow the source at the pinned revision, then check the board’s validation evidence. Scores count cleanup sites. See the validation pages for hardware support.

Sources are [Linux `08d704a851dae8df658448090a7a5e77ee97442c`](https://github.com/aurora-silicon/linux/tree/08d704a851dae8df658448090a7a5e77ee97442c), [Aura `f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2`](https://github.com/aurora-silicon/aura/tree/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2), [Mesa `01a1ac92547aa2c189dca74cc0730e0fcc40c164`](https://github.com/aurora-silicon/mesa/tree/01a1ac92547aa2c189dca74cc0730e0fcc40c164). See [scope and regeneration](docs/board-audit.md).

Follow the J713 cleanup. [Find the radio by its PCIe mapping](https://github.com/aurora-silicon/linux/commit/bc931ac277) and [MTP by its IOMMU link](https://github.com/aurora-silicon/linux/commit/1e248a479b). Keep stream, IRQ, ownership and firmware checks. [Leave palm policy to the classifier](https://github.com/aurora-silicon/linux/commit/13c62a0270f6) and keep physical units in DT.

## Ranked cleanup queue

**Outside DT · 62** board-specific code targets. **Device tree · 13** inconsistencies including disabled devices. [Burn-down history](wall_of_shame_history.json)

| Board | SoC | Total | DT | Kernel quirks | Aura | Disabled | Mesa |
|---|---|---:|---:|---:|---:|---:|---:|
| [J613](#j613) | T8122 | 23 | 1 | 12 | 10 | 0 | 0 |
| [J614S](#j614s) | T6040 | 5 | 0 | 1 | 3 | 1 | 0 |
| [J713](#j713) | T8132 | 5 | 2 | 2 | 1 | 0 | 0 |
| [J516C](#j516c) | T6031 | 3 | 0 | 1 | 2 | 0 | 0 |
| [J615](#j615) | T8122 | 3 | 1 | 1 | 1 | 0 | 0 |
| [J714S](#j714s) | T6050 | 3 | 0 | 3 | 0 | 0 | 0 |
| [J313](#j313) | T8103 | 2 | 0 | 2 | 0 | 0 | 0 |
| [J474S](#j474s) | T6020 | 2 | 0 | 0 | 2 | 0 | 0 |
| [J475C](#j475c) | T6021 | 2 | 0 | 0 | 2 | 0 | 0 |
| [J604](#j604) | T8132 | 2 | 2 | 0 | 0 | 0 | 0 |
| [J700](#j700) | T8140 | 2 | 0 | 2 | 0 | 0 | 0 |
| [J715](#j715) | T8132 | 2 | 2 | 0 | 0 | 0 | 0 |
| [J180D](#j180d) | T6022 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J274](#j274) | T8103 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J375C](#j375c) | T6001 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J414S](#j414s) | T6020 | 1 | 0 | 1 | 0 | 0 | 0 |
| [J473](#j473) | T8112 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J475D](#j475d) | T6022 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J514C](#j514c) | T6031 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J575C](#j575c) | T6041 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J575D](#j575d) | T6032 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J614C](#j614c) | T6041 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J616C](#j616c) | T6041 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J616S](#j616s) | T6040 | 1 | 0 | 1 | 0 | 0 | 0 |
| [J714C](#j714c) | T6050 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J716C](#j716c) | T6050 | 1 | 0 | 1 | 0 | 0 | 0 |
| [J716S](#j716s) | T6050 | 1 | 0 | 1 | 0 | 0 | 0 |
| [J773S](#j773s) | T6040 | 1 | 0 | 0 | 0 | 1 | 0 |
| [J804](#j804) | T8152 | 1 | 1 | 0 | 0 | 0 | 0 |
| [J833CT](#j833ct) | T8152 | 1 | 1 | 0 | 0 | 0 | 0 |
| [J873G](#j873g) | T8152 | 1 | 1 | 0 | 0 | 0 | 0 |
| [K114S](#k114s) | T6050 | 1 | 0 | 1 | 0 | 0 | 0 |
| [K116S](#k116s) | T6050 | 1 | 0 | 1 | 0 | 0 | 0 |
| [J273A](#j273a) | T8027 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J293](#j293) | T8103 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J314C](#j314c) | T6001 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J314S](#j314s) | T6000 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J316C](#j316c) | T6001 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J316S](#j316s) | T6000 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J375D](#j375d) | T6002 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J413](#j413) | T8112 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J414C](#j414c) | T6021 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J415](#j415) | T8112 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J416C](#j416c) | T6021 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J416S](#j416s) | T6020 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J433](#j433) | T8122 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J434](#j434) | T8122 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J456](#j456) | T8103 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J457](#j457) | T8103 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J493](#j493) | T8112 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J504](#j504) | T8122 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J514M](#j514m) | T6034 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J514S](#j514s) | T6030 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J516M](#j516m) | T6034 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J516S](#j516s) | T6030 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J623](#j623) | T8132 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J624](#j624) | T8132 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J704](#j704) | T8142 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J773G](#j773g) | T8132 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J775C](#j775c) | T6050 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J775D](#j775d) | T6050 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J813](#j813) | T8142 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J815](#j815) | T8142 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J873S](#j873s) | T6050 | 0 | 0 | 0 | 0 | 0 | 0 |
| [K114C](#k114c) | T6050 | 0 | 0 | 0 | 0 | 0 | 0 |
| [K116C](#k116c) | T6050 | 0 | 0 | 0 | 0 | 0 | 0 |

## Checklists

One point per board, file and repair target. Line numbers after the first link are additional sites in the same file. Shared TODOs, uncertain matches and loader checks are outside the score. Zero means no scored match in this scan. See coverage on each board.

### J613

[Hardware and validation](Boards/j613.md) · LCD (IPS) · 1080p FaceTime HD · 4 speakers · compare J433

- [ ] **Aura** [`aura:src/kboot.c:6834`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot.c#L6834) — Board-specific binding `apple,j613-25g83-dcpext-handoff`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot.c:7022`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot.c#L7022) (also 7099) — Board-specific binding `apple,j613-25g83-mapping-handoff`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot_display_handoff.c:2593`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_display_handoff.c#L2593) — Board-specific binding `apple,j613-25g83-display-clock-adt`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot_display_handoff.c:385`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_display_handoff.c#L385) — Board-specific binding `apple,j613-25g83-mapping-handoff`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot_display_handoff.c:402`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_display_handoff.c#L402) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot_gpu.c:5657`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_gpu.c#L5657) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot_gpu26.c:799`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_gpu26.c#L799) — Board-specific binding `apple,j613-25g83-gpu-handoff`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot_gpu26.c:767`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_gpu26.c#L767) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/payload_profile.h:22`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/payload_profile.h#L22) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/t8122_25g83.h:29`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/t8122_25g83.h#L29) — Board ID gate or table. Validate the handoff record format and DCP firmware before activating the profile.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8122-j613-dcp-25g83.dtsi:13`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-j613-dcp-25g83.dtsi#L13) — `dcp` uses `apple,j613-25g83-profile`. Describe the required capability in a shared binding and keep old DTBs working.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/dcp.h:278`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/dcp.h#L278) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613-25g83.h:12`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/j613-25g83.h#L12) — Board-specific binding `apple,j613-25g83-mapping-handoff`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:51`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/j613_dcp_activate.c#L51) (also 450, 621) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:504`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/j613_dcp_activate.c#L504) (also 505) — Board-specific binding `apple,j613-25g83-dcpext-boot-state`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:437`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/j613_dcp_activate.c#L437) — Board-specific binding `apple,j613-25g83-dcpext-handoff`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:639`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/j613_dcp_activate.c#L639) (also 640) — Board-specific binding `apple,j613-25g83-display-clock-adt`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:43`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/j613_dcp_activate.c#L43) (also 54, 107) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/soc/apple/display-gate.c:4577`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/display-gate.c#L4577) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/soc/apple/j613-display.c:68`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/j613-display.c#L68) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.
- [ ] **Kernel** [`linux:drivers/soc/apple/j613-display.c:69`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/j613-display.c#L69) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/soc/apple/profile.rs:1189`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/profile.rs#L1189) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.
- [ ] **Kernel** [`linux:drivers/soc/apple/sleep.c:1763`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/sleep.c#L1763) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122-pmgr.dtsi:211`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-pmgr.dtsi#L211) (also 253) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122.dtsi:282`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122.dtsi#L282) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:123`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L123) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:38`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L38) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-gpu.dtsi:60`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-gpu.dtsi#L60) — `gpu` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/apple/iomfb_v26_6.c:979`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/iomfb_v26_6.c#L979) (also 981, 984) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/j613-25g83.h:21`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/j613-25g83.h#L21) (also 32) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:95`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/j613_dcp_activate.c#L95) (also 121, 125, 177, 194, 386, 499, 623, 642, 658, 662) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/soc/apple/j613-display.c:34`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/j613-display.c#L34) (also 88, 127, 129, 131, 136, 143, 161, 162) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/soc/apple/sep.rs:1009`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/sep.rs#L1009) (also 1062, 1078) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/usb/typec/tipd/apple.c:2799`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/usb/typec/tipd/apple.c#L2799) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`aura:src/t8122_25g83.h:31`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/t8122_25g83.h#L31) (also 33) — Aura board-named branch. Confirm it tests a capability before renaming.

</details>

### J614S

[Hardware and validation](Boards/j614s.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · compare J616S

- [ ] **Aura** [`aura:src/display.c:1457`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/display.c#L1457) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.
- [ ] **Aura** [`aura:src/kboot.c:13052`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot.c#L13052) (also 13053, 16198, 16199, 16619, 16620) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.
- [ ] **Aura** [`aura:src/kboot_atc.c:1791`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_atc.c#L1791) (also 1792) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.
- [ ] **Disabled** [`linux:arch/arm64/boot/dts/apple/t6040-j614s.dts:91`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6040-j614s.dts#L91) — `isp` disabled. Check live status and camera handoff before enabling providers.
- [ ] **Kernel** [`linux:drivers/power/reset/macsmc-reboot.c:175`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/power/reset/macsmc-reboot.c#L175) — Board ID gate or table. Select the provider by advertised keys and power domains. Verify limits on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:28`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L28) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:64`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L64) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:727`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x.dtsi#L727) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:444`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x.dtsi#L444) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`aura:src/kboot_atc.c:1327`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_atc.c#L1327) (also 1357, 1432, 1451, 1754) — Aura board-named branch. Confirm it tests a capability before renaming.

</details>

### J713

[Hardware and validation](Boards/j713.md) · LCD (IPS) · 12MP Center Stage · 4 speakers · reference

- [ ] **Aura** [`aura:src/kboot.c:9539`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot.c#L9539) (also 9549) — Board-specific binding `apple,j713-inherited-mappings`. Use a capability binding with legacy read support.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8132-laptop.dtsi:98`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-laptop.dtsi#L98) — `dcp` uses `apple,j713-native-piodma`. Describe the required capability in a shared binding and keep old DTBs working.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8132-laptop.dtsi:99`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-laptop.dtsi#L99) — `dcp` uses `apple,j713-native-scanout`. Describe the required capability in a shared binding and keep old DTBs working.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/iomfb_m4.c:888`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/iomfb_m4.c#L888) — Board-specific binding `apple,j713-inherited-mappings`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/iommu/apple-dart-dcp.h:816`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/iommu/apple-dart-dcp.h#L816) — Board-specific binding `apple,j713-inherited-mappings`. Use a capability binding with legacy read support.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8132-pmgr.dtsi:200`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-pmgr.dtsi#L200) (also 210) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-aurora.dtsi:1112`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-aurora.dtsi#L1112) — `isp` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-aurora.dtsi:468`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-aurora.dtsi#L468) — `nvme` disabled. Check live status and nvme handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:25`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L25) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/apple/iomfb_m4.c:446`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/iomfb_m4.c#L446) (also 451, 3270) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/iommu/apple-dart-core.c:100`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/iommu/apple-dart-core.c#L100) (also 4854, 7495, 7524, 7663, 7666, 7798, 8426, 10740) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/iommu/apple-dart-dcp.h:820`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/iommu/apple-dart-dcp.h#L820) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/soc/apple/pmp-display.c:223`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/pmp-display.c#L223) (also 239, 241, 248, 256, 268, 302, 494, 500, 506, 512, 518, 524, 530) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`aura:src/dapf.c:905`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/dapf.c#L905) — Aura board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`aura:src/kboot.c:6955`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot.c#L6955) (also 6959, 9292, 9844, 10027, 13307, 16399, 16557, 16564) — Aura board-named branch. Confirm it tests a capability before renaming.

</details>

### J516C

[Hardware and validation](Boards/j516c.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J514C

- [ ] **Aura** [`aura:src/kboot.c:439`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot.c#L439) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.
- [ ] **Aura** [`aura:src/kboot_t6031.c:18`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_t6031.c#L18) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/dcp.c:5548`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/dcp.c#L5548) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6031-die0.dtsi:198`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-die0.dtsi#L198) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:116`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L116) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:34`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L34) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi:214`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi#L214) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi:290`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi#L290) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-gpu.dtsi:104`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-gpu.dtsi#L104) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J615

[Hardware and validation](Boards/j615.md) · LCD (IPS) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J433

- [ ] **Aura** [`aura:src/t8122_25g83.h:30`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/t8122_25g83.h#L30) — Board ID gate or table. Validate the handoff record format and DCP firmware before activating the profile.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8122-j613-dcp-25g83.dtsi:13`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-j613-dcp-25g83.dtsi#L13) — `dcp` uses `apple,j613-25g83-profile`. Describe the required capability in a shared binding and keep old DTBs working.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:46`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/j613_dcp_activate.c#L46) (also 621) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122-pmgr.dtsi:211`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-pmgr.dtsi#L211) (also 253) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122.dtsi:282`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122.dtsi#L282) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:123`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L123) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:38`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L38) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-gpu.dtsi:60`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-gpu.dtsi#L60) — `gpu` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/apple/j613-25g83.h:21`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/j613-25g83.h#L21) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:48`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/j613_dcp_activate.c#L48) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`aura:src/t8122_25g83.h:31`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/t8122_25g83.h#L31) — Aura board-named branch. Confirm it tests a capability before renaming.

</details>

### J714S

[Hardware and validation](Boards/j714s.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · compare J716S

- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/dcp.c:5549`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/dcp.c#L5549) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.
- [ ] **Kernel** [`linux:drivers/phy/apple/atc-t6050-dp.c:1835`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/phy/apple/atc-t6050-dp.c#L1835) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.
- [ ] **Kernel** [`linux:drivers/power/reset/macsmc-reboot.c:177`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/power/reset/macsmc-reboot.c#L177) — Board ID gate or table. Select the provider by advertised keys and power domains. Verify limits on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714s-display.dtsi:39`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j714s-display.dtsi#L39) — Check `dcpext1.phys` against j716s (t6050-atc3-hdmi.dtsi:79). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714s-j716s-gpu.dtsi:28`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j714s-j716s-gpu.dtsi#L28) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714s.dts:86`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j714s.dts#L86) — Check `pcie0.reg` against j716s (t6050-j716s.dts:94). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714s.dts:341`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j714s.dts#L341) — Check whether disabled `usb_drd3` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2688`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2688) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2829`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2829) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3462`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3462) — `sgx` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/apple/afk-epic.c:294`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/afk-epic.c#L294) (also 1029) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/dcp.c:2168`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/dcp.c#L2168) (also 6855, 11133, 11166) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/iomfb_template.c:5266`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/iomfb_template.c#L5266) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/iomfb_v27.c:865`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/iomfb_v27.c#L865) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J313

[Hardware and validation](Boards/j313.md) · LCD (IPS) · 720p FaceTime HD · 2 speakers (stereo) · compare J293

- [ ] **Kernel** [`linux:drivers/net/wireless/broadcom/brcm80211/brcmfmac/firmware.c:1488`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/net/wireless/broadcom/brcm80211/brcmfmac/firmware.c#L1488) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.
- [ ] **Kernel** [`linux:drivers/net/wireless/broadcom/brcm80211/brcmfmac/of.c:425`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/net/wireless/broadcom/brcm80211/brcmfmac/of.c#L425) — Board-specific binding `apple,j313-rev1`. Use a capability binding with legacy read support.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103-aurora.dtsi:338`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103-aurora.dtsi#L338) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103-pmgr.dtsi:649`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103-pmgr.dtsi#L649) (also 1004) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:630`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103.dtsi#L630) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J474S

[Hardware and validation](Boards/j474s.md) · 1 speaker · compare J416S

- [ ] **Aura** [`aura:rust/src/gpu/initdata.rs:705`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/rust/src/gpu/initdata.rs#L705) — Board ID gate or table. Select by GPU ID and firmware power profile. Check unsupported variants still fail closed.
- [ ] **Aura** [`aura:src/display.c:463`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/display.c#L463) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi:161`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi#L161) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:357`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L357) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6020-j474s.dts:115`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6020-j474s.dts#L115) — Check `dcpext0.phys` against j416s (t602x-j414-j416-aurora.dtsi:104). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t602x-j474-j475-aurora.dtsi:93`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-j474-j475-aurora.dtsi#L93) — Check `dcpext1.phys` against j416s (t602x-j414-j416-aurora.dtsi:188). Preserve verified routing and trims.

</details>

### J475C

[Hardware and validation](Boards/j475c.md) · 1 speaker · compare J414C

- [ ] **Aura** [`aura:rust/src/gpu/initdata.rs:696`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/rust/src/gpu/initdata.rs#L696) — Board ID gate or table. Select by GPU ID and firmware power profile. Check unsupported variants still fail closed.
- [ ] **Aura** [`aura:src/display.c:463`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/display.c#L463) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi:161`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi#L161) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:357`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L357) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6021-j475c.dts:117`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6021-j475c.dts#L117) — Check `dcpext0.phys` against j414c (t602x-j414-j416-aurora.dtsi:104). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t602x-j474-j475-aurora.dtsi:93`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-j474-j475-aurora.dtsi#L93) — Check `dcpext1.phys` against j414c (t602x-j414-j416-aurora.dtsi:188). Preserve verified routing and trims.

</details>

### J604

[Hardware and validation](Boards/j604.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · compare J713

- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8132-laptop.dtsi:98`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-laptop.dtsi#L98) — `dcp` uses `apple,j713-native-piodma`. Describe the required capability in a shared binding and keep old DTBs working.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8132-laptop.dtsi:99`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-laptop.dtsi#L99) — `dcp` uses `apple,j713-native-scanout`. Describe the required capability in a shared binding and keep old DTBs working.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8132-pmgr.dtsi:200`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-pmgr.dtsi#L200) (also 210) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi:50`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi#L50) — Check `pcie0.reg` against j713 (t8132-aurora.dtsi:1164). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-aurora.dtsi:1112`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-aurora.dtsi#L1112) — `isp` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-aurora.dtsi:468`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-aurora.dtsi#L468) — `nvme` disabled. Check live status and nvme handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:25`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L25) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-j604.dts:634`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-j604.dts#L634) — Check `dcpext0.phys` against j713 (t8132-j713-j715.dtsi:172). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-j604.dts:699`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-j604.dts#L699) — Check `dcpext1.phys` against j713 (t8132-j713-j715.dtsi:227). Preserve verified routing and trims.

</details>

### J700

[Hardware and validation](Boards/j700.md) · LCD (IPS) · 1080p FaceTime HD · 2 speakers (stereo)

- [ ] **Kernel** [`linux:drivers/hid/hid-magicmouse.c:3397`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/hid/hid-magicmouse.c#L3397) (also 4424) — Board-specific binding `apple,j700-multitouch`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/soc/apple/dt.rs:507`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/dt.rs#L507) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8140-pmgr.dtsi:237`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8140-pmgr.dtsi#L237) (also 394) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8140-aurora.dtsi:1631`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8140-aurora.dtsi#L1631) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/apple/dptxep.c:1300`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/dptxep.c#L1300) (also 1334, 1425, 1427, 1433) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/chip.rs:1559`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/chip.rs#L1559) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/phy/apple/atc-t8140-dp.c:211`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/phy/apple/atc-t8140-dp.c#L211) (also 513) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/phy/apple/atc.c:2069`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/phy/apple/atc.c#L2069) (also 2156, 2187, 2251) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/soc/apple/dt.rs:501`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/dt.rs#L501) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`aura:src/kboot_atc.c:609`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_atc.c#L609) (also 689, 746, 750, 755, 758, 761, 764, 777, 791, 794, 795, 799) — Aura board-named branch. Confirm it tests a capability before renaming.

</details>

### J715

[Hardware and validation](Boards/j715.md) · LCD (IPS) · 12MP Center Stage · 6 speakers · compare J713

- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8132-laptop.dtsi:98`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-laptop.dtsi#L98) — `dcp` uses `apple,j713-native-piodma`. Describe the required capability in a shared binding and keep old DTBs working.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8132-laptop.dtsi:99`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-laptop.dtsi#L99) — `dcp` uses `apple,j713-native-scanout`. Describe the required capability in a shared binding and keep old DTBs working.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8132-pmgr.dtsi:200`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-pmgr.dtsi#L200) (also 210) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-aurora.dtsi:1112`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-aurora.dtsi#L1112) — `isp` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-aurora.dtsi:468`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-aurora.dtsi#L468) — `nvme` disabled. Check live status and nvme handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:25`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L25) — `display` disabled. Check live status and display handoff before enabling providers.

</details>

### J180D

[Hardware and validation](Boards/j180d.md) · 1 speaker · compare J475D

- [ ] **Aura** [`aura:src/display.c:465`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/display.c#L465) (also 1404) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi:161`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi#L161) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:357`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L357) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6022-j180d.dts:163`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6022-j180d.dts#L163) — Check `dcpext0.phys` against j475d (t6022-j475d.dts:88). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:432`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L432) — No matching `pcie0` label. Check alternate bindings before sharing j475d's provider.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t602x-dieX-aurora.dtsi:192`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-dieX-aurora.dtsi#L192) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J274

[Hardware and validation](Boards/j274.md) · 1 speaker · compare J293

- [ ] **Aura** [`aura:rust/src/gpu/initdata.rs:703`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/rust/src/gpu/initdata.rs#L703) — Board ID gate or table. Select by GPU ID and firmware power profile. Check unsupported variants still fail closed.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103-aurora.dtsi:338`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103-aurora.dtsi#L338) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103-pmgr.dtsi:649`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103-pmgr.dtsi#L649) (also 1004) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:630`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103.dtsi#L630) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J375C

[Hardware and validation](Boards/j375c.md) · 1 speaker · compare J314C

- [ ] **Aura** [`aura:rust/src/gpu/initdata.rs:696`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/rust/src/gpu/initdata.rs#L696) — Board ID gate or table. Select by GPU ID and firmware power profile. Check unsupported variants still fail closed.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-die0.dtsi:310`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-die0.dtsi#L310) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:252`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L252) — `resets = <&DIE_NODE(ps_sio)>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-pmgr.dtsi:1296`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-pmgr.dtsi#L1296) (also 1306) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6001-j375c-peripherals.dtsi:27`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6001-j375c-peripherals.dtsi#L27) — Check `dcpext0.phys` against j314c (t600x-j314-j316-aurora.dtsi:97). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:115`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L115) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-j375-aurora.dtsi:76`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-j375-aurora.dtsi#L76) — Check `dcpext1.phys` against j314c (t600x-j314-j316-aurora.dtsi:194). Preserve verified routing and trims.

</details>

### J414S

[Hardware and validation](Boards/j414s.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers · compare J416S

- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/dcp.c:5547`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/dcp.c#L5547) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi:161`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi#L161) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:357`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L357) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:drivers/soc/apple/sbio.rs:1516`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/sbio.rs#L1516) (also 2113) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J473

[Hardware and validation](Boards/j473.md) · 1 speaker · compare J413

- [ ] **Aura** [`aura:src/display.c:461`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/display.c#L461) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1484`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L1484) — `TODO: 1 more CLKREQs` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:2819`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L2819) — `TODO: GPIO unknown` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1021`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L1021) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1064`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L1064) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J475D

[Hardware and validation](Boards/j475d.md) · 1 speaker · reference

- [ ] **Aura** [`aura:src/display.c:465`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/display.c#L465) (also 1404) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi:161`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi#L161) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:357`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L357) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J514C

[Hardware and validation](Boards/j514c.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · reference

- [ ] **Aura** [`aura:src/kboot_t6031.c:17`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_t6031.c#L17) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6031-die0.dtsi:198`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-die0.dtsi#L198) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:116`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L116) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:34`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L34) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi:214`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi#L214) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi:290`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi#L290) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-gpu.dtsi:104`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-gpu.dtsi#L104) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J575C

[Hardware and validation](Boards/j575c.md) · 1 speaker · compare J614C

- [ ] **Aura** [`aura:src/display.c:1453`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/display.c#L1453) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6041-j575c-usbc.dtsi:28`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6041-j575c-usbc.dtsi#L28) — Check `dcpext1.phys` against j614c (t6041-j616c-usbc.dtsi:51). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6041-j616c-usbc-dcpext3.dtsi:83`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6041-j616c-usbc-dcpext3.dtsi#L83) — Check whether disabled `dcpext3` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:28`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L28) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:64`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L64) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-j575-j773-hdmi.dtsi:103`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-j575-j773-hdmi.dtsi#L103) — Check `dcpext0.phys` against j614c (t6041-j616c-hdmi.dtsi:55). Preserve verified routing and trims.

</details>

### J575D

[Hardware and validation](Boards/j575d.md) · 1 speaker

- [ ] **Aura** [`aura:src/kboot_t6031.c:40`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_t6031.c#L40) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6031-die0.dtsi:198`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-die0.dtsi#L198) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi:214`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi#L214) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi:290`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi#L290) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6032-gpu.dtsi:102`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6032-gpu.dtsi#L102) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J614C

[Hardware and validation](Boards/j614c.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · reference

- [ ] **Aura** [`aura:src/kboot_atc.c:1728`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_atc.c#L1728) (also 1729) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6041-j616c-usbc-dcpext3.dtsi:83`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6041-j616c-usbc-dcpext3.dtsi#L83) — Check whether disabled `dcpext3` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:28`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L28) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:64`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L64) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:727`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x.dtsi#L727) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:444`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x.dtsi#L444) — `display` disabled. Check live status and display handoff before enabling providers.

</details>

### J616C

[Hardware and validation](Boards/j616c.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · compare J614C

- [ ] **Aura** [`aura:src/kboot_atc.c:1730`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/kboot_atc.c#L1730) (also 1731) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6041-j616c-usbc-dcpext3.dtsi:83`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6041-j616c-usbc-dcpext3.dtsi#L83) — Check whether disabled `dcpext3` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:28`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L28) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:64`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L64) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:727`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x.dtsi#L727) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:444`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x.dtsi#L444) — `display` disabled. Check live status and display handoff before enabling providers.

</details>

### J616S

[Hardware and validation](Boards/j616s.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · reference

- [ ] **Kernel** [`linux:drivers/power/reset/macsmc-reboot.c:176`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/power/reset/macsmc-reboot.c#L176) — Board ID gate or table. Select the provider by advertised keys and power domains. Verify limits on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:28`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L28) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:64`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L64) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:727`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x.dtsi#L727) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:444`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x.dtsi#L444) — `display` disabled. Check live status and display handoff before enabling providers.

</details>

### J714C

[Hardware and validation](Boards/j714c.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · compare K114C

- [ ] **Aura** [`aura:src/usb.c:226`](https://github.com/aurora-silicon/aura/blob/f4270ab6c6fe3cc8b9eeab2d8e31e7556ecdb4c2/src/usb.c#L226) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-gpu-g17c.dtsi:91`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-gpu-g17c.dtsi#L91) — `gpu` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714c.dts:48`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j714c.dts#L48) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2688`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2688) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2829`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2829) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J716C

[Hardware and validation](Boards/j716c.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · compare K114C

- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/dcp.c:5550`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/dcp.c#L5550) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-gpu-g17c.dtsi:91`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-gpu-g17c.dtsi#L91) — `gpu` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j716c-gpu-panel.dtsi:30`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j716c-gpu-panel.dtsi#L30) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j716c-left-usb4.dtsi:1196`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j716c-left-usb4.dtsi#L1196) — Check `dcpext0.phys` against k114c (t6050-atc3-hdmi.dtsi:79). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2688`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2688) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2829`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2829) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/aurora/chip.rs:1557`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/chip.rs#L1557) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/soc/apple/sleep-t6050.h:5415`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/sleep-t6050.h#L5415) (also 5504) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J716S

[Hardware and validation](Boards/j716s.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · reference

- [ ] **Kernel** [`linux:drivers/power/reset/macsmc-reboot.c:178`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/power/reset/macsmc-reboot.c#L178) — Board ID gate or table. Select the provider by advertised keys and power domains. Verify limits on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714s-j716s-gpu.dtsi:28`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j714s-j716s-gpu.dtsi#L28) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2688`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2688) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2829`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2829) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3462`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3462) — `sgx` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J773S

[Hardware and validation](Boards/j773s.md) · 1 speaker · compare J616S

- [ ] **Disabled** [`linux:arch/arm64/boot/dts/apple/t6040-j773s.dts:121`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6040-j773s.dts#L121) — Speaker card held off. Require a validated protection profile and working sense path. Keep muted until then.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6040-j773s.dts:171`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6040-j773s.dts#L171) — Check `smc.reg` against j616s (t604x.dtsi:1235). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:28`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L28) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:64`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L64) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-j575-j773-hdmi.dtsi:103`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t604x-j575-j773-hdmi.dtsi#L103) — Check `dcpext0.phys` against j616s (t6040-j616s-extdisp-usbc.dtsi:54). Preserve verified routing and trims.

</details>

### J804

[Hardware and validation](Boards/j804.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · reference

- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8152.dtsi:11`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8152.dtsi#L11) — `/` uses `aurora,minimal-boot`. Specify the RAM and CPU park handoff explicitly before retiring minimal boot.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j804.dts:1201`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8152-j804.dts#L1201) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j804.dts:44`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8152-j804.dts#L44) — `display` disabled. Check live status and display handoff before enabling providers.

</details>

### J833CT

[Hardware and validation](Boards/j833ct.md) · LCD (IPS) · 12MP Center Stage · 6 speakers · compare J804

- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8152.dtsi:11`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8152.dtsi#L11) — `/` uses `aurora,minimal-boot`. Specify the RAM and CPU park handoff explicitly before retiring minimal boot.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j804.dts:1173`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8152-j804.dts#L1173) — No matching `dcp` label. Check alternate bindings before sharing j804's provider.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j804.dts:40`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8152-j804.dts#L40) — No matching `display` label. Check alternate bindings before sharing j804's provider.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j873-gpu.dtsi:94`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8152-j873-gpu.dtsi#L94) — No matching `gpu` label. Check alternate bindings before sharing j804's provider.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-peripherals.dtsi:596`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8152-peripherals.dtsi#L596) — `avd` disabled. Check live status and video handoff before enabling providers.

</details>

### J873G

[Hardware and validation](Boards/j873g.md) · 1 speaker · compare J804

- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8152-j873g.dts:22`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8152-j873g.dts#L22) — `/` uses `aurora,minimal-boot`. Specify the RAM and CPU park handoff explicitly before retiring minimal boot.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j804.dts:12`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8152-j804.dts#L12) — Other T8152 peers include `t8152.dtsi`. Check for duplicated SoC resources.

</details>

### K114S

[Hardware and validation](Boards/k114s.md) · tandem OLED (XDR) · 12MP Center Stage · 6 speakers · compare J716S

- [ ] **Kernel** [`linux:drivers/power/reset/macsmc-reboot.c:179`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/power/reset/macsmc-reboot.c#L179) — Board ID gate or table. Select the provider by advertised keys and power domains. Verify limits on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi:29`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi#L29) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114-k116.dtsi:176`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-k114-k116.dtsi#L176) — Check `pcie0.reg` against j716s (t6050-j716s.dts:94). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2688`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2688) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2829`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2829) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3462`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3462) — `sgx` disabled. Check live status and gpu handoff before enabling providers.

</details>

### K116S

[Hardware and validation](Boards/k116s.md) · tandem OLED (XDR) · 12MP Center Stage · 6 speakers · compare J716S

- [ ] **Kernel** [`linux:drivers/power/reset/macsmc-reboot.c:180`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/power/reset/macsmc-reboot.c#L180) — Board ID gate or table. Select the provider by advertised keys and power domains. Verify limits on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi:29`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi#L29) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114-k116.dtsi:176`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-k114-k116.dtsi#L176) — Check `pcie0.reg` against j716s (t6050-j716s.dts:94). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2688`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2688) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2829`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2829) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3462`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3462) — `sgx` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J273A

[Hardware and validation](Boards/j273a.md) · **No primary DTS found**

No scored matches.

### J293

[Hardware and validation](Boards/j293.md) · LCD (IPS) · 720p FaceTime HD · 2 speakers (stereo) · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103-aurora.dtsi:338`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103-aurora.dtsi#L338) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103-pmgr.dtsi:649`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103-pmgr.dtsi#L649) (also 1004) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:630`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103.dtsi#L630) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J314C

[Hardware and validation](Boards/j314c.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-die0.dtsi:310`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-die0.dtsi#L310) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:252`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L252) — `resets = <&DIE_NODE(ps_sio)>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-pmgr.dtsi:1296`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-pmgr.dtsi#L1296) (also 1306) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:115`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L115) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:drivers/soc/apple/sleep.c:13296`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/soc/apple/sleep.c#L13296) (also 13340, 13344) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J314S

[Hardware and validation](Boards/j314s.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-die0.dtsi:310`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-die0.dtsi#L310) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:252`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L252) — `resets = <&DIE_NODE(ps_sio)>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-pmgr.dtsi:1296`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-pmgr.dtsi#L1296) (also 1306) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:115`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L115) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J316C

[Hardware and validation](Boards/j316c.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J314C

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-die0.dtsi:310`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-die0.dtsi#L310) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:252`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L252) — `resets = <&DIE_NODE(ps_sio)>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-pmgr.dtsi:1296`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-pmgr.dtsi#L1296) (also 1306) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:115`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L115) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J316S

[Hardware and validation](Boards/j316s.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J314S

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-die0.dtsi:310`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-die0.dtsi#L310) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:252`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L252) — `resets = <&DIE_NODE(ps_sio)>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-pmgr.dtsi:1296`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-pmgr.dtsi#L1296) (also 1306) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:115`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L115) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J375D

[Hardware and validation](Boards/j375d.md) · 1 speaker

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6002-aurora.dtsi:123`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6002-aurora.dtsi#L123) (also 128) — `TODO: verify` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-die0.dtsi:310`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-die0.dtsi#L310) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:252`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L252) — `resets = <&DIE_NODE(ps_sio)>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-pmgr.dtsi:1296`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-pmgr.dtsi#L1296) (also 1306) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:115`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L115) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi:194`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t600x-dieX-aurora.dtsi#L194) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J413

[Hardware and validation](Boards/j413.md) · LCD (IPS) · 1080p FaceTime HD · 4 speakers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1484`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L1484) — `TODO: 1 more CLKREQs` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:2819`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L2819) — `TODO: GPIO unknown` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1021`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L1021) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1064`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L1064) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J414C

[Hardware and validation](Boards/j414c.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi:161`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi#L161) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:357`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L357) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J415

[Hardware and validation](Boards/j415.md) · LCD (IPS) · 1080p FaceTime HD · 6 speakers · compare J413

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1484`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L1484) — `TODO: 1 more CLKREQs` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:2819`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L2819) — `TODO: GPIO unknown` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1021`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L1021) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1064`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L1064) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J416C

[Hardware and validation](Boards/j416c.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers · compare J414C

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi:161`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi#L161) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:357`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L357) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J416S

[Hardware and validation](Boards/j416s.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi:161`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-common-aurora.dtsi#L161) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:357`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L357) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J433

[Hardware and validation](Boards/j433.md) · LCD (IPS) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122-pmgr.dtsi:211`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-pmgr.dtsi#L211) (also 253) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122.dtsi:282`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122.dtsi#L282) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:123`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L123) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:38`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L38) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-gpu.dtsi:60`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-gpu.dtsi#L60) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J434

[Hardware and validation](Boards/j434.md) · LCD (IPS) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J433

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122-pmgr.dtsi:211`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-pmgr.dtsi#L211) (also 253) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122.dtsi:282`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122.dtsi#L282) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:123`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L123) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:38`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L38) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-gpu.dtsi:60`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-gpu.dtsi#L60) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J456

[Hardware and validation](Boards/j456.md) · LCD (IPS) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J293

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103-aurora.dtsi:338`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103-aurora.dtsi#L338) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103-pmgr.dtsi:649`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103-pmgr.dtsi#L649) (also 1004) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:630`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103.dtsi#L630) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J457

[Hardware and validation](Boards/j457.md) · LCD (IPS) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J293

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103-aurora.dtsi:338`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103-aurora.dtsi#L338) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103-pmgr.dtsi:649`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103-pmgr.dtsi#L649) (also 1004) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:630`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8103.dtsi#L630) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J493

[Hardware and validation](Boards/j493.md) · LCD (IPS) · 720p FaceTime HD · 2 speakers (stereo) · compare J413

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1484`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L1484) — `TODO: 1 more CLKREQs` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:2819`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L2819) — `TODO: GPIO unknown` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1021`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L1021) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1064`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8112.dtsi#L1064) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J504

[Hardware and validation](Boards/j504.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J433

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122-pmgr.dtsi:211`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-pmgr.dtsi#L211) (also 253) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122.dtsi:282`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122.dtsi#L282) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:123`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L123) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:38`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L38) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-gpu.dtsi:60`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8122-gpu.dtsi#L60) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J514M

[Hardware and validation](Boards/j514m.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6031-die0.dtsi:198`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-die0.dtsi#L198) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:116`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L116) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:34`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L34) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi:214`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi#L214) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi:290`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi#L290) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-gpu.dtsi:104`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-gpu.dtsi#L104) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J514S

[Hardware and validation](Boards/j514s.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6030.dtsi:361`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6030.dtsi#L361) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-dcp.dtsi:98`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6030-dcp.dtsi#L98) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-dcp.dtsi:301`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6030-dcp.dtsi#L301) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-dcp.dtsi:31`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6030-dcp.dtsi#L31) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-gpu.dtsi:146`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6030-gpu.dtsi#L146) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J516M

[Hardware and validation](Boards/j516m.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J514M

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6031-die0.dtsi:198`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-die0.dtsi#L198) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:116`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L116) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:34`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L34) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi:214`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi#L214) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi:290`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-dieX-aurora.dtsi#L290) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-gpu.dtsi:104`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6031-gpu.dtsi#L104) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J516S

[Hardware and validation](Boards/j516s.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J514S

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6030.dtsi:361`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6030.dtsi#L361) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-dcp.dtsi:98`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6030-dcp.dtsi#L98) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-dcp.dtsi:301`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6030-dcp.dtsi#L301) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-dcp.dtsi:31`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6030-dcp.dtsi#L31) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-gpu.dtsi:146`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6030-gpu.dtsi#L146) — `gpu` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/apple/afk-cmd.c:103`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/afk-cmd.c#L103) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/afk-epic.c:1018`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/afk-epic.c#L1018) (also 1048, 1060) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/dcp-v27-sleep.c:3269`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/apple/dcp-v27-sleep.c#L3269) (also 3294, 3314) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J623

[Hardware and validation](Boards/j623.md) · LCD (IPS) · 12MP Center Stage · 6 speakers · compare J713

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8132-pmgr.dtsi:200`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-pmgr.dtsi#L200) (also 210) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi:50`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi#L50) — Check `pcie0.reg` against j713 (t8132-aurora.dtsi:1164). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-aurora.dtsi:1112`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-aurora.dtsi#L1112) — `isp` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-aurora.dtsi:468`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-aurora.dtsi#L468) — `nvme` disabled. Check live status and nvme handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:99`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L99) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:25`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L25) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:66`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L66) — Check `dcpext0.apple,pmp-report` against j713 (t8132-dispext-pmp.dtsi:32). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:148`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L148) — Check `dcpext1.apple,pmp-report` against j713 (t8132-dispext-pmp.dtsi:36). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:87`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L87) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:169`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L169) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J624

[Hardware and validation](Boards/j624.md) · LCD (IPS) · 12MP Center Stage · 6 speakers · compare J713

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8132-pmgr.dtsi:200`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-pmgr.dtsi#L200) (also 210) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi:50`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi#L50) — Check `pcie0.reg` against j713 (t8132-aurora.dtsi:1164). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-aurora.dtsi:1112`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-aurora.dtsi#L1112) — `isp` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-aurora.dtsi:468`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-aurora.dtsi#L468) — `nvme` disabled. Check live status and nvme handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:99`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L99) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:25`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L25) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:66`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L66) — Check `dcpext0.apple,pmp-report` against j713 (t8132-dispext-pmp.dtsi:32). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:148`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L148) — Check `dcpext1.apple,pmp-report` against j713 (t8132-dispext-pmp.dtsi:36). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:87`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L87) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:169`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L169) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-j624.dts:331`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-j624.dts#L331) — Check `dcpext0.phys` against j713 (t8132-j713-j715.dtsi:172). Preserve verified routing and trims.

</details>

### J704

[Hardware and validation](Boards/j704.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-display.dtsi:80`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-display.dtsi#L80) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j704-hdmi.dtsi:230`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-j704-hdmi.dtsi#L230) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j704-usbc-display.dtsi:123`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-j704-usbc-display.dtsi#L123) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/aurora/chip.rs:1561`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/chip.rs#L1561) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J773G

[Hardware and validation](Boards/j773g.md) · 1 speaker · compare J713

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8132-pmgr.dtsi:200`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-pmgr.dtsi#L200) (also 210) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi:50`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi#L50) — Check `pcie0.reg` against j713 (t8132-aurora.dtsi:1164). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-aurora.dtsi:468`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-aurora.dtsi#L468) — `nvme` disabled. Check live status and nvme handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:87`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L87) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:169`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L169) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-j773g.dts:288`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-j773g.dts#L288) — Check `dcpext0.phys` against j713 (t8132-j713-j715.dtsi:172). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-j773g.dts:337`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8132-j773g.dts#L337) — Check `dcpext1.phys` against j713 (t8132-j713-j715.dtsi:227). Preserve verified routing and trims.

</details>

### J775C

[Hardware and validation](Boards/j775c.md) · 1 speaker · compare K114C

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-gpu-g17c.dtsi:91`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-gpu-g17c.dtsi#L91) — `gpu` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775c.dts:651`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j775c.dts#L651) — Check `dcpext0.phys` against k114c (t6050-atc3-hdmi.dtsi:79). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775c.dts:103`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j775c.dts#L103) — Check `pcie0.reg` against k114c (t6050-k114-k116.dtsi:176). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2829`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2829) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J775D

[Hardware and validation](Boards/j775d.md) · 1 speaker

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775d-front-display.dtsi:178`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j775d-front-display.dtsi#L178) — Check whether disabled `dcpext5` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775d-front-display.dtsi:241`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j775d-front-display.dtsi#L241) — Check whether disabled `dcpext6` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775d-front-display.dtsi:304`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j775d-front-display.dtsi#L304) — Check whether disabled `dcpext7` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2829`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2829) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3462`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3462) — `sgx` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/aurora/chip.rs:1558`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/chip.rs#L1558) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J813

[Hardware and validation](Boards/j813.md) · LCD (IPS) · 12MP Center Stage · 4 speakers · compare J704

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-display.dtsi:80`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-display.dtsi#L80) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:82`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L82) — Check `dcpext0.phys` against j704 (t8142-j704-usbc-display.dtsi:117). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:150`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L150) — Check `dcpext1.phys` against j704 (t8142-j704-hdmi.dtsi:223). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:87`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L87) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:155`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L155) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-nvme.dtsi:92`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-nvme.dtsi#L92) — Check `nvme.reg` against j704 (t8142-j704.dts:379). Preserve verified routing and trims.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/buffer.rs:714`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/g17/buffer.rs#L714) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/fw/m5/compute.rs:43`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/g17/fw/m5/compute.rs#L43) (also 79, 85, 118, 171) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/fw/m5/initdata.rs:4332`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/g17/fw/m5/initdata.rs#L4332) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/fw/m5/pool.rs:45`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/g17/fw/m5/pool.rs#L45) (also 125, 396, 405) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/fw/m5/render_registers.rs:465`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/g17/fw/m5/render_registers.rs#L465) (also 471, 474, 503, 536, 667, 672) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/initdata.rs:491`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/g17/initdata.rs#L491) (also 673) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/mod.rs:3006`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/g17/mod.rs#L3006) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/queue/compute.rs:3640`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/g17/queue/compute.rs#L3640) (also 3652, 3813, 3903) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/queue/render.rs:967`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/g17/queue/render.rs#L967) (also 1231, 1232, 1270, 1297, 1364, 1452, 1500) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/queue/render/publication.rs:71`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/g17/queue/render/publication.rs#L71) (also 118, 124) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/runtime/render.rs:984`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/g17/runtime/render.rs#L984) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/runtime/render/pools.rs:170`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/g17/runtime/render/pools.rs#L170) (also 363) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/regs.rs:737`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/asahi/regs.rs#L737) (also 750, 771, 781, 795) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/abi.rs:361`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/abi.rs#L361) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/chip.rs:1560`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/chip.rs#L1560) (also 1887, 1925) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/cmd.rs:456`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/cmd.rs#L456) (also 470, 637, 642, 644, 735, 748, 3386, 3399, 3499, 3534, 3618, 3721, 3882) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/driver.rs:634`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/driver.rs#L634) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/fw/boot.rs:38`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/fw/boot.rs#L38) (also 1016, 1428, 1447, 1527, 1591) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/fw/debugfs.rs:40`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/fw/debugfs.rs#L40) (also 252) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/fw/pm.rs:49`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/fw/pm.rs#L49) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/fw/recovery.rs:1473`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/fw/recovery.rs#L1473) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/fw/sksm.rs:129`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/fw/sksm.rs#L129) (also 155, 878, 884) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/fw/submit.rs:1232`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/fw/submit.rs#L1232) (also 1387, 1711) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/initdata.rs:1123`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/initdata.rs#L1123) (also 1127, 1230, 1250, 1267, 1517, 1520, 1527, 1534, 1542, 1549, 1556, 1563, 1570, 1578, 1579, 1584, 1690, 1697, 1816, 1831) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/queue/doorbell.rs:119`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/queue/doorbell.rs#L119) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/queue/prepare.rs:206`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/queue/prepare.rs#L206) (also 229, 263) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/queue/sksm_compute.rs:1420`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/queue/sksm_compute.rs#L1420) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/queue/sksm_layout.rs:1128`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/queue/sksm_layout.rs#L1128) (also 1220, 1239, 1263, 1369, 1454) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/queue/sksm_render.rs:1674`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/queue/sksm_render.rs#L1674) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/queue/submit_sksm.rs:14`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/queue/submit_sksm.rs#L14) (also 161, 197, 266, 289, 305, 316, 356, 378, 624, 625, 669, 931, 1016, 1062, 1094, 1180) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/resources.rs:795`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/resources.rs#L795) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/template.rs:384`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/gpu/drm/aurora/template.rs#L384) (also 425) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/mfd/macsmc.c:2228`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/drivers/mfd/macsmc.c#L2228) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J815

[Hardware and validation](Boards/j815.md) · LCD (IPS) · 12MP Center Stage · 6 speakers · compare J704

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-display.dtsi:80`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-display.dtsi#L80) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:82`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L82) — Check `dcpext0.phys` against j704 (t8142-j704-usbc-display.dtsi:117). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:150`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L150) — Check `dcpext1.phys` against j704 (t8142-j704-hdmi.dtsi:223). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:87`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L87) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:155`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L155) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-nvme.dtsi:92`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t8142-nvme.dtsi#L92) — Check `nvme.reg` against j704 (t8142-j704.dts:379). Preserve verified routing and trims.

</details>

### J873S

[Hardware and validation](Boards/j873s.md) · 1 speaker · compare J716S

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j873s.dts:87`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-j873s.dts#L87) — Check `pcie0.reg` against j716s (t6050-j716s.dts:94). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3459`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3459) — Check `sgx.power-domains` against j716s (t6050-pmp.dtsi:57). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2829`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2829) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3462`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3462) — `sgx` disabled. Check live status and gpu handoff before enabling providers.

</details>

### K114C

[Hardware and validation](Boards/k114c.md) · tandem OLED (XDR) · 12MP Center Stage · 6 speakers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi:29`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi#L29) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2688`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2688) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2829`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2829) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3462`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3462) — `sgx` disabled. Check live status and gpu handoff before enabling providers.

</details>

### K116C

[Hardware and validation](Boards/k116c.md) · tandem OLED (XDR) · 12MP Center Stage · 6 speakers · compare K114C

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi:29`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi#L29) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2688`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2688) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2829`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2829) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3462`](https://github.com/aurora-silicon/linux/blob/08d704a851dae8df658448090a7a5e77ee97442c/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3462) — `sgx` disabled. Check live status and gpu handoff before enabling providers.

</details>
