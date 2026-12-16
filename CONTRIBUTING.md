# Contributing

Improvements are welcome, especially:

- **Other Claude Code surfaces.** We could only test the VS Code extension on Windows. If the
  terminal, the desktop app or another surface stores its transcripts elsewhere or in another
  shape, a pull request (or an issue with the folder and the field names, never the content) helps
  everyone.
- **Other systems** (macOS, Linux): folder locations and anything that differs.
- **Measures** that would help explain a difference, as long as they stay numbers.

One rule is not negotiable: **numbers only**. Nothing the script prints, and nothing in this
repository, may carry conversation text, a path, a project, person or session name, or an id.
The tests check it (`tests/test_context_meter.py`, `TestNumbersOnly`); please keep them green:

```
python -m unittest discover -s tests
```

The script stays a single file on the Python standard library, so that anyone can read it before
running it.

## Official versions

So that shared figures stay comparable, only an official, unchanged version of the script is
accepted on the comparison page: the `--share` block carries the script's version and the SHA-256
of its file (line endings brought to LF, a byte order mark dropped, exactly one final newline, so
that an ordinary download or save does not change it), checked against [RELEASES.json](RELEASES.json).

Your improvement enters through a pull request. Once it is merged, the maintainer releases it as a
new version: `TOOL_VERSION` goes up, and the new version is added to `RELEASES.json` with its
fingerprint. A test fails as long as the script and `RELEASES.json` disagree. If the way a measure
is computed changes, the release notes say so, and the comparison page shows each submission's
script version.
