"""Hardware information base: chips.yml, gpus.yml, the hardware facts in boards.yml, and ledger/ (tools/ledger_data.py).

Used by tools/hv: `hv check` calls validate(), `hv render` calls render() (Chips.md, GPUs.md, Boards/).
Links: board.chip -> chips.yml id, chip.gpu.gen -> gpus.yml id. chips' board lists and gpus' chip lists are derived
from those links when rendering, so each fact is written once.

Every fact carries a source: an entry's `src:` map names one source per field path ("cpu", "gpu.cores", ...). A key
covers its children, and `default` covers every field without its own key. Source strings start with one of SOURCES.
"""
import datetime
import json
import os
import re


import ledger_data

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_URL = "https://github.com/aurora-silicon/hardware-validation"
ORG_URL = "https://github.com/aurora-silicon"
VALID_STATES = ("working", "partial", "broken", "untested", "na")

SOURCES = ("apple-spec:", "dt:", "adt:", "mesa:", "kernel:", "site:", "measured:", "asahi-docs:", "board:")
# Keys that are identity/bookkeeping, not facts: they need no source.
NO_SRC = {"id", "name", "soc", "group", "tester", "family", "tier", "src", "note", "easter_egg", "spec_url",
          "discussion", "chip", "boards", "chips", "variant", "mesa_chip"}
TIERS = ("base", "pro", "max", "ultra", "a-series", "dtk")
PIN_KEYS = ("label", "kernel", "aura", "firmware", "note")
_HEX_SHA_RE = re.compile(r"^[0-9a-f]{7,64}$")
_TBD_RE = re.compile(r"^(?:tbd|pending|unassigned|none)(?:\b|[\s(:-].*)?$", re.IGNORECASE)


def _load(name, key):
    p = os.path.join(ROOT, name)
    if not os.path.exists(p):
        return []
    with open(p) as f:
        return (ledger_data.read_yaml(f) or {}).get(key) or []


def chips():
    return ledger_data.fill_chips(ROOT, _load("chips.yml", "chips"))


def gpus():
    return _load("gpus.yml", "gpus")


def boards():
    return ledger_data.fill_boards(ROOT, _load("boards.yml", "boards"))


def feature_reports():
    p = os.path.join(ROOT, "feature-reports.yml")
    if not os.path.exists(p):
        return {}
    with open(p) as f:
        return (ledger_data.read_yaml(f) or {}).get("reports") or {}


def target_pin():
    """Return active release validation target pin from pin.yml, or {} if absent/unset."""
    p = os.path.join(ROOT, "pin.yml")
    if not os.path.exists(p):
        return {}
    with open(p) as f:
        doc = ledger_data.read_yaml(f) or {}
    pin = doc.get("pin") if isinstance(doc, dict) else None
    if not isinstance(pin, dict):
        return {}
    out = {}
    for k in PIN_KEYS:
        v = pin.get(k)
        if v is not None and str(v).strip():
            out[k] = str(v).strip()
    if not out.get("kernel") and not out.get("aura"):
        return {}
    return out


def _validate_pin(errs):
    p = os.path.join(ROOT, "pin.yml")
    if not os.path.exists(p):
        return
    with open(p) as f:
        doc = ledger_data.read_yaml(f)
    if doc is None:
        return
    if not isinstance(doc, dict) or not isinstance(doc.get("pin"), dict):
        errs.append("pin.yml: top-level must contain a 'pin' mapping")
        return
    pin = doc["pin"]
    for k, v in pin.items():
        if k not in PIN_KEYS:
            errs.append(f"pin.yml: unknown key {k} (allowed: {', '.join(PIN_KEYS)})")
        elif v is not None:
            if k in ("kernel", "aura", "label"):
                if not isinstance(v, str):
                    errs.append(f"pin.yml: pin.{k} must be a quoted string (got {type(v).__name__})")
            elif isinstance(v, bool) or not isinstance(v, (str, int, float)):
                errs.append(f"pin.yml: pin.{k} must be a scalar string")


def _is_placeholder(val):
    return not val or bool(_TBD_RE.match(str(val).strip()))


def _norm_tag(val):
    s = str(val).strip().lower()
    if re.fullmatch(r"v\d.*", s):
        s = s[1:]
    return s


def kernel_matches(row_kernel, pin_kernel):
    """True when row_kernel matches pin_kernel (exact or bare hex SHA prefix)."""
    if not pin_kernel:
        return True
    if _is_placeholder(pin_kernel):
        return False
    if row_kernel is None:
        return False
    rk = str(row_kernel).strip().lower()
    pk = str(pin_kernel).strip().lower()
    if not rk:
        return False
    if rk == pk:
        return True
    if _HEX_SHA_RE.fullmatch(rk) and _HEX_SHA_RE.fullmatch(pk):
        return rk.startswith(pk) or pk.startswith(rk)
    return False


def aura_matches(row_aura, pin_aura):
    """True when row_aura matches pin_aura (exact tag with optional leading v, or bare hex prefix)."""
    if not pin_aura:
        return True
    if _is_placeholder(pin_aura):
        return False
    if row_aura is None:
        return False
    ra = _norm_tag(row_aura)
    pa = _norm_tag(pin_aura)
    if not ra:
        return False
    if ra == pa:
        return True
    if _HEX_SHA_RE.fullmatch(ra) and _HEX_SHA_RE.fullmatch(pa):
        return ra.startswith(pa) or pa.startswith(ra)
    return False


def matches_pin(entry, pin):
    """True when entry satisfies pin, False when it does not, or None if no pin is active."""
    if not pin or (not pin.get("kernel") and not pin.get("aura")):
        return None
    if not isinstance(entry, dict):
        return False
    return kernel_matches(entry.get("kernel"), pin.get("kernel")) and aura_matches(entry.get("aura"), pin.get("aura"))


def is_stale_working(entry, pin):
    """True when entry is 'working' but was proven on a different/missing kernel or Aura."""
    if not isinstance(entry, dict) or entry.get("state") != "working":
        return False
    return matches_pin(entry, pin) is False


def format_pin_banner(pin, rel=""):
    """One-line Markdown banner naming the active target pin, or empty string if unset."""
    if not pin:
        return ""
    parts = []
    if pin.get("kernel"):
        k = pin["kernel"]
        if _HEX_SHA_RE.fullmatch(k.lower()):
            parts.append(f"kernel [`{k[:12]}`]({ORG_URL}/linux/commit/{k})")
        else:
            parts.append(f"kernel `{k}`")
    if pin.get("aura"):
        a = pin["aura"]
        if re.fullmatch(r"v\d[\w.+-]*", a):
            parts.append(f"Aura [`{a}`]({ORG_URL}/aura/releases/tag/{a})")
        else:
            parts.append(f"Aura `{a}`")
    if pin.get("firmware"):
        parts.append(f"firmware `{pin['firmware']}`")
    lbl = f" ({pin['label']})" if pin.get("label") else ""
    return f"Target pin{lbl}: " + " · ".join(parts) + f" ([`pin.yml`]({rel}pin.yml))"


def _validate_feature_reports(bids, errs):
    reports = feature_reports()
    if not isinstance(reports, dict):
        errs.append("feature-reports.yml: reports must be a map of board id -> feature reports")
        return
    disc_re = re.compile(r"https?://github\.com/aurora-silicon/[^/]+/discussions/")
    for bid, feats in reports.items():
        w = f"feature-reports.yml:{bid}"
        if bids and bid not in bids:
            errs.append(f"{w}: unknown board {bid}")
            continue
        if not isinstance(feats, dict):
            errs.append(f"{w}: must map feature keys to report lists")
            continue
        for fkey, items in feats.items():
            if not isinstance(items, list):
                errs.append(f"{w}.{fkey}: must be a list of reports")
                continue
            for idx, item in enumerate(items):
                iw = f"{w}.{fkey}[{idx}]"
                if not isinstance(item, dict):
                    errs.append(f"{iw}: report entry must be a mapping")
                    continue
                for req in ("date", "title", "detail", "url"):
                    val = item.get(req)
                    if val is None or not str(val).strip():
                        errs.append(f"{iw}: missing {req}")
                url = str(item.get("url") or "").strip()
                if disc_re.match(url):
                    errs.append(f"{iw}: stale GitHub discussion URL ({url}); link to hardware-validation or a PR/issue instead")


def _leaves(d, prefix=""):
    """Field paths of filled values (dicts recurse; lists and scalars are leaves)."""
    for k, v in d.items():
        if (k in NO_SRC and not prefix) or k == "note":
            continue
        p = f"{prefix}{k}"
        if isinstance(v, dict):
            yield from _leaves(v, p + ".")
        elif v not in (None, "", [], {}):
            yield p


def _covered(path, src):
    if "default" in src:
        return True
    parts = path.split(".")
    return any(".".join(parts[:i]) in src for i in range(1, len(parts) + 1))


def _check_src(where, e, errs):
    src = e.get("src") or {}
    if not isinstance(src, dict):
        errs.append(f"{where}: src must be a map of field -> source")
        return
    for k, v in src.items():
        # Several sources for one field are joined with " + ".
        if not isinstance(v, str) or not all(p.strip().startswith(SOURCES) for p in v.split(" + ")):
            errs.append(f"{where}: src.{k} must start with one of {', '.join(SOURCES)}")
    for p in _leaves(e):
        if not _covered(p, src):
            errs.append(f"{where}: field {p} has no source (add src.{p.split('.')[0]})")


def validate():
    errs = []
    cl, gl, bl = chips(), gpus(), boards()
    cids, gids = {}, {}
    for c in cl:
        w = f"chips.yml:{c.get('id')}"
        for k in ("id", "name", "family", "soc"):
            if not c.get(k):
                errs.append(f"{w}: missing {k}")
        if c.get("id") in cids:
            errs.append(f"{w}: duplicate id")
        cids[c.get("id")] = c
        if c.get("tier") and c["tier"] not in TIERS:
            errs.append(f"{w}: tier must be one of {TIERS}")
        if c.get("boards"):
            errs.append(f"{w}: boards are derived from boards.yml 'chip'; remove the list")
        _check_src(w, c, errs)
    for g in gl:
        w = f"gpus.yml:{g.get('id')}"
        if not g.get("id"):
            errs.append(f"{w}: missing id")
        if g.get("id") in gids:
            errs.append(f"{w}: duplicate id")
        gids[g.get("id")] = g
        if g.get("chips"):
            errs.append(f"{w}: chips are derived from chips.yml gpu.gen; remove the list")
        _check_src(w, g, errs)
    for c in cl:
        gp = c.get("gpu") or {}
        for gen in [gp.get("gen")] + list(gp.get("alt_gen") or []):
            if gen and gen not in gids:
                errs.append(f"chips.yml:{c['id']}: gpu gen {gen} not in gpus.yml")
    for b in bl:
        w = f"boards.yml:{b.get('id')}"
        ch = b.get("chip")
        if ch:
            if ch not in cids:
                errs.append(f"{w}: chip {ch} not in chips.yml")
            elif cids[ch]["soc"].upper() != str(b.get("soc", "")).upper():
                errs.append(f"{w}: soc {b.get('soc')} differs from chip {ch} soc {cids[ch]['soc']}")
        elif cl and not b.get("easter_egg"):
            errs.append(f"{w}: missing chip (chips.yml id)")
        _check_src(w, b, errs)
    bids = {b.get("id") for b in bl if b.get("id")}
    _validate_feature_reports(bids, errs)
    _validate_pin(errs)
    return errs + ledger_data.validate(ROOT, bl, cl)


# ---------------------------------------------------------------- rendering

def anchor(s):
    return re.sub(r"[^a-z0-9 -]", "", str(s).lower()).replace(" ", "-")


def _fmt(v):
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, list):
        return ", ".join(_fmt(x) for x in v)
    if isinstance(v, dict):
        return "; ".join(f"{k.replace('_', ' ')} {_fmt(x)}" for k, x in v.items())
    return str(v)


def _cell_label(value):
    """Abbreviate bare Git IDs only. Release and trial suffixes identify the build."""
    if value is None:
        return ""
    label = str(value).strip()
    if not label:
        return ""
    if re.fullmatch(r"[0-9a-fA-F]{13,64}", label):
        return label[:12]
    # Accept an existing Markdown pipe escape. Encode in one pass so a
    # backslash or code span cannot turn a pipe entity into visible markup.
    text = " ".join(label.splitlines()).replace(r"\|", "|")
    return text.translate(str.maketrans({"|": "&#124;", "\\": "&#92;", "&": "&amp;", "`": "&#96;"}))


def _kernel_label(value):
    """Abbreviate bare Git IDs only. Release and trial suffixes identify the build."""
    return _cell_label(value)


def _aura_label(value):
    """Format Aura tag/version for board tables with the same safe escaping as Kernel."""
    return _cell_label(value)


def _working_pin_summary(app_feats, st, limit=6):
    counts = {}
    for f in app_feats:
        e = st.get(f["id"]) or {}
        if e.get("state") != "working":
            continue
        k = _kernel_label(e.get("kernel", "")) or "unspecified"
        a = _aura_label(e.get("aura", "")) or "unspecified"
        counts[(k, a)] = counts.get((k, a), 0) + 1
    if not counts:
        return ""
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0][0], kv[0][1]))
    shown = [f"{k} / {a} ({n})" for (k, a), n in ranked[:limit]]
    if len(ranked) > limit:
        shown.append(f"+{len(ranked) - limit} more")
    return "Recorded working kernel / Aura pins on this board: " + " · ".join(shown)


def _src_link(s):
    if " + " in s:
        return " + ".join(_src_link(p.strip()) for p in s.split(" + "))
    kind, _, rest = s.partition(":")
    url = {
        "dt": f"https://github.com/aurora-silicon/linux/blob/main/arch/arm64/boot/dts/apple/{rest}",
        "kernel": f"https://github.com/aurora-silicon/linux/blob/main/{rest}",
        "adt": f"https://github.com/aurora-silicon/adt-collection/blob/main/{rest}",
        "mesa": f"https://github.com/aurora-silicon/mesa/blob/aurora-wip/{rest}",
        "site": "https://github.com/aurora-silicon/aurora-silicon.github.io/blob/main/src/data/devices.json",
        "board": f"https://github.com/aurora-silicon/hardware-validation/blob/main/{rest}",
    }.get(kind)
    if kind == "adt" and rest.startswith("github.com/"):
        url = "https://" + rest
    if kind in ("apple-spec", "measured", "asahi-docs"):
        url = rest
    label = {"apple-spec": "Apple spec", "dt": "DT", "adt": "ADT", "mesa": "Mesa", "kernel": "kernel",
             "site": "site", "measured": "measured", "asahi-docs": "Asahi docs", "board": "board"}.get(kind, kind)
    short = rest.rsplit("/", 1)[-1] if kind in ("dt", "adt", "mesa", "kernel", "board") else ""
    text = f"{label} {short}".strip()
    return f"[{text}]({url})" if url and url.startswith("http") else text


def _facts(e, rel=""):
    """Field | value | source table for one entry."""
    src = e.get("src") or {}
    out = ["| Field | Value | Source |", "|---|---|---|"]
    for k, v in e.items():
        if k in NO_SRC or v in (None, "", [], {}):
            continue
        if isinstance(v, dict):
            rows = [(f"{k}.{kk}", vv) for kk, vv in v.items() if vv not in (None, "", [], {})]
        else:
            rows = [(k, v)]
        for p, vv in rows:
            parts = p.split(".")
            s = next((src[".".join(parts[:i])] for i in range(len(parts), 0, -1) if ".".join(parts[:i]) in src),
                     src.get("default", ""))
            out.append(f"| {p.replace('_', ' ')} | {_fmt(vv).replace('|', '/')} | {_src_link(s) if s else ''} |")
    return out


def _series_file(g):
    return "Series/" + g.replace(" ", "-") + ".md"


def _cpu(c):
    cpu = c.get("cpu") or {}
    tiers = [(t, cpu.get(f"{t.lower()}_cores")) for t in ("P", "M", "E")]
    s = " + ".join(f"{n}{t}" for t, n in tiers if n)
    mhz = "/".join(f"{cpu[k] / 1000:.2f}".rstrip("0").rstrip(".") for k in ("p_max_mhz", "m_max_mhz", "e_max_mhz")
                   if cpu.get(k))
    return f"{s} ({mhz} GHz)" if mhz else s


def _gpu(c, rel=""):
    gp = c.get("gpu") or {}
    if not gp.get("gen"):
        return ""
    gens = [gp["gen"]] + list(gp.get("alt_gen") or [])
    link = " / ".join(f"[{x}]({rel}GPUs.md#{anchor(x)})" for x in gens)
    cores = gp.get("cores", "")
    cores = "/".join(str(x) for x in cores) if isinstance(cores, list) else str(cores)
    return f"{link} {gp.get('isa', '')}" + (f", {cores} cores" if cores else "")


def _bcount(bid, st_reader, feats, pin=None):
    st = st_reader(bid)
    app = [f for f in feats if not f.get("boards") or bid in f["boards"]]
    w = sum(1 for f in app if (st.get(f["id"]) or {}).get("state") == "working")
    na = sum(1 for f in app if (st.get(f["id"]) or {}).get("state") == "na")
    if pin is None:
        return w, len(app) - na
    on_pin = sum(1 for f in app if (st.get(f["id"]) or {}).get("state") == "working"
                 and matches_pin(st.get(f["id"]), pin) is True)
    return w, len(app) - na, on_pin, w - on_pin


def render_chips(cl, bl):
    by_chip = {}
    for b in bl:
        by_chip.setdefault(b.get("chip"), []).append(b)
    out = ["# Chips", "", "[Back to the board](README.md) · [GPUs](GPUs.md) · [Boards](Boards/README.md)", "",
           "Every Apple silicon chip the project targets. Generated from `chips.yml` by `tools/hv render`; every value "
           "has a source (details per chip below). soc = the kernel DT SoC id.", "",
           "| Chip | SoC | Year | CPU (max clocks) | GPU | Neural Engine | Memory | Macs |", "|---|---|---|---|---|---|---|---|"]
    for c in cl:
        mem = c.get("memory") or {}
        memtxt = " ".join(x for x in [str(mem.get("type", "")), f"{mem['bandwidth_gbs']} GB/s" if mem.get("bandwidth_gbs") else ""] if x)
        ane = c.get("ane") or {}
        macs = ", ".join(f"[{b['id']}](Boards/{b['id']}.md)" for b in by_chip.get(c["id"], []))
        out.append(f"| [{c['name']}](#{anchor(c['name'])}) | {c['soc']} | {c.get('year', '')} | {_cpu(c)} | {_gpu(c)} | "
                   f"{str(ane.get('cores', '')) + '-core' if ane.get('cores') else ''} | {memtxt} | {macs} |")
    out.append("")
    for c in cl:
        out += [f"## {c['name']}", "", f"`{c['id']}` · SoC {c['soc']} · {c.get('family', '')} family"
                + (f" · [series page]({_series_file(c['family'])})" if c.get("family") else ""), ""]
        if c.get("note"):
            out += [c["note"], ""]
        macs = by_chip.get(c["id"], [])
        if macs:
            out += ["Macs: " + ", ".join(f"[{b['name']}](Boards/{b['id']}.md)" for b in macs), ""]
        out += _facts(c) + [""]
    return "\n".join(out)


def render_gpus(gl, cl):
    by_gen = {}
    for c in cl:
        gp = c.get("gpu") or {}
        for gen in [gp.get("gen")] + list(gp.get("alt_gen") or []):
            if gen:
                by_gen.setdefault(gen, []).append(c)
    out = ["# GPUs", "", "[Back to the board](README.md) · [Chips](Chips.md) · [Boards](Boards/README.md)", "",
           "Every Apple GPU generation, by the Mesa chip name. Generated from `gpus.yml` by `tools/hv render`.", "",
           "| GPU | ISA | Chips | Mesa | Driver status |", "|---|---|---|---|---|"]
    for g in gl:
        chips_ = ", ".join(f"[{c['name']}](Chips.md#{anchor(c['name'])})" for c in by_gen.get(g["id"], []))
        drv = g.get("driver") or {}
        status = drv.get("mesa", "") if isinstance(drv, dict) else str(drv)
        out.append(f"| [{g['id']}](#{anchor(g['id'])}) | {g.get('isa', '')} | {chips_} | {g.get('path', '')} | {_fmt(status)} |")
    out.append("")
    for g in gl:
        out += [f"## {g['id']}", ""]
        cs = by_gen.get(g["id"], [])
        if cs:
            out += ["Chips: " + ", ".join(f"[{c['name']}](Chips.md#{anchor(c['name'])})" for c in cs), ""]
        if g.get("note"):
            out += [g["note"], ""]
        bench = g.get("bench") or []
        if bench:
            out += ["Benchmarks: " + " · ".join(f"[{x.get('name', 'result')}]({x['url']})" for x in bench if x.get("url")), ""]
        out += _facts({k: v for k, v in g.items() if k != "bench"}) + [""]
    return "\n".join(out)


def render_boards(bl, cl, gl, feats, st_reader, states, cell):
    ledger = ledger_data.load(ROOT)
    versions = {m["board"]: m for m in ledger_data.models(ROOT, bl, st_reader)}
    cid = {c["id"]: c for c in cl}
    pin = target_pin()
    os.makedirs(os.path.join(ROOT, "Boards"), exist_ok=True)
    wanted = {"README.md"}
    idx = ["# Boards", "", "[Back to the board](../README.md) · [Chips](../Chips.md) · [GPUs](../GPUs.md) · [Chips and variants](../Variants.md)", "",
           "Every Mac model (J/K code), its chip and GPU, and how far its validation is. Generated by `tools/hv render` "
           "from `boards.yml`, `chips.yml`, `gpus.yml` and `status/`.", ""]
    if pin:
        idx += [format_pin_banner(pin, "../"), ""]
    idx += ["| Board | Mac | Chip | GPU | Display | Validation |", "|---|---|---|---|---|---|"]
    for b in bl:
        c = cid.get(b.get("chip"), {})
        d = b.get("display") or {}
        dtxt = " ".join(x for x in [f'{d["size_in"]}"' if d.get("size_in") else "", d.get("res", ""),
                                    f"{d['refresh_max_hz']} Hz" if d.get("refresh_max_hz") else ""] if x)
        if b.get("easter_egg"):
            val = "❓"
        elif pin:
            w, app, on_pin, stale = _bcount(b["id"], st_reader, feats, pin)
            if w == 0:
                val = f"0/{app} working"
            elif stale == 0:
                val = f"{on_pin}/{app} on pin"
            else:
                val = f"{on_pin}/{app} on pin ({stale} stale)"
        else:
            w, app = _bcount(b["id"], st_reader, feats)
            val = f"{w}/{app} working"
        idx.append(f"| [`{b['id']}`]({b['id']}.md) | {b['name']} | "
                   + (f"[{c['name']}](../Chips.md#{anchor(c['name'])})" if c else b.get("soc", ""))
                   + f" | {_gpu(c, '../') if c else ''} | {dtxt} | [{val}](../{_series_file(b['group'])}) |")
        page = [f"# {b['name']} (`{b['id']}`)", "",
                f"[All boards](README.md) · [{b['group']} series board](../{_series_file(b['group'])}) · "
                "[Chips](../Chips.md) · [GPUs](../GPUs.md)", ""]
        line = []
        if c:
            line.append(f"Chip: [{c['name']}](../Chips.md#{anchor(c['name'])}) (SoC {c['soc']})")
            if (c.get("gpu") or {}).get("gen"):
                line.append(f"GPU: {_gpu(c, '../')}")
        if b.get("tester"):
            line.append(f"Usual tester: {b['tester']}")
        if b.get("spec_url"):
            line.append(f"[Apple tech specs]({b['spec_url']})")
        if b.get("discussion"):
            line.append(f"[Discussion]({b['discussion']})")
        page += [" · ".join(line), "", "## Hardware", ""] + _facts(b, "../") + [""]
        if b["id"] in versions:
            page += ledger_data.board_section(ledger, versions[b["id"]])
        if not b.get("easter_egg"):
            st = st_reader(b["id"])
            app_feats = [f for f in feats if not f.get("boards") or b["id"] in f["boards"]]
            page += ["## Validation", ""]
            if pin:
                counts = {k: 0 for k in VALID_STATES}
                on_pin = stale = 0
                for f in app_feats:
                    e = st.get(f["id"]) or {}
                    s = e.get("state", "untested")
                    if s not in counts:
                        s = "untested"
                    counts[s] += 1
                    if s == "working":
                        if matches_pin(e, pin):
                            on_pin += 1
                        else:
                            stale += 1
                app_n = len(app_feats) - counts["na"]
                page.append(f"- {format_pin_banner(pin, '../')}")
                page.append(
                    f"- On target pin: **{on_pin}/{app_n}** working · **{stale}** stale working "
                    f"(older/other kernel or Aura) · **{counts['partial']}** partial · "
                    f"**{counts['broken']}** broken · **{counts['untested']}** untested ({counts['na']} N/A)"
                )
            pin_summary = _working_pin_summary(app_feats, st)
            if pin_summary:
                page.append(f"- {pin_summary}")
            if pin:
                page += [
                    "",
                    "✅ working on target pin · ✅ ⏳ stale working (older/other kernel or Aura) · "
                    "⚠️ partial · ❌ not working · ⬜ untested · ➖ not applicable.",
                ]
            if pin or pin_summary:
                page.append("")
            page += ["| Feature | State | Kernel | Aura | Date | Note |", "|---|---|---|---|---|---|"]
            for f in app_feats:
                e = st.get(f["id"]) or {}
                state_txt = cell(e)
                if pin and is_stale_working(e, pin):
                    state_txt = f"{state_txt} ⏳ stale"
                page.append(
                    f"| <a id=\"{f['id']}\"></a>{f['name']} | {state_txt} | {_kernel_label(e.get('kernel', ''))} | "
                    f"{_aura_label(e.get('aura', ''))} | {e.get('date', '')} | "
                    f"{str(e.get('note', '')).replace('|', '/')} |"
                )
            page.append("")
            if b["id"] in ("k114s", "j413"):
                with open(os.path.join(ROOT, "evidence", "egpu-drivers.md")) as matrix:
                    page.append(matrix.read().rstrip())
        fn = f"{b['id']}.md"
        wanted.add(fn)
        with open(os.path.join(ROOT, "Boards", fn), "w") as fh:
            fh.write("\n".join(page) + "\n")
    with open(os.path.join(ROOT, "Boards", "README.md"), "w") as fh:
        fh.write("\n".join(idx) + "\n")
    for name in os.listdir(os.path.join(ROOT, "Boards")):
        if name.endswith(".md") and name not in wanted:
            os.remove(os.path.join(ROOT, "Boards", name))


def _resolve_link(value):
    """Turn repo-relative evidence paths and org#N shorthands into absolute URLs."""
    if value is None:
        return None
    s = str(value).strip()
    if not s:
        return None
    if s.startswith(("http://", "https://")):
        return s
    m = re.fullmatch(r"([A-Za-z0-9._-]+)#(\d+)", s)
    if m:
        return f"{ORG_URL}/{m.group(1)}/issues/{m.group(2)}"
    rel = re.sub(r"^(?:\./)+", "", s).lstrip("/")
    if rel:
        return f"{REPO_URL}/blob/main/{rel}"
    return None


def _export_date(value):
    if value is None:
        return None
    if isinstance(value, (datetime.date, datetime.datetime)):
        return value.isoformat()
    s = str(value).strip()
    return s or None


def export(cl, gl, bl, feats, st_reader):
    """data/hardware.json: the whole information base, links resolved, for other tools (the website's device data)."""
    cid = {c["id"]: c for c in cl}
    out = {"source": f"{REPO_URL} (generated by tools/hv render)",
           "boards": [], "chips": cl, "gpus": gl}
    for b in bl:
        e = {k: v for k, v in b.items() if k != "src"}
        c = cid.get(b.get("chip"))
        if c:
            e["chip_name"] = c["name"]
            e["gpu_gen"] = (c.get("gpu") or {}).get("gen")
        if not b.get("easter_egg"):
            w, app = _bcount(b["id"], st_reader, feats)
            e["validation"] = {"working": w, "applicable": app,
                               "page": f"{REPO_URL}/blob/main/Boards/{b['id']}.md"}
        out["boards"].append(e)
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "hardware.json"), "w") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, sort_keys=False)
        fh.write("\n")


def _resolved_feature_reports():
    """Normalize feature-reports.yml for JSON exports (deterministic dates and resolved URLs)."""
    raw = feature_reports()
    out = {}
    if not isinstance(raw, dict):
        return out
    for bid, feats in raw.items():
        if not isinstance(feats, dict):
            continue
        b_out = {}
        for fkey, items in feats.items():
            if not isinstance(items, list):
                continue
            resolved = []
            for item in items:
                if not isinstance(item, dict):
                    continue
                entry = {
                    "date": _export_date(item.get("date")) or "",
                    "title": str(item.get("title") or "").strip(),
                    "detail": str(item.get("detail") or "").strip(),
                    "url": _resolve_link(item.get("url")) or "",
                }
                resolved.append(entry)
            if resolved:
                b_out[fkey] = resolved
        if b_out:
            out[bid] = b_out
    return out


def export_feature_reports():
    """data/feature-reports.json: historical dated device/feature reports for the website and tools."""
    out = _resolved_feature_reports()
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "feature-reports.json"), "w") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False, sort_keys=False)
        fh.write("\n")


def export_status(bl, feats, st_reader):
    """data/status.json: per-board feature validation rows, deterministic and ready for live consumers."""
    pin = target_pin()
    feat_catalog = []
    for f in feats:
        item = {"id": f["id"], "name": f["name"]}
        if f.get("boards"):
            item["boards"] = list(f["boards"])
        feat_catalog.append(item)
    boards_out = {}
    for b in bl:
        if b.get("easter_egg"):
            continue
        bid = b["id"]
        board_page = f"{REPO_URL}/blob/main/Boards/{bid}.md"
        st = st_reader(bid) or {}
        app_feats = [f for f in feats if not f.get("boards") or bid in f["boards"]]
        counts = {k: 0 for k in VALID_STATES}
        working_on_pin = 0
        stale_working = 0
        feat_rows = {}
        for f in app_feats:
            fid = f["id"]
            raw = st.get(fid)
            state = (raw or {}).get("state", "untested")
            if state not in counts:
                state = "untested"
            counts[state] += 1
            if not raw or not isinstance(raw, dict) or raw.get("state") not in counts:
                continue
            row = {"state": state, "page": f"{board_page}#{fid}"}
            date = _export_date(raw.get("date"))
            if date:
                row["date"] = date
            evidence = _resolve_link(raw.get("evidence"))
            issue = _resolve_link(raw.get("issue"))
            if evidence:
                row["evidence"] = evidence
            if issue:
                row["issue"] = issue
            if state == "broken":
                primary = issue or evidence
            elif state in ("working", "partial"):
                primary = evidence or issue
            else:
                primary = evidence or issue
            if primary:
                row["url"] = primary
            for key in ("kernel", "aura", "note"):
                val = raw.get(key)
                if val is not None and str(val).strip():
                    row[key] = str(val).strip()
            if pin:
                matched = bool(matches_pin(raw, pin))
                row["matches_pin"] = matched
                if state == "working":
                    if matched:
                        working_on_pin += 1
                    else:
                        stale_working += 1
            feat_rows[fid] = row
        counts["applicable"] = len(app_feats) - counts["na"]
        if pin:
            counts["working_on_pin"] = working_on_pin
            counts["stale_working"] = stale_working
        boards_out[bid] = {
            "name": b["name"],
            "group": b["group"],
            "soc": b["soc"],
            "page": board_page,
            "applicable_features": [f["id"] for f in app_feats],
            "counts": counts,
            "features": feat_rows,
        }
    out = {
        "schema_version": 1,
        "source": f"{REPO_URL} (generated by tools/hv render)",
    }
    if pin:
        out["pin"] = pin
    out.update({
        "features": feat_catalog,
        "boards": boards_out,
        "feature_reports": _resolved_feature_reports(),
    })
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "status.json"), "w") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, sort_keys=False)
        fh.write("\n")


def render(feats, st_reader, states, cell):
    cl, gl, bl = chips(), gpus(), boards()
    export(cl, gl, bl, feats, st_reader)
    export_feature_reports()
    export_status(bl, feats, st_reader)
    with open(os.path.join(ROOT, "Chips.md"), "w") as fh:
        fh.write(render_chips(cl, bl) + "\n")
    with open(os.path.join(ROOT, "GPUs.md"), "w") as fh:
        fh.write(render_gpus(gl, cl) + "\n")
    render_boards(bl, cl, gl, feats, st_reader, states, cell)
    ledger, models = ledger_data.load(ROOT), ledger_data.models(ROOT, bl, st_reader)
    if ledger:
        ledger_data.export(ROOT, ledger, models, REPO_URL)
        with open(os.path.join(ROOT, "Variants.md"), "w") as fh:
            fh.write(ledger_data.render_page(ledger, models, cl))
