#!/usr/bin/env python3
"""Regenerate WALL_OF_SHAME.md from two local Git snapshots and the board pages."""
import argparse
import io
import os
import re
import struct
import subprocess
import tempfile
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

import yaml

import board_dashboard as dashboard

ROOT = Path(__file__).resolve().parents[1]
DT = "arch/arm64/boot/dts/apple"
KINDS = ("DT", "Kernel", "Aura", "Disabled", "Mesa")
BOARD = r"[jk]\d{3}[a-z]{0,2}"


def git(repo, *args, data=None):
    return subprocess.check_output(
        ["git", "-C", repo, *args], input=data,
        env=dict(os.environ, GIT_NO_LAZY_FETCH="1", LC_ALL="C"),
    )


def blobs(repo, rev, paths):
    requests = "".join(f"{rev}:{path}\n" for path in paths)
    stream = io.BytesIO(git(repo, "cat-file", "--batch", data=requests.encode()))
    for path in paths:
        header = stream.readline().split()
        if len(header) != 3 or header[1] != b"blob":
            raise SystemExit(f"Missing {rev}:{path} in {repo}. Fetch the audited blobs first.")
        yield path, stream.read(int(header[2])).decode(errors="replace")
        stream.read(1)


@dataclass
class Board:
    id: str
    soc: str
    chip: str
    facts: dict
    states: dict
    name: str = ""
    group: str = ""
    reference: str = ""
    nodes: dict = field(default_factory=dict)
    files: set = field(default_factory=set)
    includes: dict = field(default_factory=dict)
    items: dict = field(default_factory=lambda: defaultdict(set))

    def add(self, kind, site, action):
        path, line = site
        self.items[kind, path, action].add(line)

    def score(self, kind=None):
        return sum(k in KINDS and (kind is None or k == kind) for k, _, _ in self.items)

    def detail(self):
        facts = [self.facts[k] for k in ("display.panel", "camera", "speakers") if k in self.facts]
        detail = " · ".join(facts)
        if self.reference:
            detail += f" · compare {self.reference.upper()}" if self.reference != self.id else " · reference"
        if not self.files:
            detail += " · **No primary DTS found**"
        return detail.strip(" ·")

    def present(self, feature):
        if self.states.get(feature) == "➖" or (feature == "mics" and "mics" not in self.facts):
            return False
        fact = {"camera": "camera", "display": "display.panel", "wifi": "wireless.wifi",
                "bluetooth": "wireless.bluetooth", "speakers": "speakers"}.get(feature)
        return not fact or self.facts.get(fact, "").lower() not in ("", "none", "no", "n/a")


def inventory():
    boards = {}
    for row in yaml.safe_load((ROOT / "boards.yml").read_text())["boards"]:
        key = row["id"]
        page = (ROOT / "Boards" / f"{key}.md").read_text()
        facts = dict(re.findall(r"^\| ([^|]+?) \| ([^|]+?) \|", page.split("## Validation")[0], re.M))
        states = dict(re.findall(r'^\| <a id="([^"]+)".*?\| \[?([✅⚠❌⬜➖])', page, re.M))
        boards[key] = Board(key, row["soc"], row.get("chip", ""), facts, states,
                            row["name"], row["group"])
    return boards


@dataclass
class Node:
    name: str
    site: tuple
    props: dict = field(default_factory=dict)
    sites: dict = field(default_factory=dict)


def annotated(tree):
    """dtc -T emits final properties (including overrides) with original source lines."""
    stack = []
    for line in tree.splitlines():
        code, _, comment = line.strip().partition(" /* ")
        source = re.search(r"([\w.-]+\.dtsi?):(\d+)", comment)
        site = (f"{DT}/{source[1]}", int(source[2])) if source else None
        if code.endswith("{"):
            name = code.split()[0].rstrip(":").split("@")[0]
            stack.append(Node(name, site))
        elif code == "};":
            yield stack.pop()
        elif site and stack and code.endswith(";"):
            prop, _, value = code[:-1].partition(" = ")
            stack[-1].props[prop] = value
            stack[-1].sites[prop] = site


def float_cells(match):
    # Linux dtc accepts decimal float cells. Stock dtc needs their IEEE-754 bits.
    return re.sub(r"(?<![\w.])-?\d+\.\d+(?![\w.])",
                  lambda n: "0x" + struct.pack(">f", float(n[0])).hex(), match[0])


def compile_tree(tmp, path):
    source = subprocess.check_output(
        ["cpp", "-nostdinc", "-undef", "-D__DTS__", "-x", "assembler-with-cpp",
         "-I", "include", path], cwd=tmp, text=True)
    files = set(re.findall(r'^# \d+ "(' + DT + r'/[^"]+\.dtsi?)"', source, re.M))
    source = re.sub(r"<[^<>;\"]*\d\.\d[^<>;\"]*>", float_cells, source)
    tree = subprocess.check_output(["dtc", "-q", "-I", "dts", "-O", "dts", "-T"],
                                   cwd=tmp, input=source, text=True)
    nodes = list(annotated(tree))
    if path not in files or not any(node.site for node in nodes):
        raise SystemExit(f"Missing preprocessor or dtc source locations for {path}")
    return files, nodes


# Only compare like functional blocks. Never infer port count from a sibling.
BLOCKS = {
    "gpu": "gpu", "avd": "video", "smc": "smc", "isp": "camera", "camera": "camera",
    "dcp": "display", "display": "display", "nvme": "nvme", "wifi0": "wifi",
    "bluetooth0": "bluetooth", "sound": "speakers", "aop_audio": "mics", "isp0": "camera", "sgx": "gpu",
    "pcie": "pcie", "wifi": "wifi", "bluetooth": "bluetooth",
    "dcpext0": "ext-display", "dcpext1": "ext-display",
    "pcie0": "pcie", "dwc3_0": "usb", "usb_drd0": "usb",
}
POLICY = re.compile(r"^(?:apple,(?:[jk]\d{3}\w*-|palm-|.*(?:hack|quirk|workaround))|aurora,minimal-boot)")
LOCAL = re.compile(r"-(?:j|k)\d{3}", re.I)


def inspect_tree(board, nodes, variant=False):
    for node in nodes:
        name, props = node.name, node.props
        for prop, site in node.sites.items():
            if not POLICY.search(prop) or prop == "apple,retention-workaround":
                continue
            if prop.startswith("apple,palm-"):
                fix = "Keep tool units in DT and move palm thresholds into the shared classifier."
            elif prop == "aurora,minimal-boot":
                fix = "Specify the RAM and CPU park handoff explicitly before retiring minimal boot."
            else:
                fix = "Describe the required capability in a shared binding and keep old DTBs working."
            board.add("DT", site, f"`{name}` uses `{prop}`. {fix}")
        if "simple-framebuffer" in props.get("compatible", ""):
            if re.search(r"0x0*[1-9a-f]", props.get("reg", "")):
                board.add("DT", node.sites["reg"], "Replace the fixed framebuffer range with a loader-filled reservation and verify DCP takeover.")
        if variant:
            continue
        if re.fullmatch(r"(?:usb_drd|dwc3_|dcpext|pcie)\d+", name) and name not in BLOCKS:
            # Extra ports can be unpopulated. Record only explicit local holds.
            if props.get("status") == '"disabled"' and LOCAL.search(node.sites["status"][0]):
                board.add("Verify", node.sites["status"],
                          f"Check whether disabled `{name}` has a populated port and a loader handoff.")
            continue
        if name not in BLOCKS or not board.present(BLOCKS[name]):
            continue
        if "compatible" not in props and "status" not in props:
            continue
        board.nodes[name] = node
        if props.get("status") == '"disabled"':
            site = node.sites["status"]
            feature = BLOCKS[name]
            # A working row or loader-owned node contradicts a static disable.
            if name == "sound":
                board.add("Disabled", site, "Speaker card held off. Require a validated protection profile and working sense path. Keep muted until then.")
                continue
            confirmed = board.states.get(feature) == "❌" and LOCAL.search(site[0])
            board.add("Disabled" if confirmed else "Verify", site,
                      f"`{name}` disabled. Check live status and {feature} handoff before enabling providers.")


def inspect_dts(repo, rev, boards):
    paths = git(repo, "ls-tree", "-r", "--name-only", rev, "--", DT, "include/dt-bindings",
                "include/uapi/linux/input-event-codes.h").decode().splitlines()
    files = dict(blobs(repo, rev, [p for p in paths if p.endswith((".dts", ".dtsi", ".h"))]))
    files["include/dt-bindings/input/linux-event-codes.h"] = files["include/uapi/linux/input-event-codes.h"]
    with tempfile.TemporaryDirectory() as tmp:
        for path, data in files.items():
            dest = Path(tmp, path)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(data)
        for b in boards.values():
            base = f"{DT}/{b.soc.lower()}-{b.id}"
            for path in sorted(files):
                if path == base + ".dts" or (path.startswith(base + "-") and path.endswith(".dts")):
                    included, nodes = compile_tree(tmp, path)
                    variant = path != base + ".dts"
                    if not variant:
                        b.files = included
                        for src in sorted(included):
                            for line, inc in enumerate(files[src].splitlines(), 1):
                                link = re.match(r'\s*#include\s+"([^"]+)"', inc)
                                if link:
                                    b.includes[f"{DT}/{link[1]}"] = (src, line)
                        if not any(re.search(r"/t[0-9x]+(?:-base|-die0|-common|-peripherals)?\.dtsi$", p) for p in included):
                            b.add("DT", next(node.site for node in nodes if node.name == "/"),
                                  "No base SoC include. Extract common blocks incrementally, preserving installed loader paths and resource names.")
                    inspect_tree(b, nodes, variant)
                    for src in included:
                        for n, line in enumerate(files[src].splitlines(), 1):
                            if re.search(r"\b(?:TODO|FIXME|HACK|workaround)\b", line, re.I):
                                if re.search("retention|workaround instance|workaround words", line, re.I):
                                    continue
                                note = line.strip(" \t/*")[:85]
                                b.add("DT" if LOCAL.search(src) else "Shared", (src, n),
                                      f"`{note}` — verify against the hardware and replace the provisional setting.")


def compare(boards):
    families = defaultdict(list)
    for b in boards.values():
        if b.files:
            families[b.soc, b.chip].append(b)
    for peers in families.values():
        if len(peers) < 2:
            continue
        # Prefer coverage before low debt so an empty tree cannot win by omission.
        def rank(b):
            return (b.id != "j713", -len(b.nodes), b.score(), b.id)

        ref = min(peers, key=rank)
        for b in peers:
            b.reference = ref.id
            for key, other in ref.nodes.items():
                if not b.present(BLOCKS[key]) or b is ref:
                    continue
                node = b.nodes.get(key)
                if not node:
                    if key in ("dcpext0", "dcpext1", "aop_audio", "sound"):
                        continue
                    if any(BLOCKS[k] == BLOCKS[key] for k in b.nodes):
                        continue
                    if key in ("wifi0", "bluetooth0") and b.facts.get("wireless.wifi") != ref.facts.get("wireless.wifi"):
                        continue
                    b.add("Verify", other.site,
                          f"No matching `{key}` label. Check alternate bindings before sharing {ref.id}'s provider.")
                    continue
                for prop in ("reg", "phys", "clocks", "power-domains", "apple,pmp-report"):
                    if prop not in other.props or node.props.get(prop) == other.props[prop]:
                        continue
                    if prop not in node.props and prop != "apple,pmp-report":
                        continue
                    if node.props.get("compatible") != other.props.get("compatible"):
                        continue
                    b.add("Verify", node.sites.get(prop, node.site),
                          f"Check `{key}.{prop}` against {ref.id} ({other.sites[prop][0].split('/')[-1]}:{other.sites[prop][1]}). Preserve verified routing and trims.")
            # Compare full functional nodes, excluding dtc-assigned phandles.
            for key, node in b.nodes.items():
                if not LOCAL.search(node.site[0]) or "reg" not in node.props:
                    continue
                def signature(n):
                    return {k: v for k, v in n.props.items() if k != "phandle"}
                for peer in peers:
                    other = peer.nodes.get(key)
                    if other and node.site != other.site and signature(node) == signature(other):
                        target = f"{Path(other.site[0]).name}:{other.site[1]}"
                        b.add("DT", node.site, f"Identical `{key}` properties at `{target}`. Share the common definition and diff both DTBs.")
                        break
            common = set.intersection(*(peer.files for peer in peers if peer != b))
            for path in sorted((common - b.files) & ref.includes.keys()):
                if len(peers) < 3 or LOCAL.search(path) or not path.endswith(".dtsi"):
                    continue
                if not re.match(r"t\d+(?:-peripherals)?\.dtsi$", Path(path).name):
                    continue
                b.add("Verify", ref.includes[path],
                      f"Other {b.soc} peers include `{Path(path).name}`. Check for duplicated SoC resources.")


# Strip comments and Rust unit test modules without changing line numbers.
LEX = re.compile(r'"(?:\\.|[^"\\])*"|//[^\n]*|/\*.*?\*/', re.S)
LITERAL = re.compile(rf'"(?:apple,)?({BOARD}?)(?:ap)?(-[a-z0-9,-]+)?"', re.I)
IDENT = re.compile(rf"(?<![a-z0-9])({BOARD})(?![a-z0-9])", re.I)
NUMERIC = {("T8142", 0x24): "j813", ("T8152", 0x24): "j873g", ("T6040", 4): "j614s"}


def production_lines(code):
    code = LEX.sub(lambda m: m[0] if m[0][0] == '"' else " " + "\n" * m[0].count("\n"), code)
    depth = 0
    for n, line in enumerate(code.splitlines(), 1):
        if depth or re.match(r"\s*mod (?:tests|\w+_tests)\s*\{", line):
            depth += line.count("{") - line.count("}")
            continue
        yield n, line


def target(path):
    for pattern, fix in (
        ("apple-dart-dcp", "Validate the retained DART mappings and provider links instead of enumerating target types."),
        ("adt.rs", "Intern GPU quirk capabilities without reserving model names. Test repeated host replacement."),
        ("mt7932", "Match the Bluetooth transport and PCIe function. Check probe, reset and resume."),
        ("25g83|payload_profile", "Validate the handoff record format and DCP firmware before activating the profile."),
        ("gpio-macsmc", "Use SMC output templates and retain the fallback only for older DTBs."),
        ("dapf", "Select the consumer by its DART and validated filter ranges. Preserve firmware ownership."),
        ("display|dcp|iomfb|drm/apple", "Match the DCP route and firmware profile. Test takeover and fallback."),
        ("gpu|asahi|aurora", "Select by GPU ID and firmware power profile. Check unsupported variants still fail closed."),
        ("usb|atc|cio|thunderbolt", "Select the port by PHY and controller links. Verify attach and sleep on a sibling."),
        ("hid|input", "Use the report format and device capabilities. Replay normal and unsupported input."),
        ("pcie", "Follow the host and endpoint mappings. Preserve stream and reset checks."),
        ("smc|pmp|clpc", "Select the provider by advertised keys and power domains. Verify limits on a sibling."),
        ("audio|sound", "Select by codec topology and sense channels. Preserve speaker protection."),
    ):
        if re.search(pattern, path):
            return fix
    return "Match the device capability or firmware interface. Test both sides of the gate."


def source_sites(kind, path, code, boards):
    if re.search(r"(?:^|[/_-])(?:kunit|tests?)(?:[/_.-]|$)", path):
        return
    lines = dict(production_lines(code))
    for n, line in lines.items():
        if not re.search(r"[jk]\d{3}|board(?:_id)?\s*[!=]=", line, re.I):
            continue
        if re.search(r"\b(?:printf|pr_\w+|dev_(?:info|warn|err|dbg)|assert\w*)[!(]", line):
            continue
        seen = set()
        for match in LITERAL.finditer(line):
            key, suffix = match[1].lower(), match[2]
            if key not in boards:
                continue
            seen.add(key)
            if not suffix and not match[0].startswith('"apple,') and re.search(r"\.name\s*=|board:|\?", line):
                continue
            if suffix:
                if re.search("macaudio|pcm-|touchbar|pmu-rtc|panel", suffix):
                    continue
                if not match[0].startswith('"apple,'):
                    continue
                if ".compatible" in line and "==" not in line:
                    continue
                action = f"Board-specific binding `{match[0][1:-1]}`. Use a capability binding with legacy read support."
            elif "ftab.bin" in line or "panel-" in line:
                continue
            else:
                action = "Board ID gate or table. " + target(path)
            if path == "src/kboot.c" and key in ("j293", "j493"):
                action = "Resolve the Touch Bar through its SPI and ADT links instead of selecting a model path."
            boards[key].add(kind, (path, n), action)
        if kind in ("Aura", "Mesa"):
            number = re.search(r"\bboard(?:_id)?\s*[!=]=\s*(0x[\da-f]+|\d+)\b", line, re.I)
            if number and not seen:
                context = " ".join(lines.get(i, "") for i in range(n - 4, n + 1))
                for soc in re.findall(r"\bT\d{4}\b", context):
                    key = NUMERIC.get((soc, int(number[1], 0)))
                    if key in boards:
                        boards[key].add(kind, (path, n), "Numeric board gate. " + target(path))
        # A board-named flag may describe a reusable protocol, not an ID test.
        # Retain branch sites for review without scoring identifier names.
        if re.search(r"\b(?:if|else if|return|match|case)\b|&&|\|\|", line):
            identifiers = re.sub(r'"[^"]*"', "", line)
            for key in {m[1].lower() for m in IDENT.finditer(identifiers)} - seen:
                if key in boards and (kind in ("Aura", "Mesa") or re.search("apple|asahi|aurora|brcm|macsmc|tipd|magicmouse", path)):
                    label = "Mesa verify" if kind == "Mesa" else "Verify"
                    boards[key].add(label, (path, n),
                                    f"{kind} board-named branch. Confirm it tests a capability before renaming.")


def scan_code(repo, rev, kind, boards):
    roots = {"Kernel": ("drivers", "sound"), "Aura": ("src", "rust"), "Mesa": ("src",)}[kind]
    extensions = ("c", "h", "rs", "S") + (("cpp", "cc", "hpp") if kind == "Mesa" else ())
    globs = [f"{d}/*.{ext}" for d in roots for ext in extensions]
    result = subprocess.run(
        ["git", "-C", repo, "grep", "--threads=4", "-ilE", r"[jk][0-9]{3}|board(_id)? *[!=]=",
         rev, "--", *globs], env=dict(os.environ, GIT_NO_LAZY_FETCH="1", LC_ALL="C"),
        capture_output=True, text=True, check=False)
    if result.stderr:
        raise SystemExit(result.stderr)
    if result.returncode == 1:
        if not git(repo, "ls-tree", rev, "--", *roots):
            raise SystemExit(f"Missing {kind} source tree in {repo} at {rev}")
        return
    result.check_returncode()
    paths = [line.split(":", 1)[1] for line in result.stdout.splitlines()]
    for path, code in blobs(repo, rev, paths):
        source_sites(kind, path, code, boards)


def render(boards, linux, aura, mesa=None):
    commits = {"linux": linux, "aura": aura}
    if mesa:
        commits["mesa"] = mesa
    sources = (" and " if not mesa else ", ").join(
        f"[{repo.title()} `{sha}`](https://github.com/aurora-silicon/{repo}/tree/{sha})"
        for repo, sha in commits.items()
    )
    kinds = [kind for kind in KINDS if mesa or kind != "Mesa"]
    ranked = sorted(boards.values(), key=lambda b: (-b.score(), b.id))
    out = [
        "# Board standardization Wall of Shame", "",
        "Pick a checkbox, follow the source at the pinned revision, then check the board’s validation evidence. "
        "Scores count cleanup sites. See the validation pages for hardware support.", "",
        f"Sources are {sources}. See [scope and regeneration](docs/board-audit.md).", "",
        "Follow the J713 cleanup. [Find the radio by its PCIe mapping](https://github.com/aurora-silicon/linux/commit/bc931ac277) "
        "and [MTP by its IOMMU link](https://github.com/aurora-silicon/linux/commit/1e248a479b). "
        "Keep stream, IRQ, ownership and firmware checks. "
        "[Leave palm policy to the classifier](https://github.com/aurora-silicon/linux/commit/13c62a0270f6) "
        "and keep physical units in DT.", "",
        "## Ranked cleanup queue", "",
        dashboard.summary(boards), "",
        "| Board | SoC | Total | DT | Kernel quirks | Aura | Disabled |" + (" Mesa |" if mesa else ""),
        "|---|---|---:|---:|---:|---:|---:|" + ("---:|" if mesa else ""),
    ]
    for b in ranked:
        counts = " | ".join(str(b.score(k)) for k in kinds)
        out.append(f"| [{b.id.upper()}](#{b.id}) | {b.soc} | {b.score()} | {counts} |")
    out.extend(["", "## Checklists", "",
                "One point per board, file and repair target. Line numbers after the first link are additional sites in the same file. "
                "Shared TODOs, uncertain matches and loader checks are outside the score. "
                "Zero means no scored match in this scan. See coverage on each board.", ""])
    for b in ranked:
        out.extend([f"### {b.id.upper()}", "", f"[Hardware and validation](Boards/{b.id}.md) · {b.detail()}", ""])
        if not b.score():
            out.extend(["No scored matches.", ""])
        for scored in (True, False):
            rows = []
            for (kind, path, action), lines in sorted(b.items.items()):
                if (kind in KINDS) != scored:
                    continue
                repo = dashboard.repository(kind, path)
                sha = commits[repo]
                numbers = sorted(lines)
                cite = f"{repo}:{path}:{numbers[0]}"
                link = f"[`{cite}`](https://github.com/aurora-silicon/{repo}/blob/{sha}/{path}#L{numbers[0]})"
                if len(lines) > 1:
                    link += " (also " + ", ".join(map(str, numbers[1:])) + ")"
                mark = "[ ] " if scored else ""
                rows.append(f"- {mark}**{kind}** {link} — {action}")
            if not rows:
                continue
            if not scored:
                out.extend(["<details><summary>Unscored evidence to verify</summary>", ""])
            out.extend(rows + [""])
            if not scored:
                out.extend(["</details>", ""])
    return "\n".join(out).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for repo in ("linux", "aura"):
        parser.add_argument("--" + repo, type=Path, default=ROOT.parent / repo)
        parser.add_argument("--" + repo + "-ref", default="origin/main")
    parser.add_argument("--mesa", type=Path, help="Include public Mesa userspace sources")
    parser.add_argument("--mesa-ref", default="origin/aurora-wip")
    parser.add_argument("--history", type=Path, help="Defaults to wall_of_shame_history.json beside the report")
    parser.add_argument("--dashboard", type=Path, help="Write a self-contained HTML dashboard")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--output", type=Path, default=ROOT / "WALL_OF_SHAME.md")
    args = parser.parse_args()
    if args.aura_ref == "origin/main":
        origin = git(args.aura, "remote", "get-url", "origin").decode().strip()
        if not re.search(r"[:/]aurora-silicon/aura(?:\.git)?$", origin):
            parser.error("Use the public Aura repository or specify --aura-ref with its public commit.")
    linux = git(args.linux, "rev-parse", "--verify", args.linux_ref + "^{commit}").decode().strip()
    aura = git(args.aura, "rev-parse", "--verify", args.aura_ref + "^{commit}").decode().strip()
    boards = inventory()
    inspect_dts(args.linux, linux, boards)
    if not any(b.files for b in boards.values()):
        raise SystemExit("No matching Apple DTs in the Linux snapshot")
    scan_code(args.linux, linux, "Kernel", boards)
    scan_code(args.aura, aura, "Aura", boards)
    commits = {"linux": linux, "aura": aura}
    if args.mesa:
        commits["mesa"] = git(args.mesa, "rev-parse", "--verify", args.mesa_ref + "^{commit}").decode().strip()
        scan_code(args.mesa, commits["mesa"], "Mesa", boards)
    compare(boards)
    report = render(boards, **commits)
    history_path = args.history or args.output.with_name("wall_of_shame_history.json")
    today = datetime.now(timezone.utc).date()
    current = dashboard.snapshot(boards, commits, today)
    history, changed = dashboard.history_with(history_path, current)
    print(dashboard.delta(history, changed))
    if args.check:
        if args.output.read_text() != report:
            raise SystemExit(f"{args.output} needs regeneration")
        if changed:
            raise SystemExit(f"{history_path} needs regeneration")
        return
    if args.dashboard:
        revision = git(ROOT, "rev-parse", "HEAD").decode().strip()
        args.dashboard.write_text(dashboard.render(boards, current, history, changed, revision))
    args.output.write_text(report)
    if changed:
        dashboard.save_history(history_path, history)


if __name__ == "__main__":
    main()
