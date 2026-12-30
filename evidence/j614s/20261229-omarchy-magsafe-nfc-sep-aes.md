# J614s MagSafe, NFC, Secure Enclave and AES on Omarchy (Arch Linux ARM), 2026-12-29

MacBook Pro 14" M4 Pro (`j614s`, 12-core CPU). Sanitized: usernames, hostnames,
serial numbers and local paths are left out.

## Identity

| Item | Value |
| --- | --- |
| System | Arch Linux ARM with Omarchy (`omarchy 4.6.0.r9917.g115a307-1`, `omarchy-mac 0.2.14-6`, `omarchy-mac-boot 20261219-1`) |
| Kernel | `linux-aurora 7.3.0.aurora22-1` = `06e433eff82483c8dfcc2b41e2780637d8b3050c`, `7.3.0-22-1-ARCH` |
| Aura | stage 1 `1.0.0b21`, stage 2 `1.0.0b21-gb31fa7f6` (`aura 1.0.0b21.3-1`) |
| Firmware | OS FW 26.6.2 |

## MagSafe and charging

The MagSafe cable was connected with the battery at 47 % (discharging). The
owner observed the MagSafe LED orange while charging. At 08:46 (battery 51 %)
sysfs reported:

```text
/sys/class/power_supply/macsmc-ac/online=1
/sys/class/power_supply/macsmc-ac/power_now=67364654
/sys/class/power_supply/macsmc-ac/input_power_limit=67800000
/sys/class/power_supply/macsmc-battery/status=Charging
/sys/class/power_supply/macsmc-battery/capacity=51
/sys/class/power_supply/macsmc-battery/current_now=4758000
/sys/class/power_supply/macsmc-battery/voltage_now=12184000
/sys/class/power_supply/macsmc-battery/power_now=57971000
```

The battery went from 47 % discharging to 51 % charging after connecting MagSafe.

## NFC

The SPMI NFC controller is bound to `apple-stockholm`:

```text
/sys/bus/spmi/devices/7-09/driver -> .../bus/spmi/drivers/apple-stockholm
```

dmesg on this boot:

```text
[    8.668816] apple-stockholm 7-09: NCI 1.0 controller, manufacturer 0x04, firmware 45010160, 0 RF interfaces; parked off
```

Controller enumerated and bound; no contactless tag was read.

## Secure Enclave

`apple_sep` initialized on this boot:

```text
[  110.839892] apple_sep 406600000.sep: SEP platform profile: T6040/J616s
[  110.853048] apple_sep: xART guard level 1: 10 session records exist, 0 created by Linux; the other 10 are protected
[  110.853064] apple_sep 406600000.sep: xART: APFS-resolved .gl extent; 170 slots, 12 live records, max revision 10613, 0 malformed, 0 duplicate, 0 repaired; writes ENABLED
[  110.859970] apple_sep: created a new host-state store
[  110.860016] apple_sep 406600000.sep: trusted-keys: registering "trusted" key type backed by the SEP ref-key seal
[  114.018590] apple_sep 406600000.sep: sks: identity keybag provisioned
[  114.022679] apple_sep 406600000.sep: ready in 3163 ms: 12 endpoints (cntl sbio scrd sse hdcp xars sks xarm hibe pnon skdl stac), key store open
```

Character devices: `/dev/sep-attest`, `/dev/sep-bio`, `/dev/sep-bio-rearm`,
`/dev/sep-key`, `/dev/sep-pnon`. The hwrng is `apple-sep`
(`/sys/class/misc/hw_random/rng_current = apple-sep`).

Touch ID enrolment and verification work on this boot (see also
`20261228-omarchy-touchid-camera.md`). Secure storage was exercised through
the SEP-backed `trusted` key type: a 32-byte trusted key was created, described
as `trusted`, read back at 32 bytes, and unlinked again:

```text
keyctl add trusted sep-test "new 32" @s     -> created
keyctl describe <key>                       -> trusted: sep-test
keyctl pipe <key> | wc -c                   -> 32
keyctl unlink <key> @s                      -> removed
```

No key was left in the session keyring.

## Hardware AES (apple-aes)

`/proc/crypto` lists the three apple-sio skcipher implementations:

```text
name         : ctr(aes)
driver       : ctr-aes-apple-sio
module       : apple_aes
priority     : 150
selftest     : passed
type         : skcipher
async        : yes

name         : cbc(aes)
driver       : cbc-aes-apple-sio
module       : apple_aes
priority     : 150
selftest     : passed
type         : skcipher
async        : yes

name         : ecb(aes)
driver       : ecb-aes-apple-sio
module       : apple_aes
priority     : 150
selftest     : passed
type         : skcipher
async        : yes
```

dmesg on this boot:

```text
[    1.777838] apple-sio-aes-crypto 42900c000.crypto: will run requests pump with realtime priority
[    1.777860] apple-sio-aes-crypto 42900c000.crypto: AES engine rev 5 ready (readiness 0x01023f80, 42-bit DMA, ECB/CBC/CTR, priority 150)
```

The kernel self-tests for all three apple-sio algorithms passed. The generic
CPU CE implementation has a higher priority (300 vs 150) for `ctr(aes)` and
friends, so ordinary userspace requests prefer CPU CE; the apple-sio engine is
registered and its self-tests passed.
