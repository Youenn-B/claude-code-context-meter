#!/usr/bin/env python3
"""Check shared result blocks and rebuild RESULTS.md.

Run by the GitHub Action on every results issue. Pure functions (validate, build_page) are
tested in tests/test_build_results.py; the network part (fetching issues, commenting) only runs
inside the Action, with the repository's own GITHUB_TOKEN.
"""
import json
import os
import re
import statistics
import sys
import urllib.request

FORMAT = 1
LABEL = "results"
EXCLUDED = "excluded"
SAFE_NAME = {  # the same shapes as in context_meter.py, plus the two words it writes for anything else
    "version": re.compile(r"^(\d+(?:\.\d+){1,3}(?:[-+][0-9a-z.]{1,12})?|other|unknown)$"),
    "surface": re.compile(r"^(claude-[a-z0-9-]{1,30}|cli|sdk-[a-z0-9-]{1,20}|other|unknown)$"),
    "model": re.compile(r"^(claude-[a-z0-9.-]{1,60}|other|unknown)$"),
}
OS_NAME = re.compile(r"^(windows|linux|macos|other)$")
TIP = "tip"  # the tip form's label: a tip may quote --share blocks, it is never a submission
SHARE_MARK = re.compile(r'"script_sha256"')  # how a submission is recognised, label or not
MEASURES = ("conversations", "calls", "calls_per_conversation_median", "shell_result_mean", "shell_result_median",
            "shell_results", "tool_result_mean", "tool_result_median", "tool_results", "tool_chars_per_call",
            "context_growth_median", "context_drops", "first_context_median", "max_context_median")
TOP = {"format", "tool_version", "script_sha256", "os", "grouped_by", "context_saving_settings", "groups"}
SHOWN = [  # what the comparison page shows, with its label
    ("calls_per_conversation_median", "calls per conversation"),
    ("shell_result_mean", "shell result, chars (mean)"),
    ("tool_chars_per_call", "tool chars per call"),
    ("context_growth_median", "context growth per call"),
    ("max_context_median", "max context per conversation"),
]
BLOCK = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.S)
SETTINGS_FIELD = re.compile(r"###\s*Context-saving settings\s*\n+\s*(Yes|No)\b", re.I)


def extract(body):
    """The JSON block from an issue body (the form's field, or a body written by hand or by gh)."""
    m = BLOCK.search(body or "")
    text = m.group(1) if m else (body or "").strip()
    block = json.loads(text)
    s = SETTINGS_FIELD.search(body or "")
    if s and isinstance(block, dict):  # the form's answer wins over the block's default
        block["context_saving_settings"] = s.group(1).lower()
    return block


def load_releases(path=None):
    """The official versions of the script and the SHA-256 of each (RELEASES.json)."""
    path = path or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "RELEASES.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def validate(block, releases=None):
    """Return a list of problems; empty means the block is accepted: numbers and known names only,
    measured by an official version of the script (its version number and the SHA-256 of its file)."""
    releases = load_releases() if releases is None else releases
    errs = []
    if not isinstance(block, dict):
        return ["the block is not a JSON object"]
    if block.get("format") != FORMAT:
        return ["unknown format (expected %d): run the latest context_meter.py" % FORMAT]
    extra = set(block) - TOP
    if extra:
        errs.append("%d unknown key(s)" % len(extra))
    sha = block.get("script_sha256")
    if not (isinstance(sha, str) and releases.get(str(block.get("tool_version"))) == sha):
        return errs + ["measured with a script that is not an official version (modified, or unknown version): "
                       "please measure again with a released context_meter.py, unchanged"]
    if not OS_NAME.match(str(block.get("os", ""))):
        errs.append("os is not a plain name")
    if block.get("context_saving_settings") not in ("yes", "no", "unknown"):
        errs.append("context_saving_settings must be yes, no or unknown")
    by = block.get("grouped_by")
    if not (isinstance(by, list) and by and len(by) == len(set(map(str, by)))
            and all(isinstance(d, str) and d in SAFE_NAME for d in by)):
        return errs + ["grouped_by must list version, surface, model (subagents are not compared: "
                       "run --share without --include-subagents)"]
    groups = block.get("groups")
    if not isinstance(groups, list) or not groups or len(groups) > 200:
        return errs + ["no groups, or too many"]
    seen = set()
    for i, g in enumerate(groups, 1):
        if not isinstance(g, dict):
            errs.append("group %d is not an object" % i)
            continue
        k = tuple(str(g.get(d)) for d in by)
        if k in seen:
            errs.append("group %d is repeated" % i)
        seen.add(k)
        for k, v in g.items():
            if k in by:
                if not (isinstance(v, str) and SAFE_NAME[k].match(v)):
                    errs.append("group %d: %s is not of the expected shape" % (i, k))
            elif k in MEASURES:
                if not (v is None or (isinstance(v, int) and not isinstance(v, bool) and 0 <= v < 10 ** 9)):
                    errs.append("group %d: %s is not a number" % (i, k))
            else:
                errs.append("group %d: unknown key" % i)
    return errs


def check(body, releases=None):
    """(block, problems) for an issue body. Whatever a hand-made issue contains (deep nesting, odd
    types), it only refuses that issue: it never stops the page for the others."""
    try:
        block = extract(body)
        return block, validate(block, releases)
    except Exception:
        return None, ["no valid JSON block found: paste only the block printed by --share"]


def key(group, by):
    return tuple(group.get(d, "-") if d in by else "-" for d in ("version", "model", "surface"))


def vkey(k):
    return ([int(x) for x in re.findall(r"\d+", k[0])] or [10 ** 9], k[1], k[2])


def fmt(v):
    return "-" if v is None else "{:,}".format(int(round(v)))


CHARTED = [  # the measures drawn as charts, one chart per model
    ("shell_result_mean", "Shell command result, characters (mean)"),
    ("tool_chars_per_call", "Tool result characters per call"),
    ("context_growth_median", "Context growth per call, tokens"),
]


def medians(per, measure):
    """{(version, model, surface): median of the measure across submissions}, where there are values."""
    out = {}
    for k, rows in per.items():
        vals = [g[measure] for _, g in rows if g.get(measure) is not None]
        if vals:
            out[k] = statistics.median(vals)
    return out


def charts(per):
    """Mermaid bar charts that GitHub draws in the page: per model, the median by Claude Code version."""
    out = []
    models = sorted({k[1] for k in per})
    for model in models:
        for measure, title in CHARTED:
            med = medians({k: v for k, v in per.items() if k[1] == model}, measure)
            if not med:
                continue
            versions = sorted({k[0] for k in med}, key=lambda v: vkey((v, "", "")))
            values = []
            for v in versions:
                vals = [m for k, m in med.items() if k[0] == v]
                values.append(int(round(statistics.median(vals))))
            out += ["```mermaid", "xychart-beta",
                    '    title "%s: %s"' % (model, title),
                    "    x-axis [%s]" % ", ".join('"%s"' % v for v in versions),
                    '    y-axis "median across submissions"',
                    "    bar [%s]" % ", ".join(str(x) for x in values),
                    "```", ""]
    if out:
        out = ["### Charts", ""] + out
    return out


def compare_reply(num, block, accepted, repo="Youenn-B/claude-code-context-meter", own=()):
    """The reply posted on an accepted submission: the links first (the comparison page, the
    person's own submissions), then its figures next to the median of the others for the same
    Claude Code version, model and surface. `own`: the numbers of the person's other accepted
    submissions; they are listed here only, never on the public page."""
    by = block["grouped_by"]
    others = {}
    for n, b in accepted:
        if n == num or (b["context_saving_settings"] == "yes") != (block["context_saving_settings"] == "yes"):
            continue
        for g in b["groups"]:
            others.setdefault(key(g, b["grouped_by"]), []).append((n, g))
    mine = "https://github.com/%s/issues?q=author%%3A%%40me" % repo
    lines = ["Thank you! Your figures are counted.", "",
             "**[See the whole comparison, with charts](https://github.com/%s/blob/main/RESULTS.md)** · "
             "[All my submissions](%s)" % (repo, mine), ""]
    if own:
        lines += ["Your other submissions: %s." % ", ".join("#%d" % n for n in sorted(own)), ""]
    lines += ["Here is how these figures compare with the other submissions for the same version, model and "
              "surface (median of the others, and how many there are):", "",
              "| version | model | measure | yours | others (median) | others |", "|---|---|---|---:|---:|---:|"]
    for g in sorted(block["groups"], key=lambda g: vkey(key(g, by))):
        k = key(g, by)
        rows = others.get(k, [])
        for m, label in SHOWN:
            vals = [o[m] for _, o in rows if o.get(m) is not None]
            lines.append("| %s | %s | %s | %s | %s | %d |" % (k[0], k[1], label, fmt(g.get(m)),
                                                             fmt(statistics.median(vals)) if vals else "-", len(rows)))
    lines += ["", "Thank you for keeping it fair."]
    return "\n".join(lines)


def build_page(submissions):
    """submissions: [(issue number, block)] already validated. Returns the Markdown page."""
    out = ["# Shared results", "",
           "Built automatically from the results issues; do not edit by hand. Figures are self-reported and not verified.",
           "Each submission is shown by its issue number, never by its author.", ""]
    sets = [("Default setup (no context-saving settings declared)", [s for s in submissions if s[1]["context_saving_settings"] != "yes"]),
            ("With context-saving settings", [s for s in submissions if s[1]["context_saving_settings"] == "yes"])]
    for title, subs in sets:
        out += ["## " + title, ""]
        if not subs:
            out += ["No submission yet.", ""]
            continue
        per = {}
        for num, b in subs:
            for g in b["groups"]:
                per.setdefault(key(g, b["grouped_by"]), []).append((num, g))
        out += charts(per)
        out += ["### Median across submissions", "",
                "| version | model | surface | submissions | " + " | ".join(l for _, l in SHOWN) + " |",
                "|---|---|---|---:|" + "---:|" * len(SHOWN)]
        for k in sorted(per, key=vkey):
            rows = per[k]
            cells = []
            for m, _ in SHOWN:
                vals = [g[m] for _, g in rows if g.get(m) is not None]
                cells.append(fmt(statistics.median(vals)) if vals else "-")
            out.append("| %s | %s | %s | %d | %s |" % (k[0], k[1], k[2], len(rows), " | ".join(cells)))
        out += ["", "### Each submission", "",
                "| # | script | os | version | model | surface | " + " | ".join(l for _, l in SHOWN) + " |",
                "|---|---|---|---|---|---|" + "---:|" * len(SHOWN)]
        for num, b in sorted(subs):
            for g in sorted(b["groups"], key=lambda g: vkey(key(g, b["grouped_by"]))):
                k = key(g, b["grouped_by"])
                out.append("| #%d | %s | %s | %s | %s | %s | %s |" % (num, b["tool_version"], b["os"], k[0], k[1], k[2], " | ".join(fmt(g.get(m)) for m, _ in SHOWN)))
        out.append("")
    return "\n".join(out).rstrip() + "\n"


# ---------------------------------------------------------------- inside the Action only

def api(method, path, data=None):
    req = urllib.request.Request("https://api.github.com" + path, method=method,
                                 data=None if data is None else json.dumps(data).encode(),
                                 headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
                                          "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read() or "null")


def _builds(submission):
    try:
        build_page([submission])
        return True
    except Exception:
        return False


def run_action():
    repo = os.environ["GITHUB_REPOSITORY"]
    event = json.load(open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8"))
    current = (event.get("issue") or {}).get("number")
    # One reply per submission: when it is opened or edited, never on labels or closing.
    reply = event.get("action") in ("opened", "edited")
    issues, page = [], 1
    while True:
        batch = api("GET", "/repos/%s/issues?state=all&per_page=100&page=%d" % (repo, page))
        issues += [i for i in batch if "pull_request" not in i]
        if len(batch) < 100:
            break
        page += 1
    accepted, excluded, author = [], 0, {}
    for i in issues:
        labels = {l["name"] for l in i.get("labels", [])}
        # A submission is an issue with the results label (the form sets it) or with a shared block
        # (an issue made by gh, whose label GitHub drops for people without write access).
        if TIP in labels or (LABEL not in labels and not SHARE_MARK.search(i.get("body") or "")):
            continue
        block, errs = check(i.get("body"))
        if errs:
            if i["number"] == current and reply:
                api("POST", "/repos/%s/issues/%d/comments" % (repo, current),
                    {"body": "Thanks! This submission could not be counted:\n\n- " + "\n- ".join(errs) +
                             "\n\nPlease paste the block printed by `python context_meter.py --share`, unchanged."})
            continue
        if EXCLUDED in labels:
            excluded += 1
            continue
        accepted.append((i["number"], block))
        author[i["number"]] = (i.get("user") or {}).get("login")
    try:
        text = build_page(accepted)
    except Exception:  # a block that passed the check but breaks the page: drop it, keep the others
        accepted = [s for s in accepted if _builds(s)]
        text = build_page(accepted)
    mine = [s for s in accepted if s[0] == current]
    if mine and reply:
        try:
            api("POST", "/repos/%s/issues/%d/comments" % (repo, current), {"body": compare_reply(current, mine[0][1], accepted, repo, own=[
                n for n, _ in accepted if n != current and author.get(n) and author.get(n) == author.get(current)])})
        except Exception:  # the page matters more than the reply: never lose it for a comment
            pass
    if excluded:
        text += "\n%d submission(s) set aside by the maintainer (label `%s`).\n" % (excluded, EXCLUDED)
    with open("RESULTS.md", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    sys.exit(run_action())
