# J716s parts observed on macOS, 2026-12-30 UTC

MacBook Pro 16-inch (Mac17,8), M5 Pro with 18 CPU and 20 GPU cores
(`m5-pro-18c20g`), running macOS 27.2.1 (26B131).

These observations pair the running Mac's device tree with active I/O
Registry services. They document the parts on this Mac. Linux functionality
and physical chip markings were outside the scope of this check.

| Part | Observation |
| --- | --- |
| Panel controller (`dp855`) | The active AppleParadeDP855TCON service reports model 855. The parade,DP855 node reports firmware version 0x1601. |
| Touch ID (`touch-id-13142`) | The biosensor,mesa node reports sensor-id 13142 (0x3356). AppleMesaSEPDriver is active. |
| Wi-Fi and Bluetooth (`n1`) | Centauri control, alpha and beta have PCI IDs 106b:1901, 106b:1902 and 106b:1903 respectively. All three services and AppleCentauriManager are active. |
| Speaker amplifiers (`sn012776`) | Six audio-control,sn012776 nodes and one active AppleSN012776Amp service. The count of six comes from the device tree. Individual amplifiers were not probed. |
| Headphone codec (`cs42l84`) | One audio-control,cs42l84 node and an active AppleCS42L84Audio service. |
| Port controllers (`sn201202x`) | Four usbc,sn201202x,spmi nodes. All four AppleHPMDevice entries report device ID 33628196 (0x02012024) and revision ID 164. The interfaces cover three USB-C ports and MagSafe 3. The family name comes from the device tree. |
| USB-C retimers (`atcrt`) | Three atcrt nodes and three active AppleTypeCRetimer services. |
| NFC (`stockholm`) | AppleStockholmSPMI and AppleStockholmControl are active. |

## Reproduce on macOS

The panel model, firmware version and sensor ID are little-endian values.
The filters below select only the properties and service counts used here.

```sh
sysctl -n hw.model machdep.cpu.brand_string hw.ncpu
system_profiler SPDisplaysDataType | grep 'Total Number of Cores'
sw_vers
ioreg -r -c AppleParadeDP855TCON -l -d 1 -w0 | grep '"model" = '
ioreg -r -c AppleHPMDevice -l -d 1 -w0 |
  grep -E '"(Device ID|Revision ID)" = ' | sort | uniq -c
ioreg -p IODeviceTree -r -n mesa -d 1 -l -w0 | grep -E '"(sensor-id|compatible)" = '
ioreg -p IODeviceTree -r -n dp855 -d 1 -l -w0 | grep -E '"(firmware-ver|compatible)" = '
ioreg -p IODeviceTree -l -w0 |
  grep -E '"compatible" = <"(pci106b,190[123]|usbc,sn201202x,spmi|atcrt|audio-control,sn012776|audio-control,cs42l84)"' |
  sed 's/^.*"compatible" = //' | sort | uniq -c
ioreg -p IOService -w0 |
  sed -nE 's/.*<class ([^,]+),.* registered, matched, active,.*/\1/p' |
  grep -E '^Apple(HPMDeviceHALType3|ParadeDP855TCON|MesaSEPDriver|SN012776Amp|CS42L84Audio|StockholmSPMI|StockholmControl|TypeCRetimer|CentauriManager)$' |
  sort | uniq -c
ioreg -p IOService -w0 |
  sed -nE 's/.*\+-o (Centauri(Alpha|Beta|Control)|Port-USB-C|Port-MagSafe 3)(@[0-9]+)? +<class [^,]+,.* registered, matched, active,.*/\1/p' |
  sort | uniq -c
```
