# claude-code-context-meter

Measure, from your own Claude Code transcripts, how large tool results are and how fast the
context grows, **per Claude Code version, surface and model**. One Python file, no dependency,
no AI. It prints **numbers only** and **sends nothing**.

We built it as a small, friendly tool for everyone who uses Claude Code every day. It is not a
critique of Claude or of Anthropic: the aim is simply to measure the same things in the same way,
compare our figures, and find together the settings that make our sessions more efficient.

## In six steps

1. 📥 **Download** the script: [context_meter.py](https://raw.githubusercontent.com/Youenn-B/claude-code-context-meter/main/context_meter.py)
   (or the [whole repository as a zip](https://github.com/Youenn-B/claude-code-context-meter/archive/refs/heads/main.zip)).
2. ⌨️ 🤖 **Measure**, from the command line with `python context_meter.py`, or let your agent do it
   with [the prompt](PROMPT.md).
3. 📈 **Compare your own figures**, from one Claude Code version to the next, or before and after
   a change of settings (`--since`, `--until`: see [Options](#options)).
4. 🔢 **Share your figures** to compare them with other users: [the form](https://github.com/Youenn-B/claude-code-context-meter/issues/new?template=share-results.yml),
   explained in [SHARING.md](SHARING.md).
5. 🔍 **See the comparison**: [RESULTS.md](RESULTS.md), with charts, the median of all users for
   each version and model, and each submission under its number. Your issue also gets a reply with
   your figures next to the others', and [all your submissions](https://github.com/Youenn-B/claude-code-context-meter/issues?q=author%3A%40me)
   are one click away.
6. 🤝 **Share your tips** for saving context: [the tip form](https://github.com/Youenn-B/claude-code-context-meter/issues/new?template=share-tip.yml),
   and ours in [TIPS.md](TIPS.md).

## Why this script exists

In December 2026, after a Claude Code update, our working sessions seemed to fill their context
much faster than usual for the same kind of work. Rather than guess, we measured it from our own
transcripts, version by version, and shared what we found in
[anthropics/claude-code#116934](https://github.com/anthropics/claude-code/issues/116934).

The topic clearly matters to many people, so we cleaned up our measuring script and are sharing it
here. Figures are only useful when they can be compared: if everyone measures the same things in
the same way, we can see together where the differences come from, and which settings help each
of us get the most out of Claude.

## Quick start

```
python context_meter.py
```

Python 3.9 or later. The script looks for the transcripts in the known Claude Code folders
(`~/.claude/projects`, and `$CLAUDE_CONFIG_DIR/projects` if that variable is set). If yours are
elsewhere, give the folder with `--dir` (repeatable), or list it in an optional
`context_meter.json` next to the script:

```json
{ "dirs": ["~/some/other/folder"] }
```

Prefer to let your agent do it? See [PROMPT.md](PROMPT.md).

## What it measures

The script reads the `*.jsonl` transcript files and groups model calls by Claude Code version
(`version` field), surface (`entrypoint` field, for example `claude-vscode`) and model
(`message.model`). Only the main thread is counted: subagents (lines marked `isSidechain`, files in
a `subagents` folder) are left out, unless you ask for them with `--include-subagents`, which
counts them in groups of their own.

| Measure | Definition |
|---|---|
| conversations | transcript files with at least one model call in the group |
| model calls | distinct assistant messages (by `message.id`; one call written on several lines counts once; `<synthetic>` messages are not model calls) |
| calls per conversation (median) | model calls of each conversation in the group |
| shell command result, chars | characters of the text of each `Bash` or `PowerShell` tool result (mean, median, count) |
| tool result, chars | the same for every tool (images are not counted as characters) |
| tool result chars per call | all tool result characters divided by the number of model calls |
| context of a call | `input_tokens + cache_read_input_tokens + cache_creation_input_tokens` from `message.usage` |
| context growth per call (median) | the difference of context between two consecutive calls of one conversation, in one group |
| context drops | how many times the context went down between two calls (a compaction, a `/clear`); drops are not part of the growth median |
| context at first call (median) | the context of the first call of each conversation |
| max context per conversation (median) | the highest context reached by each conversation |

Groups with fewer than 20 model calls are hidden (`--min-calls`), so that no figure without weight
is shown.

## Options

| Option | Effect |
|---|---|
| `--by version,surface,model` | what makes a group (default: all three) |
| `--since YYYY-MM-DD`, `--until YYYY-MM-DD` | only records in that range (UTC, both days included); useful to compare before and after a change on the same version |
| `--min-calls N` | hide groups with fewer than N calls (default 20) |
| `--format md\|csv\|json` | Markdown table (default, ready to paste), CSV or JSON |
| `--include-subagents` | also count subagents, in their own groups |
| `--share` | also print a block of numbers you may share (see [SHARING.md](SHARING.md)) |
| `--settings yes\|no` | with `--share`: have you changed settings or rules to save context? |

## What it never does

- It never prints or writes conversation text, a file path, a project, person or session name, or
  an id. Version, surface and model names are printed only if they have the expected shape;
  anything else is shown as `other`. The tests check this.
- It never sends anything over the network. Sharing is something you do yourself, if you want to.
- It does not judge the cause of a difference: the table shows, it does not explain.

## How we measured

- Complete working conversations of real work: production tasks with their console commands, the
  long ones running to about 600,000 tokens of context before being handed over to a new
  conversation. On the 147 main conversations of our machine (versions 2.1.296 to 2.1.346), the
  median of the highest context reached was 629,000 tokens; 9 out of 10 stayed below 682,000; the
  highest was 788,000.
- The same kind of conversations, compared before and after, on several versions of the
  VS Code extension.

## What we have not been able to measure yet, and where your figures help

- We are one user, on Windows, with the VS Code extension (every line of our transcripts has
  `entrypoint` = `claude-vscode`). We only checked that the terminal writes its transcripts to the
  same folder, and that the script finds them without any setting (a one-question run in print
  mode, `claude -p`, shows up as surface `sdk-cli`). Figures from macOS, Linux, the interactive
  terminal or the desktop app would complete the picture.
- Our main threads ran almost entirely on one model: Opus 5.5 made 97 % of the calls, with a few
  from Fable 5.2 and Opus 4.8. We have not compared complete conversations across several models.

If you can fill one of these gaps, [SHARING.md](SHARING.md) explains how to add your figures.

## Compare with others

[RESULTS.md](RESULTS.md) shows the shared figures: the median of all users for each version and
model, and each submission under its issue number. How to add yours: [SHARING.md](SHARING.md).

## Tips

Settings and habits that save context, ours and the community's: [TIPS.md](TIPS.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT (see [LICENSE](LICENSE)): you may change the script as you like. Shared figures, however, are
compared only when they come from an **official version**, unchanged: the `--share` block carries
the script's version and a fingerprint (SHA-256) of its file, checked against
[RELEASES.json](RELEASES.json). Improvements are welcome and become new official versions
(see [CONTRIBUTING.md](CONTRIBUTING.md)).

## Thank you for keeping it fair

Nothing here can stop someone from sending made-up figures, and nothing would be gained by it.
Measured honestly, by many people, the same way, these figures become a useful little tool for
everyone. Thank you for taking part.
