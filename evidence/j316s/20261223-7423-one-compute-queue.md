# J316s: linux#7423, one compute queue on M1 Pro with CPU waits for dependent renders (linux#7359)

- **Machine:** MacBook Pro 16-inch M1 Pro (`apple,j316s`, T6000, G13S), firmware 27.2.
- **Commit tested:** `7e874fc73c05f00baa0eecd9cf0e0b72edd0f3e0` (linux#7423 head, kernel 7.4.0-aurora-ci, [CI build](https://github.com/aurora-silicon/linux/actions/runs/51066399645)), drm_aurora, Mesa `f8eb5f18d799`.
- **When:** 2026-12-23 02:25 to 02:35 AEDT, one one-shot boot, silent, offscreen.
- **Result: PASS for the crash and for other programs' drawing.** Compute, and renders that wait for compute, are slow beside another program's long jobs, see below.

| Test | Result |
|---|---|
| Vulkan CTS `memory_model.write_after_read` list from linux#7359 (6,000 cases), 8 processes, 2 runs | 1,573 pass, 4,427 not supported, 0 fail each time |
| First 960 cases of that list, 8 processes, 8 runs | 288 pass, 672 not supported, 0 fail each time |
| Kernel log | 0 GPU faults, 0 GPU errors, 0 stall warnings, 0 SELinux denials |

**Beside another program's 0.4 s compute jobs, 12 s per run:**

| Programs beside the long compute | Runs | Program that only renders | The other program |
|---|---|---|---|
| Only the rendering one | 1 | 1,040 frames/s | |
| With one that sends short compute jobs | 3 | 1,034 to 1,043 | 2.5 jobs per second |
| With one whose render waits for its own short compute, 1 step per frame | 4 | 1,036 to 1,054 | 1.2 to 1.4 frames/s |
| Same, 2 compute-then-render steps per submission | 2 | 1,040 to 1,043 | 0.6 |
| Same, 4 steps | 3 | 1,036 to 1,050 | 0.3 to 0.4 |

Longest pause of the program that only renders: 288 to 293 ms.

**For comparison, same Mac and Mesa, 22 December, a diagnostic kernel:** with four queues both programs of the 1-step case drew 555 to 567 frames/s in 3 runs and 2.5 in 1 run. With one queue and hardware waits (the state before `7e874fc7`) the program that only renders fell to 1.4 to 1.7.

**Not covered:** a desktop session, display, sleep, compute jobs longer than 3 s, waits on another queue's semaphore, and any other M1 chip.

The Mac returned to its saved system: boot files unchanged, Enforcing, 0 failed units.
