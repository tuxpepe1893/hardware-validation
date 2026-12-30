# J716s parts observed on Ubuntu, 2026-12-29

I checked the same 16-inch M5 Pro MacBook Pro on Ubuntu 26.04.1 LTS
before and after rebooting from `7.4.0-aurora22` into `7.4.0-aurora27`.
Both boots reported the same parts, Aura stage 2 `1.0.0b23.2-2-gf9939cd4`
and OS firmware `27.2`.

The device tree lists `apple,j716s` and `apple,t6050`. Linux reports CPUs
`0-17` online and the Aurora GPU probe reports 20 of 20 G17S cores enabled.
This identifies the `m5-pro-18c20g` variant.

| Component | Observation | How to check |
|---|---|---|
| NVRAM flash | Winbond, JEDEC ID `ef6517` | The SPI NOR manufacturer in sysfs is `winbond`. The kernel's `spi-nor` NVRAM window message ends in `part ef6517`. |
| Internal storage | `APPLE SSD AP1024Z` | Read the model from `/sys/class/nvme/nvme0/model`. |
| Memory | Samsung, 48 GiB | The DMI properties from `udevadm info -q property -p /sys/devices/virtual/dmi/id` report `MEMORY_DEVICE_0_MANUFACTURER=Samsung` and `MEMORY_DEVICE_0_SIZE=51539607552` bytes. |

The SPI NOR `jedec_id` attribute reports only `ef` on both kernels.
To get the full part ID without collecting the rest of the boot log, run

```sh
journalctl -k -b -o cat | sed -n 's/^spi-nor .*nvram window .*part \([[:xdigit:]]\{6\}\)$/\1/p'
```
