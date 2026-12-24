# J700 (MacBook Neo, A18 Pro): headphones by hand, disk load on Linux 7.4, 24 Dec 2026

## Headphones, by hand (Ryan)
Fedora 45 GNOME with the public packages: kernel 7.3.0-88 (linux ad6dc4f4), speakerguardd-v2 0.94.

| Check | Result |
|---|---|
| Plugged in while the speakers play | the headphones take over by themselves |
| Pulled out | back to the speakers, with sound |

The log agrees. This is the retest of the failure from 23 Dec (20261223-neo-hands-on-7.3.0-87-and-7.4.md).

## Internal disk under load (linux#7796)
Lab Fedora 45, Stage 2 dev-8785b07e4bf4, test kernels started once. 10 min of mixed reads and writes with syncs, one run per kernel; every read is checked.

| | 7.4.0-neofix1 (main 08bd477c + linux#7896 + linux#7520) | 7.4.0-aurora9 (dae46dda) |
|---|---|---|
| Written / read | 200 GiB / 629.6 GiB | 200 GiB / 627.9 GiB |
| Wrong reads | 0 | 0 |
| Slowest single answer | 1.72 s | 1.71 s |
| Hottest | 47 C | 47 C |
| Kernel warnings, failed units | 0, 0 | 0, 0 |
| After the load | 2 of 2 deep sleeps, then a real power-off; a 512 MB file is identical after each, unsafe shutdowns unchanged (3658) | not tested |

Not shown: the crash reported in linux#7796 (another Neo, 7.3.0-77) did not happen here and stays unexplained. No run on 7.3.

## Hardware video on 7.4.0-aurora9
Five 1080p60 clips, 300 of 300 frames decoded by the hardware in each: H.264, HEVC, HEVC 10 bit, AV1, AV1 10 bit. VP9 was not in this run.
