# J316s firmware 27.2 on Fedora 45

On 27 December 2026 at 00:09 AEDT, a read-only check of the [same saved boot](20261227-fedora-spi.md) found both the fingerprint readiness service and SpeakerGuard v2 active. Boot `b0097223` ran Linux [97e6863748ac](https://github.com/aurora-silicon/linux/commit/97e6863748acd7516f61c81fd59a2125e1e99534) (7.3.0-89.fc45.aurora.aarch64), Aura 1.0.0b23.1-1-g839d6986 and U-Boot d1c688d19b53. The boot ID and saved entry stayed unchanged. The next entry was empty, SELinux was enforcing and there were no failed units before or after the check.

## SpeakerGuard

The installed packages were speakerguardd-v2 0.95 (44cb645c152a), aurora-audio 4.1-37 and PipeWire 1.6.12-1.fc45.aurora2. Exactly one PipeWire process mapped the installed LV2 filter with the matching path and inode. Its SHA-256 was `9db3a2c87576eec94317a8cb2331e55426399ee73c36aba0fce5ddb8f647f1ad`.

| Process measurement | Value |
| --- | ---: |
| THP_enabled in status | 0 |
| Eligible ranges in smaps | 0 |
| Ranges with hg flag | 4 |
| Anonymous huge pages | 0 KiB |

This confirms the [memory policy](https://github.com/aurora-silicon/speakerguardd/pull/418) in the running host. The [prior 0.75 check](20261221-fedora-79.md) found THP enabled. A snapshot cannot establish whether huge pages caused the earlier audio dropouts. No stream was opened. Protected playback and loaded startup remain open in [#415](https://github.com/aurora-silicon/speakerguardd/issues/415).

## Fingerprint restoration

The installed packages were aurora-sep 1-41 and update-aura 20261124-37. The journal of aurora-sep-ready for this boot contained one enrolled-fingerprint restoration message and one usable-matching message. A literal search for “unlock preflight” found no match. No biometric data was collected.

The libfprint and libfprint-selinux packages still reported 1.94.100-1.fc45.aurora11. The fprintd and fprintd-pam packages still reported 1.94.5-99.fc45.aurora3. These are the [earlier versions](20261221-fedora-offer.md). The full package transition and an enrolled finger for unlock and sudo remain outstanding in [#291](https://github.com/aurora-silicon/hardware-validation/issues/291).
