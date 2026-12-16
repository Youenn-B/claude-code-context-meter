# Tips to save context

Our own practice and the community’s. These are not part of the measuring method: if you apply
some of them, share your figures with `--settings yes`, so they are compared apart.

Each tip has one of three marks:

- **proposed by the community**: shared through the [Share a tip](SHARING.md#sharing-a-tip) form, not tested by us;
- **tested by us**: with our figures before and after, on the same Claude Code version;
- **applied by us**: part of how we work every day.

We never republish a tip that weakens safety (turning off a confirmation, widening permissions),
even if it saves context.

## Our tips

A word of honesty first: on the same Claude Code version and model, our own figures from before
and after our first habits (up to 11 Dec 2026, then from 14 Dec 2026) show **no measurable change
yet** in context growth per call. So we share them as habits, not as proven savings. We will
measure again a week after 16 Dec 2026, when the reading habits below reached all our sessions,
then update this page. If you measure them, we would love to see your figures.

### Measure before you change anything (applied by us)

When consumption suddenly changes, compare versions first: `python context_meter.py --by version`.
If one version clearly stands apart, the VS Code extension lets you install a previous version
(Extensions view, the extension’s menu, *Install Specific Version*) while you report it.

### Read by passages, not whole files (applied by us, in all our sessions since 16 Dec 2026)

- Search for the line first, then read only the passage around it.
- One command reads one document at a time, bounded in lines and width.
- A long reading goes to a subagent, which returns the answer, not the text.
- A command whose output will be long writes it to a file; the session then reads only the useful
  passage.
- But never cut the output of a command that writes something (a commit, a save, a send): its
  refusal is in the last lines and in its exit code, which a pipe can hide.

Some documents are still worth reading in full: the instructions every session starts from, plus a
specification you are writing or judging.

### Make your own tools short by default (applied by us, since 13 Dec 2026)

If your sessions call scripts of your own, have them print a short summary by default and the full
output only on request. On two of ours, a preview went from 25,843 to 2,984 characters.
Reading one record dropped from 3,304 to 2,055 characters (median). These figures measure the
tools’ output, not the context of whole sessions.

### Do not reread what has not changed (applied by us, since 15 Dec 2026)

A tool that gives a short fingerprint of a document can later answer “unchanged” instead of
sending the document again. Not measured yet.

## From the community

None yet. [Share yours](https://github.com/Youenn-B/claude-code-context-meter/issues/new?template=share-tip.yml).
