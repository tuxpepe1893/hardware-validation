# Board standardization Wall of Shame

Pick a checkbox, follow the source at the pinned revision, then check the board’s validation evidence. Scores count cleanup sites. See the validation pages for hardware support.

Sources are [Linux `84154e18049a5fda187b7aef2567743860c7f4d3`](https://github.com/aurora-silicon/linux/tree/84154e18049a5fda187b7aef2567743860c7f4d3), [Aura `a036a11aca71988f3496553a196413a367227bd7`](https://github.com/aurora-silicon/aura/tree/a036a11aca71988f3496553a196413a367227bd7), [Mesa `e20cd7a4cf24e5de65bc0ffa4efc2d76a56f4ab3`](https://github.com/aurora-silicon/mesa/tree/e20cd7a4cf24e5de65bc0ffa4efc2d76a56f4ab3). See [scope and regeneration](docs/board-audit.md).

Follow the J713 cleanup. [Find the radio by its PCIe mapping](https://github.com/aurora-silicon/linux/commit/bc931ac277) and [MTP by its IOMMU link](https://github.com/aurora-silicon/linux/commit/1e248a479b). Keep stream, IRQ, ownership and firmware checks. [Leave palm policy to the classifier](https://github.com/aurora-silicon/linux/commit/13c62a0270f6) and keep physical units in DT.

## Ranked cleanup queue

**Outside DT · 59** board-specific code targets. **Device tree · 16** inconsistencies including disabled devices. [Burn-down history](wall_of_shame_history.json)

| Board | SoC | Total | DT | Kernel quirks | Aura | Disabled | Mesa |
|---|---|---:|---:|---:|---:|---:|---:|
| [J613](#j613) | T8122 | 22 | 1 | 11 | 10 | 0 | 0 |
| [J714S](#j714s) | T6050 | 6 | 0 | 6 | 0 | 0 | 0 |
| [J713](#j713) | T8132 | 5 | 2 | 2 | 1 | 0 | 0 |
| [J614S](#j614s) | T6040 | 4 | 0 | 1 | 3 | 0 | 0 |
| [J775C](#j775c) | T6050 | 4 | 4 | 0 | 0 | 0 | 0 |
| [J615](#j615) | T8122 | 3 | 1 | 1 | 1 | 0 | 0 |
| [J474S](#j474s) | T6020 | 2 | 0 | 0 | 2 | 0 | 0 |
| [J475C](#j475c) | T6021 | 2 | 0 | 0 | 2 | 0 | 0 |
| [J516C](#j516c) | T6031 | 2 | 0 | 0 | 2 | 0 | 0 |
| [J604](#j604) | T8132 | 2 | 2 | 0 | 0 | 0 | 0 |
| [J700](#j700) | T8140 | 2 | 0 | 2 | 0 | 0 | 0 |
| [J715](#j715) | T8132 | 2 | 2 | 0 | 0 | 0 | 0 |
| [J180D](#j180d) | T6022 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J274](#j274) | T8103 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J375C](#j375c) | T6001 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J473](#j473) | T8112 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J475D](#j475d) | T6022 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J514C](#j514c) | T6031 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J575C](#j575c) | T6041 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J575D](#j575d) | T6032 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J614C](#j614c) | T6041 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J616C](#j616c) | T6041 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J616S](#j616s) | T6040 | 1 | 0 | 1 | 0 | 0 | 0 |
| [J714C](#j714c) | T6050 | 1 | 0 | 0 | 1 | 0 | 0 |
| [J716S](#j716s) | T6050 | 1 | 0 | 1 | 0 | 0 | 0 |
| [J773S](#j773s) | T6040 | 1 | 0 | 0 | 0 | 1 | 0 |
| [J804](#j804) | T8152 | 1 | 1 | 0 | 0 | 0 | 0 |
| [J833CT](#j833ct) | T8152 | 1 | 1 | 0 | 0 | 0 | 0 |
| [J873G](#j873g) | T8152 | 1 | 1 | 0 | 0 | 0 | 0 |
| [K114S](#k114s) | T6050 | 1 | 0 | 1 | 0 | 0 | 0 |
| [K116S](#k116s) | T6050 | 1 | 0 | 1 | 0 | 0 | 0 |
| [J273A](#j273a) | T8027 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J293](#j293) | T8103 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J313](#j313) | T8103 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J314C](#j314c) | T6001 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J314S](#j314s) | T6000 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J316C](#j316c) | T6001 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J316S](#j316s) | T6000 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J375D](#j375d) | T6002 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J413](#j413) | T8112 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J414C](#j414c) | T6021 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J414S](#j414s) | T6020 | 0 | 0 | 0 | 0 | 0 | 0 |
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
| [J716C](#j716c) | T6050 | 0 | 0 | 0 | 0 | 0 | 0 |
| [J773G](#j773g) | T8132 | 0 | 0 | 0 | 0 | 0 | 0 |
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

- [ ] **Aura** [`aura:src/kboot.c:6784`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot.c#L6784) — Board-specific binding `apple,j613-25g83-dcpext-handoff`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot.c:6972`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot.c#L6972) (also 7049) — Board-specific binding `apple,j613-25g83-mapping-handoff`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot_display_handoff.c:2565`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_display_handoff.c#L2565) — Board-specific binding `apple,j613-25g83-display-clock-adt`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot_display_handoff.c:385`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_display_handoff.c#L385) — Board-specific binding `apple,j613-25g83-mapping-handoff`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot_display_handoff.c:402`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_display_handoff.c#L402) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot_gpu.c:5604`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_gpu.c#L5604) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot_gpu26.c:776`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_gpu26.c#L776) — Board-specific binding `apple,j613-25g83-gpu-handoff`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/kboot_gpu26.c:744`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_gpu26.c#L744) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/payload_profile.h:22`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/payload_profile.h#L22) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Aura** [`aura:src/t8122_25g83.h:29`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/t8122_25g83.h#L29) — Board ID gate or table. Validate the handoff record format and DCP firmware before activating the profile.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8122-j613-dcp-25g83.dtsi:13`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-j613-dcp-25g83.dtsi#L13) — `dcp` uses `apple,j613-25g83-profile`. Describe the required capability in a shared binding and keep old DTBs working.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/dcp.h:278`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/dcp.h#L278) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613-25g83.h:12`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/j613-25g83.h#L12) — Board-specific binding `apple,j613-25g83-mapping-handoff`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:51`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/j613_dcp_activate.c#L51) (also 450, 621) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:504`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/j613_dcp_activate.c#L504) (also 505) — Board-specific binding `apple,j613-25g83-dcpext-boot-state`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:437`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/j613_dcp_activate.c#L437) — Board-specific binding `apple,j613-25g83-dcpext-handoff`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:639`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/j613_dcp_activate.c#L639) (also 640) — Board-specific binding `apple,j613-25g83-display-clock-adt`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:43`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/j613_dcp_activate.c#L43) (also 54, 107) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/soc/apple/display-gate.c:4501`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/soc/apple/display-gate.c#L4501) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/soc/apple/j613-display.c:68`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/soc/apple/j613-display.c#L68) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.
- [ ] **Kernel** [`linux:drivers/soc/apple/j613-display.c:69`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/soc/apple/j613-display.c#L69) — Board-specific binding `apple,j613-25g83-profile`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/soc/apple/profile.rs:1184`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/soc/apple/profile.rs#L1184) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122-pmgr.dtsi:212`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-pmgr.dtsi#L212) (also 257) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122.dtsi:668`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122.dtsi#L668) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:123`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L123) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:38`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L38) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-gpu.dtsi:60`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-gpu.dtsi#L60) — `gpu` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/apple/iomfb_v26_6.c:979`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/iomfb_v26_6.c#L979) (also 981, 984) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/j613-25g83.h:21`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/j613-25g83.h#L21) (also 32) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:95`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/j613_dcp_activate.c#L95) (also 121, 125, 177, 194, 386, 499, 623, 642, 658, 662) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/soc/apple/j613-display.c:34`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/soc/apple/j613-display.c#L34) (also 88, 127, 129, 131, 136, 143, 161, 162) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/soc/apple/sep.rs:1464`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/soc/apple/sep.rs#L1464) (also 1517, 1529) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/usb/typec/tipd/core.c:3816`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/usb/typec/tipd/core.c#L3816) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`aura:src/t8122_25g83.h:31`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/t8122_25g83.h#L31) (also 33) — Aura board-named branch. Confirm it tests a capability before renaming.

</details>

### J714S

[Hardware and validation](Boards/j714s.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · compare J716S

- [ ] **Kernel** [`linux:drivers/pci/controller/pcie-apple-cio.c:232`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/pci/controller/pcie-apple-cio.c#L232) (also 244) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.
- [ ] **Kernel** [`linux:drivers/phy/apple/atc-t6050-dp.c:1800`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/phy/apple/atc-t6050-dp.c#L1800) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.
- [ ] **Kernel** [`linux:drivers/power/reset/macsmc-reboot.c:177`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/power/reset/macsmc-reboot.c#L177) — Board ID gate or table. Select the provider by advertised keys and power domains. Verify limits on a sibling.
- [ ] **Kernel** [`linux:drivers/thunderbolt/apple.c:4026`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/thunderbolt/apple.c#L4026) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.
- [ ] **Kernel** [`linux:drivers/thunderbolt/tb-cio-sleep.c:405`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/thunderbolt/tb-cio-sleep.c#L405) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.
- [ ] **Kernel** [`linux:drivers/usb/dwc3/dwc3-apple.c:676`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/usb/dwc3/dwc3-apple.c#L676) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-atc0.dtsi:125`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-atc0.dtsi#L125) — `usb_drd0` disabled. Check live status and usb handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714s-display.dtsi:39`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j714s-display.dtsi#L39) — Check `dcpext1.phys` against j716s (t6050-atc3-hdmi.dtsi:79). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714s-j716s-gpu.dtsi:28`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j714s-j716s-gpu.dtsi#L28) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714s.dts:86`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j714s.dts#L86) — Check `pcie0.reg` against j716s (t6050-j716s.dts:96). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714s.dts:460`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j714s.dts#L460) — Check `sgx.power-domains` against j716s (t6050-peripherals.dtsi:3458). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714s.dts:304`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j714s.dts#L304) — Check whether disabled `usb_drd3` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2692`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2692) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2833`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2833) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3461`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3461) — `sgx` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/apple/afk.c:2230`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/afk.c#L2230) (also 2965) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/dcp.c:2223`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/dcp.c#L2223) (also 7379, 11628, 11661) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/iomfb_template.c:5243`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/iomfb_template.c#L5243) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/iomfb_v27.c:735`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/iomfb_v27.c#L735) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J713

[Hardware and validation](Boards/j713.md) · LCD (IPS) · 12MP Center Stage · 4 speakers · reference

- [ ] **Aura** [`aura:src/kboot.c:9488`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot.c#L9488) (also 9498) — Board-specific binding `apple,j713-inherited-mappings`. Use a capability binding with legacy read support.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8132-laptop.dtsi:96`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-laptop.dtsi#L96) — `dcp` uses `apple,j713-native-piodma`. Describe the required capability in a shared binding and keep old DTBs working.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8132-laptop.dtsi:97`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-laptop.dtsi#L97) — `dcp` uses `apple,j713-native-scanout`. Describe the required capability in a shared binding and keep old DTBs working.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/iomfb_m4.c:883`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/iomfb_m4.c#L883) — Board-specific binding `apple,j713-inherited-mappings`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/iommu/apple-dart-dcp.h:816`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/iommu/apple-dart-dcp.h#L816) — Board-specific binding `apple,j713-inherited-mappings`. Use a capability binding with legacy read support.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8132-pmgr.dtsi:202`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-pmgr.dtsi#L202) (also 214) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:25`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L25) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132.dtsi:1411`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132.dtsi#L1411) — `isp` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132.dtsi:487`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132.dtsi#L487) — `nvme` disabled. Check live status and nvme handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/apple/iomfb_m4.c:441`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/iomfb_m4.c#L441) (also 446, 3263) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/iommu/apple-dart-dcp.h:820`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/iommu/apple-dart-dcp.h#L820) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/iommu/apple-dart.c:718`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/iommu/apple-dart.c#L718) (also 5364, 7997, 8026, 8165, 8168, 8300, 8928, 11034) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/soc/apple/pmp-display.c:225`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/soc/apple/pmp-display.c#L225) (also 241, 243, 250, 258, 270, 322, 517, 523, 529, 535, 541, 547, 553) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`aura:src/dapf.c:905`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/dapf.c#L905) — Aura board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`aura:src/kboot.c:6905`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot.c#L6905) (also 6909, 9242, 9728, 9911, 13191, 16267, 16425, 16432) — Aura board-named branch. Confirm it tests a capability before renaming.

</details>

### J614S

[Hardware and validation](Boards/j614s.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · compare J616S

- [ ] **Aura** [`aura:src/display.c:1392`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/display.c#L1392) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.
- [ ] **Aura** [`aura:src/kboot.c:12936`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot.c#L12936) (also 12937, 16066, 16067, 16487, 16488) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.
- [ ] **Aura** [`aura:src/kboot_atc.c:1791`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_atc.c#L1791) (also 1792) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.
- [ ] **Kernel** [`linux:drivers/power/reset/macsmc-reboot.c:175`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/power/reset/macsmc-reboot.c#L175) — Board ID gate or table. Select the provider by advertised keys and power domains. Verify limits on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6040-j614s.dts:78`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6040-j614s.dts#L78) — `isp` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:28`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L28) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:64`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L64) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:727`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x.dtsi#L727) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:444`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x.dtsi#L444) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`aura:src/kboot_atc.c:1327`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_atc.c#L1327) (also 1357, 1432, 1451, 1754) — Aura board-named branch. Confirm it tests a capability before renaming.

</details>

### J775C

[Hardware and validation](Boards/j775c.md) · 1 speaker · compare J716C

- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t6050-j775c.dts:3236`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775c.dts#L3236) — Identical `avd` properties at `t6050-peripherals.dtsi:51`. Share the common definition and diff both DTBs.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t6050-j775c.dts:703`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775c.dts#L703) — Identical `nvme` properties at `t6050-die0.dtsi:187`. Share the common definition and diff both DTBs.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t6050-j775c.dts:592`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775c.dts#L592) — Identical `smc` properties at `t6050-die0.dtsi:92`. Share the common definition and diff both DTBs.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t6050-j775c.dts:22`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775c.dts#L22) — No base SoC include. Extract common blocks incrementally, preserving installed loader paths and resource names.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j716c.dts:332`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j716c.dts#L332) — Other T6050 peers include `t6050-peripherals.dtsi`. Check for duplicated SoC resources.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775c.dts:896`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775c.dts#L896) — Check `dcpext0.phys` against j716c (t6050-j716c-left-usb4.dtsi:1193). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775c.dts:5919`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775c.dts#L5919) — Check `pcie0.reg` against j716c (t6050-j716c.dts:91). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775c.dts:3344`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775c.dts#L3344) — Check `usb_drd0.phys` against j716c (t6050-j716c-left-usb4.dtsi:1237). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775c.dts:901`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775c.dts#L901) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775c.dts:3427`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775c.dts#L3427) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775c.dts:5520`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775c.dts#L5520) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J615

[Hardware and validation](Boards/j615.md) · LCD (IPS) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J433

- [ ] **Aura** [`aura:src/t8122_25g83.h:30`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/t8122_25g83.h#L30) — Board ID gate or table. Validate the handoff record format and DCP firmware before activating the profile.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8122-j613-dcp-25g83.dtsi:13`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-j613-dcp-25g83.dtsi#L13) — `dcp` uses `apple,j613-25g83-profile`. Describe the required capability in a shared binding and keep old DTBs working.
- [ ] **Kernel** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:46`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/j613_dcp_activate.c#L46) (also 621) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122-pmgr.dtsi:212`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-pmgr.dtsi#L212) (also 257) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122.dtsi:668`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122.dtsi#L668) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:123`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L123) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:38`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L38) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-gpu.dtsi:60`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-gpu.dtsi#L60) — `gpu` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/apple/j613-25g83.h:21`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/j613-25g83.h#L21) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/apple/j613_dcp_activate.c:48`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/j613_dcp_activate.c#L48) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`aura:src/t8122_25g83.h:31`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/t8122_25g83.h#L31) — Aura board-named branch. Confirm it tests a capability before renaming.

</details>

### J474S

[Hardware and validation](Boards/j474s.md) · 1 speaker · compare J414S

- [ ] **Aura** [`aura:rust/src/gpu/initdata.rs:705`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/rust/src/gpu/initdata.rs#L705) — Board ID gate or table. Select by GPU ID and firmware power profile. Check unsupported variants still fail closed.
- [ ] **Aura** [`aura:src/display.c:435`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/display.c#L435) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common.dtsi:604`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-common.dtsi#L604) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:1038`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L1038) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6020-j474s.dts:113`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6020-j474s.dts#L113) — Check `dcpext0.phys` against j414s (t602x-j414-j416.dtsi:107). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t602x-j474-j475.dtsi:104`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-j474-j475.dtsi#L104) — Check `dcpext1.phys` against j414s (t602x-j414-j416.dtsi:191). Preserve verified routing and trims.

</details>

### J475C

[Hardware and validation](Boards/j475c.md) · 1 speaker · compare J414C

- [ ] **Aura** [`aura:rust/src/gpu/initdata.rs:696`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/rust/src/gpu/initdata.rs#L696) — Board ID gate or table. Select by GPU ID and firmware power profile. Check unsupported variants still fail closed.
- [ ] **Aura** [`aura:src/display.c:435`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/display.c#L435) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common.dtsi:604`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-common.dtsi#L604) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:1038`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L1038) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6021-j475c.dts:115`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6021-j475c.dts#L115) — Check `dcpext0.phys` against j414c (t602x-j414-j416.dtsi:107). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t602x-j474-j475.dtsi:104`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-j474-j475.dtsi#L104) — Check `dcpext1.phys` against j414c (t602x-j414-j416.dtsi:191). Preserve verified routing and trims.

</details>

### J516C

[Hardware and validation](Boards/j516c.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J514C

- [ ] **Aura** [`aura:src/kboot.c:437`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot.c#L437) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.
- [ ] **Aura** [`aura:src/kboot_t6031.c:18`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_t6031.c#L18) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6031-die0.dtsi:789`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-die0.dtsi#L789) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:116`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L116) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:34`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L34) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX.dtsi:275`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dieX.dtsi#L275) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX.dtsi:384`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dieX.dtsi#L384) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-gpu.dtsi:104`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-gpu.dtsi#L104) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J604

[Hardware and validation](Boards/j604.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · compare J713

- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8132-laptop.dtsi:96`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-laptop.dtsi#L96) — `dcp` uses `apple,j713-native-piodma`. Describe the required capability in a shared binding and keep old DTBs working.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8132-laptop.dtsi:97`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-laptop.dtsi#L97) — `dcp` uses `apple,j713-native-scanout`. Describe the required capability in a shared binding and keep old DTBs working.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8132-pmgr.dtsi:202`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-pmgr.dtsi#L202) (also 214) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi:50`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi#L50) — Check `pcie0.reg` against j713 (t8132.dtsi:1463). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:25`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L25) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:66`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L66) — Check `dcpext0.apple,pmp-report` against j713 (t8132-j713-j715.dtsi:538). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:148`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L148) — Check `dcpext1.apple,pmp-report` against j713 (t8132-j713-j715.dtsi:542). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-j604.dts:629`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-j604.dts#L629) — Check `dcpext0.phys` against j713 (t8132-j713-j715.dtsi:172). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-j604.dts:694`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-j604.dts#L694) — Check `dcpext1.phys` against j713 (t8132-j713-j715.dtsi:227). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132.dtsi:1411`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132.dtsi#L1411) — `isp` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132.dtsi:487`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132.dtsi#L487) — `nvme` disabled. Check live status and nvme handoff before enabling providers.

</details>

### J700

[Hardware and validation](Boards/j700.md) · LCD (IPS) · 1080p FaceTime HD · 2 speakers (stereo)

- [ ] **Kernel** [`linux:drivers/hid/hid-magicmouse.c:3384`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/hid/hid-magicmouse.c#L3384) (also 4411) — Board-specific binding `apple,j700-multitouch`. Use a capability binding with legacy read support.
- [ ] **Kernel** [`linux:drivers/soc/apple/dt.rs:507`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/soc/apple/dt.rs#L507) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8140.dtsi:1751`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8140.dtsi#L1751) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/apple/dptxep.c:1300`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/dptxep.c#L1300) (also 1334, 1425, 1427, 1433) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/chip.rs:1558`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/chip.rs#L1558) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/phy/apple/atc-t8140-dp.h:192`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/phy/apple/atc-t8140-dp.h#L192) (also 494) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/phy/apple/atc.c:2639`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/phy/apple/atc.c#L2639) (also 2726, 2757, 2821) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/soc/apple/dt.rs:501`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/soc/apple/dt.rs#L501) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`aura:src/kboot_atc.c:609`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_atc.c#L609) (also 689, 746, 750, 755, 758, 761, 764, 777, 791, 794, 795, 799) — Aura board-named branch. Confirm it tests a capability before renaming.

</details>

### J715

[Hardware and validation](Boards/j715.md) · LCD (IPS) · 12MP Center Stage · 6 speakers · compare J713

- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8132-laptop.dtsi:96`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-laptop.dtsi#L96) — `dcp` uses `apple,j713-native-piodma`. Describe the required capability in a shared binding and keep old DTBs working.
- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8132-laptop.dtsi:97`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-laptop.dtsi#L97) — `dcp` uses `apple,j713-native-scanout`. Describe the required capability in a shared binding and keep old DTBs working.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8132-pmgr.dtsi:202`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-pmgr.dtsi#L202) (also 214) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:25`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L25) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132.dtsi:1411`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132.dtsi#L1411) — `isp` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132.dtsi:487`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132.dtsi#L487) — `nvme` disabled. Check live status and nvme handoff before enabling providers.

</details>

### J180D

[Hardware and validation](Boards/j180d.md) · 1 speaker · compare J475D

- [ ] **Aura** [`aura:src/display.c:437`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/display.c#L437) (also 1339) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common.dtsi:604`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-common.dtsi#L604) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:1038`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L1038) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6022-j180d.dts:161`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6022-j180d.dts#L161) — Check `dcpext0.phys` against j475d (t6022-j475d.dts:85). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t602x-dieX.dtsi:300`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-dieX.dtsi#L300) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t602x-pcie.dtsi:11`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-pcie.dtsi#L11) — No matching `pcie0` label. Check alternate bindings before sharing j475d's provider.

</details>

### J274

[Hardware and validation](Boards/j274.md) · 1 speaker · compare J293

- [ ] **Aura** [`aura:rust/src/gpu/initdata.rs:703`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/rust/src/gpu/initdata.rs#L703) — Board ID gate or table. Select by GPU ID and firmware power profile. Check unsupported variants still fail closed.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:976`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8103.dtsi#L976) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:1019`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8103.dtsi#L1019) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J375C

[Hardware and validation](Boards/j375c.md) · 1 speaker · compare J314C

- [ ] **Aura** [`aura:rust/src/gpu/initdata.rs:696`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/rust/src/gpu/initdata.rs#L696) — Board ID gate or table. Select by GPU ID and firmware power profile. Check unsupported variants still fail closed.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-die0.dtsi:962`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-die0.dtsi#L962) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:387`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L387) — `resets = <&DIE_NODE(ps_sio)>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6001-j375c-peripherals.dtsi:27`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6001-j375c-peripherals.dtsi#L27) — Check `dcpext0.phys` against j314c (t600x-j314-j316.dtsi:135). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:132`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L132) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-j375.dtsi:110`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-j375.dtsi#L110) — Check `dcpext1.phys` against j314c (t600x-j314-j316.dtsi:232). Preserve verified routing and trims.

</details>

### J473

[Hardware and validation](Boards/j473.md) · 1 speaker · compare J413

- [ ] **Aura** [`aura:src/display.c:433`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/display.c#L433) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1484`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L1484) — `TODO: 1 more CLKREQs` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:2819`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L2819) — `TODO: GPIO unknown` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1021`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L1021) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1064`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L1064) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J475D

[Hardware and validation](Boards/j475d.md) · 1 speaker · reference

- [ ] **Aura** [`aura:src/display.c:437`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/display.c#L437) (also 1339) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common.dtsi:604`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-common.dtsi#L604) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:1038`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L1038) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J514C

[Hardware and validation](Boards/j514c.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · reference

- [ ] **Aura** [`aura:src/kboot_t6031.c:17`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_t6031.c#L17) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6031-die0.dtsi:789`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-die0.dtsi#L789) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:116`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L116) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:34`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L34) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX.dtsi:275`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dieX.dtsi#L275) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX.dtsi:384`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dieX.dtsi#L384) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-gpu.dtsi:104`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-gpu.dtsi#L104) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J575C

[Hardware and validation](Boards/j575c.md) · 1 speaker · compare J614C

- [ ] **Aura** [`aura:src/display.c:1388`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/display.c#L1388) — Board ID gate or table. Match the DCP route and firmware profile. Test takeover and fallback.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6041-j575c-usbc.dtsi:28`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6041-j575c-usbc.dtsi#L28) — Check `dcpext1.phys` against j614c (t6041-j616c-usbc.dtsi:51). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6041-j616c-usbc-dcpext3.dtsi:83`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6041-j616c-usbc-dcpext3.dtsi#L83) — Check whether disabled `dcpext3` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:28`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L28) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:64`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L64) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-j575-j773-hdmi.dtsi:103`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-j575-j773-hdmi.dtsi#L103) — Check `dcpext0.phys` against j614c (t6041-j616c-hdmi.dtsi:55). Preserve verified routing and trims.

</details>

### J575D

[Hardware and validation](Boards/j575d.md) · 1 speaker

- [ ] **Aura** [`aura:src/kboot_t6031.c:40`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_t6031.c#L40) — Board ID gate or table. Match the device capability or firmware interface. Test both sides of the gate.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6031-die0.dtsi:789`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-die0.dtsi#L789) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX.dtsi:275`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dieX.dtsi#L275) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX.dtsi:384`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dieX.dtsi#L384) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6032-gpu.dtsi:102`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6032-gpu.dtsi#L102) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J614C

[Hardware and validation](Boards/j614c.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · reference

- [ ] **Aura** [`aura:src/kboot_atc.c:1728`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_atc.c#L1728) (also 1729) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6041-j616c-usbc-dcpext3.dtsi:83`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6041-j616c-usbc-dcpext3.dtsi#L83) — Check whether disabled `dcpext3` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:28`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L28) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:64`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L64) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:727`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x.dtsi#L727) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:444`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x.dtsi#L444) — `display` disabled. Check live status and display handoff before enabling providers.

</details>

### J616C

[Hardware and validation](Boards/j616c.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · compare J614C

- [ ] **Aura** [`aura:src/kboot_atc.c:1730`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/kboot_atc.c#L1730) (also 1731) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6041-j616c-usbc-dcpext3.dtsi:83`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6041-j616c-usbc-dcpext3.dtsi#L83) — Check whether disabled `dcpext3` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:28`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L28) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:64`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L64) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:727`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x.dtsi#L727) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:444`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x.dtsi#L444) — `display` disabled. Check live status and display handoff before enabling providers.

</details>

### J616S

[Hardware and validation](Boards/j616s.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · reference

- [ ] **Kernel** [`linux:drivers/power/reset/macsmc-reboot.c:176`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/power/reset/macsmc-reboot.c#L176) — Board ID gate or table. Select the provider by advertised keys and power domains. Verify limits on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:28`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L28) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:64`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L64) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:727`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x.dtsi#L727) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x.dtsi:444`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x.dtsi#L444) — `display` disabled. Check live status and display handoff before enabling providers.

</details>

### J714C

[Hardware and validation](Boards/j714c.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · compare J716C

- [ ] **Aura** [`aura:src/usb.c:226`](https://github.com/aurora-silicon/aura/blob/a036a11aca71988f3496553a196413a367227bd7/src/usb.c#L226) — Board ID gate or table. Select the port by PHY and controller links. Verify attach and sleep on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-atc3-hdmi.dtsi:79`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-atc3-hdmi.dtsi#L79) — Check `dcpext0.phys` against j716c (t6050-j716c-left-usb4.dtsi:1193). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-gpu-g17c.dtsi:91`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-gpu-g17c.dtsi#L91) — `gpu` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714c.dts:418`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j714c.dts#L418) — Check `gpu.power-domains` against j716c (t6050-gpu-g17c.dtsi:78). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714c.dts:48`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j714c.dts#L48) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2692`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2692) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2833`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2833) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J716S

[Hardware and validation](Boards/j716s.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · reference

- [ ] **Kernel** [`linux:drivers/power/reset/macsmc-reboot.c:178`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/power/reset/macsmc-reboot.c#L178) — Board ID gate or table. Select the provider by advertised keys and power domains. Verify limits on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j714s-j716s-gpu.dtsi:28`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j714s-j716s-gpu.dtsi#L28) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2692`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2692) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2833`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2833) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3461`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3461) — `sgx` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J773S

[Hardware and validation](Boards/j773s.md) · 1 speaker · compare J616S

- [ ] **Disabled** [`linux:arch/arm64/boot/dts/apple/t6040-j773s.dts:121`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6040-j773s.dts#L121) — Speaker card held off. Require a validated protection profile and working sense path. Keep muted until then.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6040-j773s.dts:171`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6040-j773s.dts#L171) — Check `smc.reg` against j616s (t604x.dtsi:1240). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:28`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L28) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-extdisp.dtsi:64`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-extdisp.dtsi#L64) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t604x-j575-j773-hdmi.dtsi:103`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t604x-j575-j773-hdmi.dtsi#L103) — Check `dcpext0.phys` against j616s (t6040-j616s-extdisp-usbc.dtsi:54). Preserve verified routing and trims.

</details>

### J804

[Hardware and validation](Boards/j804.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · reference

- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8152.dtsi:11`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152.dtsi#L11) — `/` uses `aurora,minimal-boot`. Specify the RAM and CPU park handoff explicitly before retiring minimal boot.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j804.dts:1184`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152-j804.dts#L1184) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j804.dts:44`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152-j804.dts#L44) — `display` disabled. Check live status and display handoff before enabling providers.

</details>

### J833CT

[Hardware and validation](Boards/j833ct.md) · LCD (IPS) · 12MP Center Stage · 6 speakers · compare J804

- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8152.dtsi:11`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152.dtsi#L11) — `/` uses `aurora,minimal-boot`. Specify the RAM and CPU park handoff explicitly before retiring minimal boot.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j804.dts:1156`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152-j804.dts#L1156) — No matching `dcp` label. Check alternate bindings before sharing j804's provider.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j804.dts:40`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152-j804.dts#L40) — No matching `display` label. Check alternate bindings before sharing j804's provider.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j873-gpu.dtsi:94`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152-j873-gpu.dtsi#L94) — No matching `gpu` label. Check alternate bindings before sharing j804's provider.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j873-nvme.dtsi:31`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152-j873-nvme.dtsi#L31) — No matching `nvme` label. Check alternate bindings before sharing j804's provider.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-pcie-n1.dtsi:23`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152-pcie-n1.dtsi#L23) — No matching `pcie` label. Check alternate bindings before sharing j804's provider.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-peripherals.dtsi:592`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152-peripherals.dtsi#L592) — `avd` disabled. Check live status and video handoff before enabling providers.

</details>

### J873G

[Hardware and validation](Boards/j873g.md) · 1 speaker · compare J804

- [ ] **DT** [`linux:arch/arm64/boot/dts/apple/t8152-j873g.dts:22`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152-j873g.dts#L22) — `/` uses `aurora,minimal-boot`. Specify the RAM and CPU park handoff explicitly before retiring minimal boot.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j804.dts:12`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152-j804.dts#L12) — Other T8152 peers include `t8152.dtsi`. Check for duplicated SoC resources.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8152-j873g.dts:596`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8152-j873g.dts#L596) — Check `avd.power-domains` against j804 (t8152-peripherals.dtsi:589). Preserve verified routing and trims.

</details>

### K114S

[Hardware and validation](Boards/k114s.md) · tandem OLED (XDR) · 12MP Center Stage · 6 speakers · compare J716S

- [ ] **Kernel** [`linux:drivers/power/reset/macsmc-reboot.c:179`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/power/reset/macsmc-reboot.c#L179) — Board ID gate or table. Select the provider by advertised keys and power domains. Verify limits on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi:29`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi#L29) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114-k116.dtsi:176`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-k114-k116.dtsi#L176) — Check `pcie0.reg` against j716s (t6050-j716s.dts:96). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114s.dts:202`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-k114s.dts#L202) — Check `sgx.power-domains` against j716s (t6050-peripherals.dtsi:3458). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2692`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2692) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2833`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2833) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3461`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3461) — `sgx` disabled. Check live status and gpu handoff before enabling providers.

</details>

### K116S

[Hardware and validation](Boards/k116s.md) · tandem OLED (XDR) · 12MP Center Stage · 6 speakers · compare J716S

- [ ] **Kernel** [`linux:drivers/power/reset/macsmc-reboot.c:180`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/power/reset/macsmc-reboot.c#L180) — Board ID gate or table. Select the provider by advertised keys and power domains. Verify limits on a sibling.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi:29`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi#L29) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114-k116.dtsi:176`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-k114-k116.dtsi#L176) — Check `pcie0.reg` against j716s (t6050-j716s.dts:96). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k116s.dts:223`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-k116s.dts#L223) — Check `sgx.power-domains` against j716s (t6050-peripherals.dtsi:3458). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2692`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2692) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2833`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2833) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3461`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3461) — `sgx` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J273A

[Hardware and validation](Boards/j273a.md) · **No primary DTS found**

No scored matches.

### J293

[Hardware and validation](Boards/j293.md) · LCD (IPS) · 720p FaceTime HD · 2 speakers (stereo) · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:976`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8103.dtsi#L976) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:1019`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8103.dtsi#L1019) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J313

[Hardware and validation](Boards/j313.md) · LCD (IPS) · 720p FaceTime HD · 2 speakers (stereo) · compare J293

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:976`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8103.dtsi#L976) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:1019`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8103.dtsi#L1019) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J314C

[Hardware and validation](Boards/j314c.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-die0.dtsi:962`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-die0.dtsi#L962) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:387`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L387) — `resets = <&DIE_NODE(ps_sio)>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:132`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L132) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:drivers/soc/apple/sleep.c:13153`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/soc/apple/sleep.c#L13153) (also 13197, 13201) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J314S

[Hardware and validation](Boards/j314s.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-die0.dtsi:962`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-die0.dtsi#L962) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:387`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L387) — `resets = <&DIE_NODE(ps_sio)>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:132`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L132) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J316C

[Hardware and validation](Boards/j316c.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J314C

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-die0.dtsi:962`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-die0.dtsi#L962) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:387`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L387) — `resets = <&DIE_NODE(ps_sio)>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:132`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L132) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J316S

[Hardware and validation](Boards/j316s.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J314S

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-die0.dtsi:962`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-die0.dtsi#L962) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:387`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L387) — `resets = <&DIE_NODE(ps_sio)>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:132`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L132) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J375D

[Hardware and validation](Boards/j375d.md) · 1 speaker

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6002.dtsi:337`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6002.dtsi#L337) (also 342) — `TODO: verify` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-die0.dtsi:962`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-die0.dtsi#L962) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:387`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L387) — `resets = <&DIE_NODE(ps_sio)>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:132`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L132) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t600x-dieX.dtsi:211`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t600x-dieX.dtsi#L211) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.

</details>

### J413

[Hardware and validation](Boards/j413.md) · LCD (IPS) · 1080p FaceTime HD · 4 speakers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1484`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L1484) — `TODO: 1 more CLKREQs` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:2819`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L2819) — `TODO: GPIO unknown` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1021`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L1021) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1064`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L1064) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J414C

[Hardware and validation](Boards/j414c.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common.dtsi:604`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-common.dtsi#L604) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:1038`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L1038) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J414S

[Hardware and validation](Boards/j414s.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common.dtsi:604`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-common.dtsi#L604) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:1038`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L1038) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:drivers/soc/apple/sbio.rs:1516`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/soc/apple/sbio.rs#L1516) (also 2113) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J415

[Hardware and validation](Boards/j415.md) · LCD (IPS) · 1080p FaceTime HD · 6 speakers · compare J413

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1484`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L1484) — `TODO: 1 more CLKREQs` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:2819`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L2819) — `TODO: GPIO unknown` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1021`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L1021) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1064`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L1064) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J416C

[Hardware and validation](Boards/j416c.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers · compare J414C

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common.dtsi:604`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-common.dtsi#L604) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:1038`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L1038) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J416S

[Hardware and validation](Boards/j416s.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers · compare J414S

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-common.dtsi:604`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-common.dtsi#L604) — `clock-frequency = <257142848>; /* TODO: check` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t602x-die0.dtsi:1038`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t602x-die0.dtsi#L1038) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.

</details>

### J433

[Hardware and validation](Boards/j433.md) · LCD (IPS) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122-pmgr.dtsi:212`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-pmgr.dtsi#L212) (also 257) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122.dtsi:668`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122.dtsi#L668) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:123`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L123) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:38`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L38) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-gpu.dtsi:60`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-gpu.dtsi#L60) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J434

[Hardware and validation](Boards/j434.md) · LCD (IPS) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J433

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122-pmgr.dtsi:212`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-pmgr.dtsi#L212) (also 257) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122.dtsi:668`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122.dtsi#L668) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:123`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L123) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:38`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L38) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-gpu.dtsi:60`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-gpu.dtsi#L60) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J456

[Hardware and validation](Boards/j456.md) · LCD (IPS) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J293

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:976`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8103.dtsi#L976) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:1019`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8103.dtsi#L1019) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J457

[Hardware and validation](Boards/j457.md) · LCD (IPS) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J293

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:976`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8103.dtsi#L976) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8103.dtsi:1019`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8103.dtsi#L1019) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J493

[Hardware and validation](Boards/j493.md) · LCD (IPS) · 720p FaceTime HD · 2 speakers (stereo) · compare J413

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1484`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L1484) — `TODO: 1 more CLKREQs` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:2819`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L2819) — `TODO: GPIO unknown` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1021`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L1021) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8112.dtsi:1064`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8112.dtsi#L1064) — `resets = <&ps_sio>; /* TODO: verify reset does something` — verify against the hardware and replace the provisional setting.

</details>

### J504

[Hardware and validation](Boards/j504.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J433

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122-pmgr.dtsi:212`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-pmgr.dtsi#L212) (also 257) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Shared** [`linux:arch/arm64/boot/dts/apple/t8122.dtsi:668`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122.dtsi#L668) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:123`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L123) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-dcp.dtsi:38`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-dcp.dtsi#L38) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8122-gpu.dtsi:60`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8122-gpu.dtsi#L60) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J514M

[Hardware and validation](Boards/j514m.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6031-die0.dtsi:789`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-die0.dtsi#L789) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:116`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L116) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:34`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L34) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX.dtsi:275`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dieX.dtsi#L275) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX.dtsi:384`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dieX.dtsi#L384) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-gpu.dtsi:104`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-gpu.dtsi#L104) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J514S

[Hardware and validation](Boards/j514s.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6030.dtsi:737`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6030.dtsi#L737) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-dcp.dtsi:98`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6030-dcp.dtsi#L98) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-dcp.dtsi:301`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6030-dcp.dtsi#L301) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-dcp.dtsi:31`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6030-dcp.dtsi#L31) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-gpu.dtsi:146`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6030-gpu.dtsi#L146) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J516M

[Hardware and validation](Boards/j516m.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J514M

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6031-die0.dtsi:789`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-die0.dtsi#L789) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:116`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L116) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dcp.dtsi:34`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dcp.dtsi#L34) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX.dtsi:275`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dieX.dtsi#L275) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-dieX.dtsi:384`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-dieX.dtsi#L384) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6031-gpu.dtsi:104`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6031-gpu.dtsi#L104) — `gpu` disabled. Check live status and gpu handoff before enabling providers.

</details>

### J516S

[Hardware and validation](Boards/j516s.md) · mini-LED (Liquid Retina XDR) · 1080p FaceTime HD · 6 speakers, force-cancelling woofers · compare J514S

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t6030.dtsi:737`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6030.dtsi#L737) — `TODO: figure out the clocking properly, there may` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-dcp.dtsi:98`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6030-dcp.dtsi#L98) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-dcp.dtsi:301`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6030-dcp.dtsi#L301) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-dcp.dtsi:31`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6030-dcp.dtsi#L31) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6030-gpu.dtsi:146`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6030-gpu.dtsi#L146) — `gpu` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/apple/afk.c:2954`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/apple/afk.c#L2954) (also 2984, 2996, 3596) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J623

[Hardware and validation](Boards/j623.md) · LCD (IPS) · 12MP Center Stage · 6 speakers · compare J713

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8132-pmgr.dtsi:202`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-pmgr.dtsi#L202) (also 214) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi:50`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi#L50) — Check `pcie0.reg` against j713 (t8132.dtsi:1463). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:99`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L99) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:25`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L25) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:66`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L66) — Check `dcpext0.apple,pmp-report` against j713 (t8132-j713-j715.dtsi:538). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:148`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L148) — Check `dcpext1.apple,pmp-report` against j713 (t8132-j713-j715.dtsi:542). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:87`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L87) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:169`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L169) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132.dtsi:1411`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132.dtsi#L1411) — `isp` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132.dtsi:487`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132.dtsi#L487) — `nvme` disabled. Check live status and nvme handoff before enabling providers.

</details>

### J624

[Hardware and validation](Boards/j624.md) · LCD (IPS) · 12MP Center Stage · 6 speakers · compare J713

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8132-pmgr.dtsi:202`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-pmgr.dtsi#L202) (also 214) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi:50`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi#L50) — Check `pcie0.reg` against j713 (t8132.dtsi:1463). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:99`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L99) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcp.dtsi:25`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcp.dtsi#L25) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:66`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L66) — Check `dcpext0.apple,pmp-report` against j713 (t8132-j713-j715.dtsi:538). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:148`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L148) — Check `dcpext1.apple,pmp-report` against j713 (t8132-j713-j715.dtsi:542). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:87`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L87) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:169`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L169) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-j624.dts:330`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-j624.dts#L330) — Check `dcpext0.phys` against j713 (t8132-j713-j715.dtsi:172). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132.dtsi:1411`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132.dtsi#L1411) — `isp` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132.dtsi:487`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132.dtsi#L487) — `nvme` disabled. Check live status and nvme handoff before enabling providers.

</details>

### J704

[Hardware and validation](Boards/j704.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-display.dtsi:80`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-display.dtsi#L80) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j704-hdmi.dtsi:230`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-j704-hdmi.dtsi#L230) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j704-usbc-display.dtsi:123`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-j704-usbc-display.dtsi#L123) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/aurora/chip.rs:1560`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/chip.rs#L1560) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J716C

[Hardware and validation](Boards/j716c.md) · mini-LED (Liquid Retina XDR) · 12MP Center Stage · 6 speakers · reference

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-gpu-g17c.dtsi:91`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-gpu-g17c.dtsi#L91) — `gpu` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j716c-gpu-panel.dtsi:30`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j716c-gpu-panel.dtsi#L30) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j716c.dts:198`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j716c.dts#L198) — Check whether disabled `usb_drd3` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2692`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2692) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/aurora/chip.rs:1556`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/chip.rs#L1556) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/soc/apple/sleep-t6050.h:5400`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/soc/apple/sleep-t6050.h#L5400) (also 5489) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J773G

[Hardware and validation](Boards/j773g.md) · 1 speaker · compare J713

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Shared** [`linux:arch/arm64/boot/dts/apple/t8132-pmgr.dtsi:202`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-pmgr.dtsi#L202) (also 214) — `apple,always-on; /* TODO: figure out if we can enable PM here` — verify against the hardware and replace the provisional setting.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi:50`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-apcie-port2.dtsi#L50) — Check `pcie0.reg` against j713 (t8132.dtsi:1463). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:87`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L87) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-dcpext.dtsi:169`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-dcpext.dtsi#L169) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-j773g.dts:287`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-j773g.dts#L287) — Check `dcpext0.phys` against j713 (t8132-j713-j715.dtsi:172). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132-j773g.dts:336`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132-j773g.dts#L336) — Check `dcpext1.phys` against j713 (t8132-j713-j715.dtsi:227). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8132.dtsi:487`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8132.dtsi#L487) — `nvme` disabled. Check live status and nvme handoff before enabling providers.

</details>

### J775D

[Hardware and validation](Boards/j775d.md) · 1 speaker

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775d-front-display.dtsi:178`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775d-front-display.dtsi#L178) — Check whether disabled `dcpext5` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775d-front-display.dtsi:241`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775d-front-display.dtsi#L241) — Check whether disabled `dcpext6` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j775d-front-display.dtsi:304`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j775d-front-display.dtsi#L304) — Check whether disabled `dcpext7` has a populated port and a loader handoff.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2833`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2833) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3461`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3461) — `sgx` disabled. Check live status and gpu handoff before enabling providers.
- **Verify** [`linux:drivers/gpu/drm/aurora/chip.rs:1557`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/chip.rs#L1557) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J813

[Hardware and validation](Boards/j813.md) · LCD (IPS) · 12MP Center Stage · 4 speakers · compare J704

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-display.dtsi:80`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-display.dtsi#L80) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:82`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L82) — Check `dcpext0.phys` against j704 (t8142-j704-usbc-display.dtsi:117). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:150`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L150) — Check `dcpext1.phys` against j704 (t8142-j704-hdmi.dtsi:223). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:87`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L87) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:155`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L155) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-nvme.dtsi:92`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-nvme.dtsi#L92) — Check `nvme.reg` against j704 (t8142-j704.dts:379). Preserve verified routing and trims.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/buffer.rs:718`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/g17/buffer.rs#L718) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/fw/m5/compute.rs:43`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/g17/fw/m5/compute.rs#L43) (also 79, 85, 118, 171) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/fw/m5/initdata.rs:4332`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/g17/fw/m5/initdata.rs#L4332) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/fw/m5/pool.rs:45`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/g17/fw/m5/pool.rs#L45) (also 125, 396, 405) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/fw/m5/render_registers.rs:465`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/g17/fw/m5/render_registers.rs#L465) (also 471, 474, 503, 536, 667, 672) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/initdata.rs:491`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/g17/initdata.rs#L491) (also 673) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/mod.rs:3012`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/g17/mod.rs#L3012) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/queue/compute.rs:3640`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/g17/queue/compute.rs#L3640) (also 3652, 3813, 3903) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/queue/render.rs:967`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/g17/queue/render.rs#L967) (also 1231, 1232, 1270, 1297, 1364, 1452, 1500) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/queue/render/publication.rs:71`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/g17/queue/render/publication.rs#L71) (also 118, 124) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/runtime/render.rs:984`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/g17/runtime/render.rs#L984) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/g17/runtime/render/pools.rs:170`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/g17/runtime/render/pools.rs#L170) (also 363) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/asahi/regs.rs:737`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/asahi/regs.rs#L737) (also 750, 771, 781, 795) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/abi.rs:334`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/abi.rs#L334) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/chip.rs:1559`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/chip.rs#L1559) (also 1869, 1907) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/cmd.rs:456`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/cmd.rs#L456) (also 470, 637, 642, 644, 735, 748, 3320, 3333, 3433, 3468, 3552, 3655, 3815) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/driver.rs:602`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/driver.rs#L602) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/fw.rs:509`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/fw.rs#L509) (also 2896, 3095, 3598, 3612, 6857, 7422, 7441, 7519, 7580, 10169, 10246, 10815, 10856) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/initdata.rs:1123`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/initdata.rs#L1123) (also 1127, 1230, 1250, 1267, 1517, 1520, 1527, 1534, 1542, 1549, 1556, 1563, 1570, 1578, 1579, 1584, 1690, 1697, 1816, 1831) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/queue.rs:1165`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/queue.rs#L1165) (also 2905, 2997, 3016, 3046, 3072, 3178, 4583, 8105, 8569, 8592, 8625, 9346, 9382, 9451, 9474, 9490, 9501, 9541, 9562, 10142, 10143, 10187, 10445, 10530, 10577, 10686) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/resources.rs:795`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/resources.rs#L795) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/gpu/drm/aurora/template.rs:393`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/gpu/drm/aurora/template.rs#L393) (also 434) — Kernel board-named branch. Confirm it tests a capability before renaming.
- **Verify** [`linux:drivers/mfd/macsmc.c:2270`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/drivers/mfd/macsmc.c#L2270) — Kernel board-named branch. Confirm it tests a capability before renaming.

</details>

### J815

[Hardware and validation](Boards/j815.md) · LCD (IPS) · 12MP Center Stage · 6 speakers · compare J704

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-display.dtsi:80`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-display.dtsi#L80) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:82`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L82) — Check `dcpext0.phys` against j704 (t8142-j704-usbc-display.dtsi:117). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:150`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L150) — Check `dcpext1.phys` against j704 (t8142-j704-hdmi.dtsi:223). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:87`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L87) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi:155`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-j813-dcpext.dtsi#L155) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t8142-nvme.dtsi:92`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t8142-nvme.dtsi#L92) — Check `nvme.reg` against j704 (t8142-j704.dts:379). Preserve verified routing and trims.

</details>

### J873S

[Hardware and validation](Boards/j873s.md) · 1 speaker · compare J716S

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-j873s.dts:58`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-j873s.dts#L58) — Check `pcie0.reg` against j716s (t6050-j716s.dts:96). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2833`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2833) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3461`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3461) — `sgx` disabled. Check live status and gpu handoff before enabling providers.

</details>

### K114C

[Hardware and validation](Boards/k114c.md) · tandem OLED (XDR) · 12MP Center Stage · 6 speakers · compare J716C

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-atc3-hdmi.dtsi:79`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-atc3-hdmi.dtsi#L79) — Check `dcpext0.phys` against j716c (t6050-j716c-left-usb4.dtsi:1193). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi:29`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi#L29) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2692`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2692) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2833`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2833) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3461`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3461) — `sgx` disabled. Check live status and gpu handoff before enabling providers.

</details>

### K116C

[Hardware and validation](Boards/k116c.md) · tandem OLED (XDR) · 12MP Center Stage · 6 speakers · compare J716C

No scored matches.

<details><summary>Unscored evidence to verify</summary>

- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-atc3-hdmi.dtsi:79`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-atc3-hdmi.dtsi#L79) — Check `dcpext0.phys` against j716c (t6050-j716c-left-usb4.dtsi:1193). Preserve verified routing and trims.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-dieX.dtsi:184`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-dieX.dtsi#L184) — `dcpext0` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-isp.dtsi:43`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-isp.dtsi#L43) — `isp0` disabled. Check live status and camera handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi:29`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-k114-k116-display.dtsi#L29) — `display` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2692`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2692) — `dcp` disabled. Check live status and display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:2833`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L2833) — `dcpext1` disabled. Check live status and ext-display handoff before enabling providers.
- **Verify** [`linux:arch/arm64/boot/dts/apple/t6050-peripherals.dtsi:3461`](https://github.com/aurora-silicon/linux/blob/84154e18049a5fda187b7aef2567743860c7f4d3/arch/arm64/boot/dts/apple/t6050-peripherals.dtsi#L3461) — `sgx` disabled. Check live status and gpu handoff before enabling providers.

</details>
