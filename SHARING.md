# Sharing your results

## Why share

One table on its own says little. Many tables measured the same way show whether a change in
consumption comes from a Claude Code version, a model or a surface, and not from the way one
person works. When you share, you also get something back: the comparison page
([RESULTS.md](RESULTS.md)) shows the median of all users for each version and model, and your own
figures under your issue number, so you can see at a glance whether your consumption is normal.

## How to share, in three steps

1. Run the script with `--share`:

   ```
   python context_meter.py --share --settings no
   ```

   Use `--settings yes` if you have changed Claude Code settings or working rules to save context
   (see [TIPS.md](TIPS.md)): tuned setups are compared apart, so that they do not blur the effect
   of a version.

2. Read the block it prints. It holds numbers only: measures, Claude Code version numbers,
   surface and model names, your operating system. No path, no project name, no conversation text.

3. Paste it, unchanged, into the form:
   **[Share my results](https://github.com/Youenn-B/claude-code-context-meter/issues/new?template=share-results.yml)**.

An automatic check reads the block. If something is not as expected, it replies on your issue and
says what. If the block is accepted, it replies with your figures next to the median of the other
submissions for the same version, model and surface; the comparison page, with its charts, is
rebuilt within a minute or two, and your figures appear there under your issue number, never under
your name.

Note: the issue is posted from your GitHub account. The numbers are anonymous; the act of posting
is not. Figures are self-reported: the page says so, and the maintainer may set aside a submission
that is clearly wrong.

## With your agent

[PROMPT.md](PROMPT.md) asks your agent to run the measure, show you the exact block, and share it
only if you say yes.

## Sharing a tip

Found a setting or a habit that saves context? Use the
**[Share a tip](https://github.com/Youenn-B/claude-code-context-meter/issues/new?template=share-tip.yml)**
form, ideally with two `--share` blocks on the same version, before and after
(`--since` / `--until`).

## Thank you for keeping it fair

The check on official versions is not there out of mistrust: it keeps everyone's figures
comparable. Honest figures, measured the same way, are what make this page useful to all of us.
Thank you for sharing yours.
