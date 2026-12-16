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
SAFE_NAME = {
    "version": re.compile(r"^(\d+(?:\.\d+){1,3}(?:[-+][0-9A-Za-z.]{1,20})?|other|unknown)$"),
    "surface": re.compile(r"^[a-z0-9][a-z0-9_-]{0,39}$"),
    "model": re.compile(r"^[a-z0-9][a-z0-9._-]{0,63}$"),
    "thread": re.compile(r"^(main|subagent)$"),
}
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
    if not SAFE_NAME["surface"].match(str(block.get("os", ""))):
        errs.append("os is not a plain name")
    if block.get("context_saving_settings") not in ("yes", "no", "unknown"):
        errs.append("context_saving_settings must be yes, no or unknown")
    by = block.get("grouped_by")
    if not (isinstance(by, list) and by and all(d in SAFE_NAME for d in by)):
        return errs + ["grouped_by must list version, surface, model"]
    groups = block.get("groups")
    if not isinstance(groups, list) or not groups:
        return errs + ["no groups"]
    for i, g in enumerate(groups, 1):
        if not isinstance(g, dict):
            errs.append("group %d is not an object" % i)
            continue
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


def key(group, by):
    return tuple(group.get(d, "-") if d in by else "-" for d in ("version", "model", "surface"))


def vkey(k):
    return ([int(x) for x in re.findall(r"\d+", k[0])] or [10 ** 9], k[1], k[2])


def fmt(v):
    return "-" if v is None else "{:,}".format(int(round(v)))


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


def run_action():
    repo = os.environ["GITHUB_REPOSITORY"]
    event = json.load(open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8"))
    current = (event.get("issue") or {}).get("number")
    issues, page = [], 1
    while True:
        batch = api("GET", "/repos/%s/issues?labels=%s&state=all&per_page=100&page=%d" % (repo, LABEL, page))
        issues += [i for i in batch if "pull_request" not in i]
        if len(batch) < 100:
            break
        page += 1
    accepted, excluded = [], 0
    for i in issues:
        labels = {l["name"] for l in i.get("labels", [])}
        try:
            block = extract(i.get("body"))
            errs = validate(block)
        except ValueError:
            block, errs = None, ["no valid JSON block found"]
        if errs:
            if i["number"] == current:
                api("POST", "/repos/%s/issues/%d/comments" % (repo, current),
                    {"body": "Thanks! This submission could not be counted:\n\n- " + "\n- ".join(errs) +
                             "\n\nPlease paste the block printed by `python context_meter.py --share`, unchanged."})
            continue
        if EXCLUDED in labels:
            excluded += 1
            continue
        accepted.append((i["number"], block))
    text = build_page(accepted)
    if excluded:
        text += "\n%d submission(s) set aside by the maintainer (label `%s`).\n" % (excluded, EXCLUDED)
    with open("RESULTS.md", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    sys.exit(run_action())
