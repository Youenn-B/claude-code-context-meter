# Prompt: let your agent measure for you

Copy the text below into Claude Code (or any agent that can read files on your machine).

---

Please measure how large tool results are and how fast the context grows in my Claude Code
conversations, per Claude Code version, surface and model, using
https://github.com/Youenn-B/claude-code-context-meter.

1. If you can run Python: download `context_meter.py` from that repository, read it, then run
   `python context_meter.py` and show me the table it prints.
2. If you cannot run it: compute the same measures yourself, with exactly the definitions given in
   the README of that repository ("What it measures"), from the `*.jsonl` files under
   `~/.claude/projects` (main thread only: skip lines with `"isSidechain": true` and files in a
   `subagents` folder).

Rules, in both cases:
- Show me numbers only. Never quote, summarise or describe what my conversations contain, and
  never show a file path, a project name or a conversation id.
- Do not send anything anywhere.

Then ask me whether I want to share my numbers with other users, explaining what it is for:
seeing whether my own consumption is normal, and comparing it with others, version by version,
on the same measures. If I say yes, explicitly:
- run `python context_meter.py --share --settings no` (or `--settings yes` if I have changed
  settings or rules to save context) and show me the exact block that would be shared;
- once I confirm, either give me the link to the form,
  https://github.com/Youenn-B/claude-code-context-meter/issues/new?template=share-results.yml ,
  where I paste the block myself, or, if `gh` is installed and logged in, create the issue with
  `gh issue create --repo Youenn-B/claude-code-context-meter --label results --title "Results" --body-file <file with the block>`.
- If I say no, or say nothing, nothing is shared.
