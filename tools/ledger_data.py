"""Chips and variants: every version of every Mac, its numbers and its parts, from ledger/*.yml.

One source per fact: names, years, ports and chips stay in boards.yml and chips.yml, results in status/. ledger/variants.yml
adds which versions of a chip and a Mac exist; fill_chips() and fill_boards() put its core counts and memory limits into the
chip and board records, so nobody writes them twice. tools/hv renders Variants.md, sections in Boards/ and data/ledger.json;
tools/ledger searches the same data.
"""
import json
import os
import re

import yaml

NAMES = ("variants", "identifiers", "parts", "parts-seen", "parts-firmware", "starts", "markers", "conflicts")
WHO = ("ours", "team", "outside tester", "teardown")
KINDS = {
    "nvram_flash": "NVRAM chip (NOR flash)", "other_flash": "Other small flash", "internal_storage": "Internal storage",
    "nand_flash": "Storage chips (NAND)", "memory_maker": "Memory", "panel_maker": "Display maker",
    "panel_controller": "Panel controller", "touch_id_sensor": "Touch ID sensor", "camera_sensor": "Camera",
    "ambient_light_sensor": "Ambient light sensor", "wifi_bluetooth": "Wi-Fi and Bluetooth",
    "speaker_amplifier": "Speaker amplifiers", "audio_codec": "Headphone codec", "usb_c_controller": "USB-C controllers",
    "usb_c_retimer": "USB-C signal chips", "usb_a_controller": "USB-A controller", "usb_hub": "USB hub",
    "ethernet": "Ethernet", "sd_card_reader": "SD card reader", "charger": "Charger", "battery_maker": "Battery maker",
    "battery_gauge": "Battery gauge", "touchpad_controller": "Touchpad controller", "nfc": "NFC",
    "display_or_board_helper": "Display helper chip"}
# Shown for every Mac, also when nobody has read them yet. Apple's firmware doesn't name a maker for them.
ALWAYS = ("nvram_flash", "internal_storage", "memory_maker")
MARK = {"working": "✅", "partial": "⚠️", "unknown": "❔", "untested": "⬜"}
SAY = {"working": "started", "partial": "ran, start only partly shown", "unknown": "the model has started, this version wasn't recorded",
       "untested": "no start recorded"}
LEGEND = ("✅ started · ⚠️ ran, start only partly shown · ❔ the model has started, but nobody recorded which version · "
          "⬜ no start recorded, which doesn't mean it can't work")
DIFFERS = ("cpu_cores", "gpu_cores", "touch_id_reader", "usb_c_ports")


def read_yaml(f):
    """yaml.safe_load with the C parser where there is one: about eight times faster."""
    return yaml.load(f, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))


def load(root):
    """All ledger files, or None in a tree without a ledger."""
    d = {}
    for n in NAMES:
        p = os.path.join(root, "ledger", f"{n}.yml")
        if not os.path.exists(p):
            return None
        with open(p) as f:
            d[n] = read_yaml(f)
    return d


def cores(v):
    return sum(v["cpu"].values())


def _uniq(xs):
    return list(dict.fromkeys(xs))


def _apple(offers):
    return " + ".join("apple-spec:" + u for u in _uniq(o["src"] for o in offers))


def _all_memory(o):
    return o["memory_gb"] + o.get("memory_gb_withdrawn", [])


def fill_chips(root, chips):
    """Add configs, gpu.cores and memory.max_gb, with their sources."""
    d = load(root)
    for c in chips if d else ():
        vs = [v for v in d["variants"]["variants"] if v["chip"] == c["id"]]
        if not vs:
            continue
        offers = [o for v in vs for o in v["offers"]]
        c["configs"] = [f"{cores(v)}-core CPU ({cpu_words(v['cpu'])}), {v['gpu_cores']}-core GPU" for v in vs]
        c.setdefault("gpu", {})["cores"] = sorted({v["gpu_cores"] for v in vs})
        c.setdefault("memory", {})["max_gb"] = max(m for o in offers for m in _all_memory(o))
        src = c.setdefault("src", {})
        src["configs"] = src["gpu.cores"] = _apple([v["offers"][0] for v in vs])
        src["memory.max_gb"] = _apple([max(offers, key=lambda o: max(_all_memory(o)))])
    return chips


def fill_boards(root, boards):
    """Add gpu_cores and memory_max_gb."""
    d = load(root)
    for b in boards if d else ():
        rows = [(v, o) for v in d["variants"]["variants"] for o in v["offers"] if o["board"] == b["id"]]
        if rows:
            b["gpu_cores"] = " or ".join(str(n) for n in sorted({v["gpu_cores"] for v, _ in rows}))
            b["memory_max_gb"] = max(m for _, o in rows for m in _all_memory(o))
            b.setdefault("src", {})["gpu_cores"] = b["src"]["memory_max_gb"] = _apple([o for _, o in rows])
    return boards


def cpu_words(cpu):
    if "super" in cpu:
        return " + ".join(f"{n} {k}" for k, n in cpu.items())
    return "+".join(f"{n}{k[0].upper()}" for k, n in cpu.items())


def size(n):
    return f"{n // 1000} TB" if n >= 1000 else f"{n} GB"


def sizes(xs):
    """[256, 512, 1000] -> '256, 512 GB, 1 TB'."""
    gb, tb = [str(x) for x in xs if x < 1000], [str(x // 1000) for x in xs if x >= 1000]
    return ", ".join([", ".join(p) + u for p, u in ((gb, " GB"), (tb, " TB")) if p])


def _board_state(st):
    """What the results in status/ say about a start of this board, or None."""
    boot = st.get("boot") or {}
    if boot.get("state") in ("working", "partial"):
        return boot["state"], boot.get("kernel")
    ran = [e for e in st.values() if (e or {}).get("state") in ("working", "partial")]
    return ("partial", None) if ran else None


def _status(root, b, vid, only, st, starts):
    here = [s for s in starts if s["board"] == b]
    hit = next((s for s in here if s["version"] == vid), None)
    if hit:
        return {k: hit[k] for k in ("state", "who", "kernel", "src", "note") if hit.get(k)}
    ran = _board_state(st)
    has_files = os.path.isdir(os.path.join(root, "evidence", b))
    if only and (ran or has_files):
        state, kernel = ran or ("partial", None)
        s = {"state": state, "src": f"Boards/{b}.md#validation" if ran else f"evidence/{b}"}
        return {**s, "kernel": str(kernel)} if kernel else s
    if any(s["version"] is None for s in here) or ((ran or has_files) and not here):
        return {"state": "unknown"}
    return {"state": "untested"}


def models(root, boards, read_status):
    """One entry per board of the ledger: its versions, how to tell them apart, its numbers and parts."""
    d = load(root)
    if not d:
        return []
    out = []
    for b in boards:
        bid = b["id"]
        rows = [(v, o) for v in d["variants"]["variants"] for o in v["offers"] if o["board"] == bid]
        if not rows:
            continue
        st = read_status(bid) or {}
        vers = []
        for v, o in rows:
            vid = v["id"] + (f":{o['version']}" if o.get("version") else "")
            e = {"id": f"{bid}:{vid}", "variant": v["id"], "cpu_cores": cores(v), "cpu": v["cpu"], "gpu_cores": v["gpu_cores"]}
            e.update({k: o[k] for k in ("touch_id_reader", "usb_c_ports") if k in o})
            e.setdefault("touch_id_reader", b.get("touch_id") == "built-in")
            e.update(memory_gb=o["memory_gb"], storage_gb=o["storage_gb"], bandwidth_gbs=v["bandwidth_gbs"])
            e.update({k: o[k] for k in ("memory_gb_withdrawn", "nano_texture", "ethernet", "note") if k in o})
            e.update(source=o["src"], start=_status(root, bid, vid, len(rows) == 1, st, d["starts"]["starts"]))
            vers.append(e)
        differs = [k for k in DIFFERS if len({x.get(k) for x in vers}) > 1]
        tell = differs + [k for k in ("nano_texture", "ethernet") if any(x.get(k) for x in vers)] + ["memory_gb"]
        out.append({"board": bid, "name": b.get("product") or b["name"], "chip": b["chip"], "soc": b["soc"],
                    "identifiers": identifiers(d, b), "differs_in": differs, "tell_apart": tell, "versions": vers,
                    "parts": parts(d, bid)})
    return out


def identifiers(d, b):
    i = d["identifiers"]["boards"][b["id"]]
    return {"model_identifier": b.get("apple_model"), "chip_id": "0x" + b["soc"][1:].lower(),
            "cpu_id_parts": d["identifiers"]["cpu_id_parts"].get(b["soc"]), "fcc_ids": ["BCG" + a for a in i["a_numbers"]], **i}


def parts(d, bid):
    """{kind: {part: {count, seen: [...]}}}. No 'seen' = only named by Apple's firmware."""
    fw = d["parts-firmware"]["boards"].get(bid, {})
    out = {}
    for kind in KINDS:
        ps = {p: {"count": n} for p, n in (fw.get(kind) or {}).items()}
        for s in d["parts-seen"]["seen"]:
            if s["board"] == bid and d["parts"]["parts"][s["part"]]["kind"] == kind:
                ps.setdefault(s["part"], {}).setdefault("seen", []).append({k: x for k, x in s.items() if k not in ("board", "part")})
        if ps or kind in ALWAYS:
            out[kind] = ps
    return out


def skus(ms):
    """Every combination of version, memory, glass and Ethernet. From Apple's option lists, not from the shop."""
    out = []
    for m in ms:
        for v in m["versions"]:
            for mem in v["memory_gb"] + v.get("memory_gb_withdrawn", []):
                for glass in ["standard", "nano-texture"] if v.get("nano_texture") else ["standard"]:
                    for eth in v.get("ethernet") or [None]:
                        s = {"version": v["id"], "memory_gb": mem, "storage_gb": v["storage_gb"], "touch_id_reader": v["touch_id_reader"]}
                        if v.get("nano_texture"):
                            s["glass"] = glass
                        if eth:
                            s["ethernet"] = eth
                        if mem not in v["memory_gb"]:
                            s["withdrawn"] = True
                        out.append(s)
    return out


def validate(root, boards, chips):
    d = load(root)
    if not d:
        return []
    errs, bids, cids = [], {b["id"]: b for b in boards}, {c["id"] for c in chips}

    def need(ok, msg):
        if not ok:
            errs.append(f"ledger/{msg}")

    pairs, ids = {}, set()
    for v in d["variants"]["variants"]:
        w = f"variants.yml:{v['id']}"
        need(v["id"] not in ids, f"{w}: used twice")
        ids.add(v["id"])
        need(v["chip"] in cids, f"{w}: unknown chip {v['chip']}")
        need(v["id"] == f"{v['chip'].removesuffix('-14c').removesuffix('-16c')}-{cores(v)}c{v['gpu_cores']}g", f"{w}: the id doesn't match the core counts")
        for o in v["offers"]:
            b = bids.get(o["board"])
            need(b and b.get("chip") == v["chip"], f"{w}: board {o['board']} is unknown or has another chip")
            need(str(o.get("src", "")).startswith("https://support.apple.com/"), f"{w}: {o['board']} has no Apple page")
            key = v["id"] + (f":{o['version']}" if o.get("version") else "")
            need(key not in pairs.setdefault(o["board"], {}), f"{w}: {o['board']} is listed twice")
            pairs[o["board"]][key] = o
    for b in boards:
        if b.get("easter_egg"):
            continue
        need(b["id"] in pairs, f"variants.yml: {b['id']} is in no version")
        i = d["identifiers"]["boards"].get(b["id"])
        need(i and i.get("a_numbers") and i.get("board_id"), f"identifiers.yml: {b['id']} is missing or has no A number or board id")
        need(b["id"] in d["parts-firmware"]["boards"], f"parts-firmware.yml: {b['id']} is missing")
        for k in ("gpu_cores", "memory_max_gb"):
            need(k not in _raw(root, "boards.yml", "boards", b["id"]), f"variants.yml has {k} of {b['id']}: remove it from boards.yml")
    known = [(bids[x]["soc"], i["board_id"]) for x, i in d["identifiers"]["boards"].items() if x in bids]
    need(len(set(known)) == len(known), "identifiers.yml: two boards share a chip id and a board id")
    for s in d["starts"]["starts"]:
        w = f"starts.yml:{s['board']}:{s['version']}"
        need(s["version"] is None or s["version"] in pairs.get(s["board"], {}), f"{w}: no such version")
        need(s["state"] in ("working", "partial") and s["who"] in WHO[:3], f"{w}: bad state or who")
        need(_public(root, s.get("src")), f"{w}: src must be a web page or a file in this repository")
    cat = d["parts"]["parts"]
    for i, p in cat.items():
        need(p["kind"] in KINDS and p.get("driver"), f"parts.yml:{i}: unknown kind, or no driver line")
    for s in d["parts-seen"]["seen"]:
        w = f"parts-seen.yml:{s['board']}:{s['part']}"
        need(s["part"] in cat and s["board"] in pairs and s["who"] in WHO, f"{w}: unknown part, board or who")
        need(s.get("version") is None or s["version"] in pairs.get(s["board"], {}), f"{w}: no such version")
        need(_public(root, s.get("src")) or (s["who"] in WHO[:2] and s.get("read")), f"{w}: needs a public src, or the month we read it")
    for b, ks in d["parts-firmware"]["boards"].items():
        for k, ps in ks.items():
            need(k == "nvram_bus" or all(cat.get(p, {}).get("kind") == k for p in ps), f"parts-firmware.yml:{b}: {k} names an unknown part")
    return errs


def _raw(root, name, key, bid, cache={}):
    p = os.path.join(root, name)
    k = (p, os.path.getmtime(p))
    if k not in cache:
        with open(p) as f:
            cache[k] = {x["id"]: x for x in read_yaml(f)[key]}
    return cache[k][bid]


def _public(root, src):
    src = str(src or "")
    return src.startswith("https://") or (src.startswith("evidence/") and os.path.exists(os.path.join(root, src)))


# ---------------------------------------------------------------- words and pages

def _link(src, rel):
    return src if src.startswith("https://") else rel + src


def differs_words(m, v):
    x = f"{v['cpu_cores']} CPU / {v['gpu_cores']} GPU cores"
    if "touch_id_reader" in m["differs_in"]:
        x += ", with Touch ID reader" if v["touch_id_reader"] else ", without Touch ID reader"
    if "usb_c_ports" in m["differs_in"]:
        x += f", {v['usb_c_ports']} USB-C ports"
    return x


def start_words(s, rel=""):
    x = SAY[s["state"]]
    more = [s.get("who"), f"kernel `{s['kernel'][:12]}`" if s.get("kernel") else None]
    if any(more):
        x += " (" + ", ".join(filter(None, more)) + ")"
    return f"{MARK[s['state']]} [{x}]({_link(s['src'], rel)})" if s.get("src") else f"{MARK[s['state']]} {x}"


def options(v):
    x = ["nano-texture glass"] if v.get("nano_texture") else []
    if v.get("ethernet"):
        x.append("Ethernet " + " or ".join(v["ethernet"]))
    return ", ".join(x)


def memory_words(v):
    old = v.get("memory_gb_withdrawn")
    return sizes(v["memory_gb"]) + (f" (earlier also {sizes(old)})" if old else "")


def part_name(p):
    x = " ".join(filter(None, [p["maker"], p["name"]]))
    return f"{x} (id `{p['jedec_id']}`, {p['size_bytes'] >> 20} MB)" if p.get("jedec_id") else x


def _seen_words(m, ss, rel):
    if not ss:
        return "named by Apple's firmware, not read on a Mac"
    vs, out = {v["id"].split(":", 1)[1]: v for v in m["versions"]}, []
    for s in ss:
        t = "teardown" if s["who"] == "teardown" else f"read on a Mac ({s['who']}" + (f", {s['read']}" if s.get("read") else "") + ")"
        t = f"[{t}]({_link(s['src'], rel)})" if s.get("src") else t
        more = [s.get("note")]
        if len(vs) > 1 and s.get("version") in vs:
            more.insert(0, differs_words(m, vs[s["version"]]).split(", ", 1)[-1])
        more = "; ".join(filter(None, more))
        out.append(t + (f": {more}" if more else ""))
    return "<br>".join(_uniq(out))


def board_section(d, m):
    """The 'Versions', 'Numbers' and 'Parts' sections of Boards/<board>.md."""
    n = len(m["versions"])
    out = [f"## Versions of this Mac", "",
           "Apple sells it in one version." if n == 1 else f"Apple sells {n} versions under this model. A start on one never counts for another. "
           "The results under Validation are for the model as a whole.", "",
           "| Version | Memory | Storage | Options | Start |", "|---|---|---|---|---|"]
    for v in m["versions"]:
        out.append(f"| [{differs_words(m, v)}]({v['source']}) | {memory_words(v)} | {sizes(v['storage_gb'])} | {options(v)} | {start_words(v['start'], '../')} |")
    out += ["", LEGEND + ".", ""]
    out += [f"- {v['note']}" for v in m["versions"] if v.get("note")]
    mk = d["markers"]["markers"]
    if m["differs_in"]:
        out += ["How software can tell them apart:", ""]
        out += [f"- **{mk[k]['what']}:** {mk[k]['seen_by']} {mk[k]['aurora']}" for k in m["differs_in"]] + [""]
    i = m["identifiers"]
    row = [("Model identifier", i["model_identifier"] + (f" (Apple's page says {', '.join(i['apple_pages_say'])})" if i.get("apple_pages_say") else "")),
           ("A number", ", ".join(i["a_numbers"])), ("FCC id", ", ".join(i["fcc_ids"])),
           ("Board", f"{i['board_config']}, board id {i['board_id']}"), ("Chip id", i["chip_id"]),
           ("CPU id parts", ", ".join(i["cpu_id_parts"] or [])), ("Device tree", ", ".join(i["device_trees"])),
           ("First macOS", f"{i['first_macos']} ({i['first_build']})"), ("Colors", ", ".join(i["colors"])),
           ("Part numbers", ", ".join(i.get("part_numbers", [])) + (f" (shared with {', '.join(i['part_numbers_shared_with'])})" if i.get("part_numbers_shared_with") else ""))]
    out += ["## Numbers", "", "| What | Value |", "|---|---|"] + [f"| {k} | {v} |" for k, v in row if v]
    out += ["", "## Parts", "", "Two Macs of the same model can have parts from different makers. The driver column says whether the Aurora "
            "kernel knows the part, not whether the feature works: that is under Validation.", "",
            "| What | Part | Driver | How we know |", "|---|---|---|---|"]
    cat = d["parts"]["parts"]
    for kind, ps in m["parts"].items():
        if not ps:
            out.append(f"| {KINDS[kind]} | not read yet | | |")
        for p, x in ps.items():
            num = f" × {x['count']}" if x.get("count", 1) > 1 else ""
            out.append(f"| {KINDS[kind]} | {part_name(cat[p])}{num} | {cat[p]['driver']} | {_seen_words(m, x.get('seen'), '../')} |")
    return out + [""]


def render_page(d, ms, chips):
    by = {m["board"]: m for m in ms}
    vs = d["variants"]["variants"]
    allv = [(m, v) for m in ms for v in m["versions"]]
    count = {s: sum(v["start"]["state"] == s for _, v in allv) for s in MARK}
    out = ["# Chips and variants", "", "[Back to the board](README.md) · [Chips](Chips.md) · [GPUs](GPUs.md) · [Boards](Boards/README.md)", "",
           f"Every version of every Apple silicon Mac: {len(vs)} chip variants in {len(ms)} models, {len(allv)} versions in all. "
           "Each version has its own line and its own mark.", "",
           LEGEND + ".", "",
           f"So far: {count['working']} ✅, {count['partial']} ⚠️, {count['unknown']} ❔, {count['untested']} ⬜. "
           "**Do you have one of the ❔ or ⬜?** [Tell us](CONTRIBUTING.md), one start is enough.", "",
           "Search it: `tools/ledger find A3404`, `tools/ledger variants j700`, `tools/ledger filter --soc T6050 --never-run` "
           "([how to](CONTRIBUTING.md#chips-variants-and-parts)). For scripts: [`data/ledger.json`](data/ledger.json).", ""]
    fams = _uniq(c["family"] for c in chips if any(v["chip"] == c["id"] for v in vs))
    out += ["Go to: " + " · ".join([f"[{f}](#{f.lower().replace(' ', '-')})" for f in fams]
                                   + ["[No start recorded](#no-start-recorded)", "[NVRAM chips](#nvram-chips)", "[Where sources disagree](#where-sources-disagree)"]), ""]
    for f in fams:
        out += [f"## {f}", ""]
        for c in (c for c in chips if c["family"] == f):
            mine = [v for v in vs if v["chip"] == c["id"]]
            if not mine:
                continue
            md = c.get("media") or {}
            facts = [c["soc"], c.get("process"), f"{(c.get('gpu') or {}).get('gen')} GPU", f"{c['dies']} dies" if c.get("dies", 1) > 1 else None,
                     f"{md['ave']} video encode and {md['prores']} ProRes engine{'s' if md['prores'] > 1 else ''}" if md.get("ave") and md.get("prores") else None]
            out += [f"### {c['name']}", "", " · ".join(x for x in facts if x) + f" · [more](Chips.md#{re.sub(r'[^a-z0-9 -]', '', c['name'].lower()).replace(' ', '-')})", "",
                    "| CPU cores | GPU cores | Mac | Memory | Bandwidth | Storage | Options | Start |", "|---|---|---|---|---|---|---|---|"]
            for v in mine:
                for m in ms:
                    for x in m["versions"]:
                        if x["variant"] != v["id"]:
                            continue
                        extra = {True: ", with Touch ID reader", False: ", without Touch ID reader"}[x["touch_id_reader"]] if "touch_id_reader" in m["differs_in"] else ""
                        extra += f", {x['usb_c_ports']} USB-C ports" if x.get("usb_c_ports") else ""
                        out.append(f"| {x['cpu_cores']} ({cpu_words(x['cpu'])}) | {x['gpu_cores']} | [{m['name']}](Boards/{m['board']}.md#versions-of-this-mac) `{m['board']}`{extra} | "
                                   f"{memory_words(x)} | {' or '.join(map(str, x['bandwidth_gbs']))} GB/s | {sizes(x['storage_gb'])} | {options(x)} | {start_words(x['start'])} |")
            out.append("")
    name = {c["id"]: c["name"].split(" (")[0] for c in chips}
    states = {v["id"]: {x["start"]["state"] for _, x in allv if x["variant"] == v["id"]} for v in vs}
    out += ["## No start recorded", "", "Chip variants that nobody has recorded a start of, in any Mac:", ""]
    out += [f"- **{name[v['chip']]}, {cores(v)} CPU / {v['gpu_cores']} GPU cores:** " + ", ".join(f"[{by[o['board']]['name']}](Boards/{o['board']}.md)" for o in v["offers"])
            for v in vs if states[v["id"]] == {"untested"}]
    out += ["", "Models that nobody has recorded a start of:", ""]
    out += [f"- [{m['name']}](Boards/{m['board']}.md) (`{m['board']}`)" for m in ms if {v["start"]["state"] for v in m["versions"]} == {"untested"}]
    cat = d["parts"]["parts"]
    out += ["", "## NVRAM chips", "", "The small flash chip that holds the NVRAM, and with it the choice of the default system. Apple uses several makers, "
            "also within one model, and its firmware never names the maker.", "", "| Chip | Id | Size | Driver | Seen in |", "|---|---|---|---|---|"]
    for i, p in cat.items():
        if p["kind"] == "nvram_flash":
            where = [f"[`{m['board']}`](Boards/{m['board']}.md#parts)" + (" (teardown)" if all(s["who"] == "teardown" for s in x["seen"]) else "")
                     for m in ms if (x := m["parts"]["nvram_flash"].get(i))]
            out.append(f"| {' '.join(filter(None, [p['maker'], p['name']]))} | {p.get('jedec_id', 'not read')} | {str(p['size_bytes'] >> 20) + ' MB' if p.get('size_bytes') else 'not known'} | {p['driver']} | {', '.join(where)} |")
    out += ["", "## Where sources disagree", ""]
    for c in d["conflicts"]["conflicts"]:
        out += [f"- **{c['topic']}.** We use: {c['we_use']}"] + [f"  - [{s['who']}]({s['url']}): {s['value']}" for s in c["says"]]
    out += ["", "Sources and licenses: [ledger/SOURCES.md](ledger/SOURCES.md)."]
    return "\n".join(out) + "\n"


def series_section(ms, gb):
    """One line per version for a series or product page, so that versions are never mixed up there."""
    ids = {b["id"] for b in gb}
    rows = [(m, v) for m in ms if m["board"] in ids for v in m["versions"]]
    if not rows:
        return []
    out = ["## Versions", "", "The table above is per model. A start counts only for the version it was made on "
           "([all chips and variants](../Variants.md)):", "", "| Mac | Version | Start |", "|---|---|---|"]
    out += [f"| [{m['name']}](../Boards/{m['board']}.md#versions-of-this-mac) `{m['board']}` | {differs_words(m, v)} | {start_words(v['start'], '../')} |" for m, v in rows]
    return out + ["", LEGEND + ".", ""]


def export(root, d, ms, repo):
    out = {"schema_version": 1, "source": f"{repo} (generated by tools/hv render from ledger/, boards.yml, chips.yml and status/)",
           "read": str(d["variants"]["read"]), "models": ms, "parts": d["parts"]["parts"], "markers": d["markers"]["markers"], "skus": skus(ms)}
    text = json.dumps(out, indent=1, ensure_ascii=False, default=str)
    # Short lists on one line keep the file readable and its diffs small.
    text = re.sub(r"\[\n\s+([^\[\]{}]*?)\n\s+\]", lambda m: "[" + re.sub(r"\n\s+", " ", m[1]) + "]", text)
    with open(os.path.join(root, "data", "ledger.json"), "w") as f:
        f.write(text + "\n")
