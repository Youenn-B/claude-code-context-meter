#!/usr/bin/env python3
"""claude-code-context-meter: measure, from your own Claude Code transcripts, how large tool
results are and how fast the context grows, per Claude Code version, surface and model.

It prints numbers only: never a path, a conversation id, a project name or any text from a
conversation. It never sends anything anywhere: with --share it prints a block of numbers that
you may copy yourself.

Python 3.9+, standard library only.  Usage:  python context_meter.py --help
"""
import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import os
import platform
import re
import statistics
import sys
from collections import defaultdict

TOOL_VERSION = "1.0.0"
SHARE_FORMAT = 1
SHELL_TOOLS = {"Bash", "PowerShell"}
SYNTHETIC_MODEL = "<synthetic>"

# Only values of these shapes are ever printed; anything else becomes "other".
SAFE = {
    "version": re.compile(r"^\d+(?:\.\d+){1,3}(?:[-+][0-9a-z.]{1,12})?$"),
    "surface": re.compile(r"^(?:claude-[a-z0-9-]{1,30}|cli|sdk-[a-z0-9-]{1,20})$"),
    "model": re.compile(r"^claude-[a-z0-9.-]{1,60}$"),
    "thread": re.compile(r"^(main|subagent)$"),
}
DIMENSIONS = ("version", "surface", "model", "thread")

MEASURES = [
    # key, label
    ("conversations", "conversations"),
    ("calls", "model calls"),
    ("calls_per_conversation_median", "calls per conversation (median)"),
    ("shell_result_mean", "shell command result, chars (mean)"),
    ("shell_result_median", "shell command result, chars (median)"),
    ("shell_results", "shell command results"),
    ("tool_result_mean", "tool result, chars (mean)"),
    ("tool_result_median", "tool result, chars (median)"),
    ("tool_results", "tool results"),
    ("tool_chars_per_call", "tool result chars per call"),
    ("context_growth_median", "context growth per call, tokens (median)"),
    ("context_drops", "context drops (compaction, /clear)"),
    ("first_context_median", "context at first call, tokens (median)"),
    ("max_context_median", "max context per conversation, tokens (median)"),
]


def safe(dimension, value):
    value = "unknown" if value in (None, "") else str(value)
    if value == "unknown":
        return value
    return value if SAFE[dimension].match(value) else "other"


def version_key(v):
    parts = re.findall(r"\d+", v)
    return [int(p) for p in parts] if parts else [float("inf")]


# ---------------------------------------------------------------- finding the transcripts

def config_dirs(script_dir):
    """Folders listed in the optional context_meter.json next to the script."""
    path = os.path.join(script_dir, "context_meter.json")
    if not os.path.isfile(path):
        return []
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError) as e:
        sys.exit("context_meter.json is not valid JSON: %s" % e.__class__.__name__)
    dirs = data.get("dirs", []) if isinstance(data, dict) else []
    return [os.path.expandvars(os.path.expanduser(str(d))) for d in dirs]


def known_dirs():
    dirs = []
    env = os.environ.get("CLAUDE_CONFIG_DIR")
    if env:
        dirs.append(os.path.join(os.path.expanduser(env), "projects"))
    dirs.append(os.path.join(os.path.expanduser("~"), ".claude", "projects"))
    return dirs


def find_files(dirs, include_subagents):
    """Return [(path, thread)] and, per searched folder, how many files it held (no names)."""
    seen, files, counts = set(), [], []
    for d in dirs:
        n = 0
        if os.path.isdir(d):
            for root, _subdirs, names in os.walk(d):
                parts = {p.lower() for p in re.split(r"[\\/]", root)}
                thread = "subagent" if "subagents" in parts else "main"
                if thread == "subagent" and not include_subagents:
                    continue
                for name in names:
                    if not name.endswith(".jsonl"):
                        continue
                    p = os.path.realpath(os.path.join(root, name))
                    if p in seen:
                        continue
                    seen.add(p)
                    files.append((p, thread))
                    n += 1
        counts.append(n)
    return files, counts


# ---------------------------------------------------------------- reading

def text_size(content):
    """Characters of text in a tool result, and the number of images in it."""
    if isinstance(content, str):
        return len(content), 0
    chars = images = 0
    if isinstance(content, list):
        for b in content:
            if isinstance(b, dict):
                if b.get("type") == "image":
                    images += 1
                elif isinstance(b.get("text"), str):
                    chars += len(b["text"])
                elif "content" in b:
                    c, i = text_size(b["content"])
                    chars += c
                    images += i
            elif isinstance(b, str):
                chars += len(b)
    return chars, images


def parse_date(s, end=False):
    if s is None:
        return None
    d = dt.datetime.strptime(s, "%Y-%m-%d").replace(tzinfo=dt.timezone.utc)
    return d + dt.timedelta(days=1) if end else d


def in_range(ts, since, until):
    if since is None and until is None:
        return True
    if not ts:
        return False
    try:
        t = dt.datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    except ValueError:
        return False
    if t.tzinfo is None:
        t = t.replace(tzinfo=dt.timezone.utc)
    return (since is None or t >= since) and (until is None or t < until)


class Group:
    def __init__(self):
        self.conversations = set()
        self.calls = 0
        self.calls_by_conv = defaultdict(int)
        self.shell = []
        self.tools = []
        self.growth = []
        self.drops = 0
        self.first = []
        self.max_by_conv = {}


class Meter:
    def __init__(self, by, since=None, until=None):
        self.by = by
        self.since, self.until = since, until
        self.groups = defaultdict(Group)
        self.unreadable = 0
        self.images = 0

    def key(self, **values):
        return tuple(safe(d, values.get(d)) for d in self.by)

    def read_file(self, path, thread, conv_id):
        uses = {}           # tool_use_id -> (tool name, model)
        seen_calls = set()
        last_ctx = {}       # group key -> context of the previous call
        first_done = False
        try:
            f = open(path, encoding="utf-8", errors="replace")
        except OSError:
            return
        with f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    r = json.loads(line)
                except ValueError:
                    self.unreadable += 1
                    continue
                if not isinstance(r, dict):
                    self.unreadable += 1
                    continue
                rec_thread = "subagent" if (thread == "subagent" or r.get("isSidechain")) else "main"
                if rec_thread == "subagent" and "thread" not in self.by:
                    continue
                in_dates = in_range(r.get("timestamp"), self.since, self.until)
                kind = r.get("type")
                msg = r.get("message") if isinstance(r.get("message"), dict) else {}
                if not in_dates and kind != "assistant":
                    continue
                if kind == "assistant":
                    model = msg.get("model")
                    for b in msg.get("content") or []:
                        if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("id"):
                            uses[b["id"]] = (b.get("name"), model)
                    mid = msg.get("id")
                    if model == SYNTHETIC_MODEL or not mid or mid in seen_calls:
                        continue
                    u = msg.get("usage") or {}
                    ctx = sum(int(u.get(k) or 0) for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
                    if not ctx:
                        continue
                    seen_calls.add(mid)
                    # The first call of the conversation is its first call, dates or not: outside the
                    # date range it gives no "context at first call" at all.
                    is_first = not first_done and rec_thread == "main"
                    if is_first:
                        first_done = True
                    if not in_dates:
                        continue
                    k = self.key(version=r.get("version"), surface=r.get("entrypoint"), model=model, thread=rec_thread)
                    g = self.groups[k]
                    g.conversations.add(conv_id)
                    g.calls += 1
                    g.calls_by_conv[conv_id] += 1
                    g.max_by_conv[conv_id] = max(g.max_by_conv.get(conv_id, 0), ctx)
                    if is_first:
                        g.first.append(ctx)
                    if k in last_ctx:
                        delta = ctx - last_ctx[k]
                        if delta >= 0:
                            g.growth.append(delta)
                        else:
                            g.drops += 1
                    last_ctx[k] = ctx
                elif kind == "user":
                    content = msg.get("content")
                    if not isinstance(content, list):
                        continue
                    for b in content:
                        if not (isinstance(b, dict) and b.get("type") == "tool_result"):
                            continue
                        name, model = uses.get(b.get("tool_use_id"), (None, None))
                        chars, images = text_size(b.get("content"))
                        self.images += images
                        k = self.key(version=r.get("version"), surface=r.get("entrypoint"), model=model, thread=rec_thread)
                        g = self.groups[k]
                        g.tools.append(chars)
                        if name in SHELL_TOOLS:
                            g.shell.append(chars)

    def results(self, min_calls):
        out = []
        for k, g in self.groups.items():
            if g.calls < min_calls:
                continue
            row = dict(zip(self.by, k))
            row.update(measure(g))
            out.append(row)

        def order(row):
            return tuple(version_key(row[d]) if d == "version" else [row[d]] for d in self.by)
        out.sort(key=order)
        return out


def med(xs):
    return int(round(statistics.median(xs))) if xs else None


def mean(xs):
    return int(round(sum(xs) / len(xs))) if xs else None


def measure(g):
    return {
        "conversations": len(g.conversations),
        "calls": g.calls,
        "calls_per_conversation_median": med(list(g.calls_by_conv.values())),
        "shell_result_mean": mean(g.shell),
        "shell_result_median": med(g.shell),
        "shell_results": len(g.shell),
        "tool_result_mean": mean(g.tools),
        "tool_result_median": med(g.tools),
        "tool_results": len(g.tools),
        "tool_chars_per_call": int(round(sum(g.tools) / g.calls)) if g.calls else None,
        "context_growth_median": med(g.growth),
        "context_drops": g.drops,
        "first_context_median": med(g.first),
        "max_context_median": med(list(g.max_by_conv.values())),
    }


# ---------------------------------------------------------------- output

def fmt(v):
    return "-" if v is None else "{:,}".format(v)


def to_markdown(rows, by):
    if not rows:
        return "No group has enough model calls to show (see --min-calls)."
    heads = [" / ".join(r[d] for d in by) for r in rows]
    lines = ["| measure | " + " | ".join(heads) + " |", "|---|" + "---:|" * len(rows)]
    for key, label in MEASURES:
        lines.append("| " + label + " | " + " | ".join(fmt(r[key]) for r in rows) + " |")
    return "\n".join(lines)


def to_csv(rows, by):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(list(by) + [k for k, _ in MEASURES])
    for r in rows:
        w.writerow([r[d] for d in by] + ["" if r[k] is None else r[k] for k, _ in MEASURES])
    return buf.getvalue().rstrip("\n")


def script_sha256(path=None):
    """SHA-256 of this script's text, the same on every system and after any ordinary download or
    save: line endings brought to LF, a byte order mark dropped, exactly one final newline."""
    with open(path or os.path.abspath(__file__), "rb") as f:
        data = f.read()
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    data = data.replace(b"\r\n", b"\n").rstrip(b"\n") + b"\n"
    return hashlib.sha256(data).hexdigest()


def os_name(system=None):
    """windows, linux, macos, or other: the system as the comparison page shows it."""
    s = (platform.system() if system is None else system).lower()
    return {"windows": "windows", "linux": "linux", "darwin": "macos"}.get(s, "other")


def share_block(rows, by, settings):
    return {
        "format": SHARE_FORMAT,
        "tool_version": TOOL_VERSION,
        "script_sha256": script_sha256(),
        "os": os_name(),
        "grouped_by": list(by),
        "context_saving_settings": settings,
        "groups": rows,
    }


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Measure tool-result sizes and context growth from your own Claude Code transcripts, "
                    "per version, surface and model. Prints numbers only; sends nothing.")
    p.add_argument("--dir", action="append", default=[], help="a folder of transcripts to read (repeatable); "
                   "default: the known Claude Code folders, plus those listed in context_meter.json")
    p.add_argument("--by", default="version,surface,model",
                   help="what makes a group, among version, surface, model (default: all three)")
    p.add_argument("--since", help="only records from this day on (YYYY-MM-DD, UTC)")
    p.add_argument("--until", help="only records up to this day, included (YYYY-MM-DD, UTC)")
    p.add_argument("--min-calls", type=int, default=20, help="hide groups with fewer model calls (default 20)")
    p.add_argument("--format", choices=("md", "csv", "json"), default="md")
    p.add_argument("--include-subagents", action="store_true", help="also count subagents, in their own groups")
    p.add_argument("--share", action="store_true", help="also print a block of numbers you may share (see SHARING.md)")
    p.add_argument("--settings", choices=("yes", "no", "unknown"), default="unknown",
                   help="with --share: have you changed settings or rules to save context? (default unknown)")
    a = p.parse_args(argv)

    by = [d.strip() for d in a.by.split(",") if d.strip()]
    bad = [d for d in by if d not in ("version", "surface", "model")]
    if bad or not by:
        p.error("--by takes version, surface, model")
    if a.include_subagents:
        if a.share:
            p.error("--share compares main threads only: run it without --include-subagents")
        by.append("thread")
    try:
        since, until = parse_date(a.since), parse_date(a.until, end=True)
    except ValueError:
        p.error("dates are YYYY-MM-DD")

    script_dir = os.path.dirname(os.path.abspath(__file__))
    dirs = a.dir or (known_dirs() + config_dirs(script_dir))
    files, counts = find_files(dirs, a.include_subagents)
    for i, n in enumerate(counts, 1):
        print("folder %d: %d transcript file(s)" % (i, n), file=sys.stderr)
    if not files:
        print("No transcript found. Give the folder with --dir, or list it in context_meter.json.", file=sys.stderr)
        return 1

    m = Meter(by, since, until)
    for i, (path, thread) in enumerate(files):
        m.read_file(path, thread, i)
    rows = m.results(a.min_calls)
    if m.unreadable:
        print("%d unreadable line(s) skipped" % m.unreadable, file=sys.stderr)

    if a.format == "md":
        print(to_markdown(rows, by))
    elif a.format == "csv":
        print(to_csv(rows, by))
    else:
        print(json.dumps({"grouped_by": by, "groups": rows}, indent=2))
    if a.share:
        print("\n<!-- Copy the block below into the form (see SHARING.md). It holds numbers only. -->")
        print("```json")
        print(json.dumps(share_block(rows, by, a.settings), indent=2))
        print("```")
    return 0


if __name__ == "__main__":
    sys.exit(main())
