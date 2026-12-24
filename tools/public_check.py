#!/usr/bin/env python3
"""Fail when the ledger holds something that must not be public.

  tools/public_check.py                 the ledger files, and the pages and data made from them; one Mac's voltages everywhere
  tools/public_check.py --names FILE    also fail on every word listed in FILE (kept outside this repository)

Looks for MAC addresses, serial numbers and other device ids, private addresses, local paths, host names, e-mail addresses,
names of testers, copied web pages, and links to our private repositories. The names come from boards.yml, status/ and the --names file, so none are listed here.
"""
import argparse
import os
import re
import sys

import infobase
import ledger_data

LINK = re.compile(r"https://[^\s'\"|<>]+")
RULES = {
    "MAC address": r"\b[0-9A-Fa-f]{2}([:-][0-9A-Fa-f]{2}){5}\b",
    "device id (ECID, serial, UUID)": r"(?i)\becid\b|\bserial[ _-]?(no|number|nr)\b|\b[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\b|\b0x[0-9a-f]{12,16}\b",
    # Apple serials: 10 to 12 capitals and digits, mixed. Part names with a dash or a dot don't match.
    "serial-like string": r"(?<![\w./-])(?=[A-Z0-9]*[A-Z])(?=(?:[A-Z]*\d){2})[A-Z0-9]{10,12}(?![\w./-])",
    "private address": r"\b(10(\.\d{1,3}){3}|192\.168(\.\d{1,3}){2}|172\.(1[6-9]|2\d|3[01])(\.\d{1,3}){2}|100\.(6[4-9]|[7-9]\d|1[01]\d|12[0-7])(\.\d{1,3}){2})\b",
    "local path": r"(?<![\w.])/(Volumes|srv|home|Users|mnt|root|tmp|private|var)/|\b(work/swarm|traces|reference|tainted|private|raw)/",
    "e-mail address": r"[\w.+-]+@[\w-]+\.\w+",
    "web page source": r"(?i)</?(html|head|body|div|span|script|style|table|td|tr|p|a|img|meta)\b[^>]*>|&nbsp;|\bdoctype\b",
    "security issue": r"(?i)\baurora-security\b|\bsecurity#\d+",
}
# Values the factory sets for one chip: GPU and CPU voltages and leakage. Clocks are the same for every Mac of a model.
UNIT = {
    "voltage of one Mac": r"\b(core|SRAM|CS|AFR)=(?!0\b)\d+ ?[mu]V\b",
    "voltage or leakage table of one Mac": r"\b(opp-microvolt[\w-]*|(voltage|perf)-states[\w-]*|[\w-]*leak-coef)\s*[=:]\s*<?\s*(0x|0 )*0*[1-9a-f]",
}
# Where test logs and notes live. Everything there that is text gets checked.
NOTES = ("docs", "entries", "evidence", "Platform", "results", "status", "traces")
# Our repositories that everybody can open. A link to any other one points to something private.
PUBLIC_REPOS = {"adt-collection", "agent-guidelines", "alarm-aurora", "aura", "aurora-installer", "aurora-silicon.github.io", "Glass",
                "hardware-validation", "linux", "mesa"}
OUR_REPO = re.compile(r"github(?:usercontent)?\.com/aurora-silicon/([\w.-]+)")
# Part names look like serial numbers. Those in the name field of ledger/parts.yml are fine; these are used in other places.
PARTS_OK = {"RTL8127APA", "MX25U6435F"}


def part_words():
    ps = ledger_data.load(infobase.ROOT)["parts"]["parts"].values()
    return PARTS_OK | {w for p in ps for w in re.findall(r"[A-Z0-9]+", p["name"])}


def names(extra):
    """Everybody the board already names as tester or reporter: right there, not in the ledger."""
    out = {str(b.get("tester") or "") for b in infobase._load("boards.yml", "boards")}
    d = os.path.join(infobase.ROOT, "status")
    for f in sorted(os.listdir(d)):
        with open(os.path.join(d, f)) as fh:
            for e in ((ledger_data.read_yaml(fh) or {}).get("features") or {}).values():
                out.add(str((e or {}).get("by") or ""))
    if extra:
        with open(extra) as fh:
            out |= {x.strip() for x in fh if not x.startswith("#")}
    return {w for x in out for w in re.split(r"[\s,;()/]+", x) if len(w) >= 4}


def scan(text, people, ok=PARTS_OK):
    """[(line number, rule, match)]"""
    bad = []
    who = re.compile(r"(?i)(?<![A-Za-z0-9])(" + "|".join(map(re.escape, sorted(people))) + r")(?![A-Za-z0-9])") if people else None
    for n, line in enumerate(text.splitlines(), 1):
        bad += [(n, "link to a repository that isn't public", r) for r in OUR_REPO.findall(line) if r not in PUBLIC_REPOS]
        # A public link may hold ids and paths of its own (Apple's download addresses do); names count there too.
        bare = LINK.sub(" ", line)
        for rule, rx in RULES.items():
            for m in re.finditer(rx, bare):
                if m[0] not in ok and m[0] != "<br>":
                    bad.append((n, rule, m[0]))
        for m in who.finditer(line) if who else ():
            bad.append((n, "name of a person", m[0]))
    return bad


def unit_values(text):
    """[(line number, rule)] for values of one Mac. The value itself isn't repeated: CI logs are public too."""
    return [(n, rule) for n, line in enumerate(text.splitlines(), 1) for rule, rx in UNIT.items() if re.search(rx, line)]


def notes():
    """Every text file in the folders with test results."""
    for top in NOTES:
        for d, _, files in os.walk(os.path.join(infobase.ROOT, top)):
            for f in sorted(files):
                p = os.path.join(d, f)
                with open(p, "rb") as fh:
                    raw = fh.read()
                if b"\0" not in raw:
                    yield os.path.relpath(p, infobase.ROOT), raw.decode("utf-8", "replace")


def texts():
    """What the ledger adds to this repository: its files, and the pages and data made from them."""
    root = infobase.ROOT
    d = os.path.join(root, "ledger")
    for f in sorted(os.listdir(d)):
        with open(os.path.join(d, f)) as fh:
            yield f"ledger/{f}", fh.read()
    led = ledger_data.load(root)
    ms = ledger_data.models(root, infobase.boards(), lambda b: {})
    yield "Variants.md", ledger_data.render_page(led, ms, infobase.chips())
    for m in ms:
        yield f"Boards/{m['board']}.md", "\n".join(ledger_data.board_section(led, m))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--names")
    people = names(ap.parse_args().names)
    ok = part_words()
    n = bad = 0
    for name, text in texts():
        n += 1
        for line, rule, what in scan(text, people, ok):
            bad += 1
            print(f"{name}:{line}: {rule}: {what}")
    for name, text in notes():
        for line, rule in unit_values(text):
            bad += 1
            print(f"{name}:{line}: {rule}: replace the value with 'removed'")
    print(f"{n} texts checked against {len(RULES) + 1} rules and {len(people)} names: {bad or 'nothing'} found")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
