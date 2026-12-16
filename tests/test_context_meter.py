"""Tests on made-up transcripts with known answers.  Run: python -m unittest discover -s tests"""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import context_meter as cm  # noqa: E402

SECRET = "SECRET-project-name-and-text"


def assistant(mid, ctx, version="2.1.339", model="claude-opus-5-5", surface="claude-vscode", tools=(), ts="2026-12-10T10:00:00Z", sidechain=False):
    content = [{"type": "tool_use", "id": t, "name": n, "input": {"command": SECRET}} for t, n in tools]
    content.append({"type": "text", "text": SECRET})
    return {"type": "assistant", "version": version, "entrypoint": surface, "timestamp": ts, "isSidechain": sidechain,
            "cwd": "/home/" + SECRET, "sessionId": SECRET,
            "message": {"id": mid, "model": model, "content": content,
                        "usage": {"input_tokens": 10, "cache_read_input_tokens": ctx - 10, "cache_creation_input_tokens": 0}}}


def result(tool_id, text, version="2.1.339", surface="claude-vscode", ts="2026-12-10T10:00:01Z", image=False):
    content = [{"type": "text", "text": text}]
    if image:
        content.append({"type": "image", "source": {"data": SECRET}})
    return {"type": "user", "version": version, "entrypoint": surface, "timestamp": ts, "cwd": "/home/" + SECRET,
            "message": {"content": [{"type": "tool_result", "tool_use_id": tool_id, "content": content}]}}


def write(path, records, garbage=False):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r) + "\n")
        if garbage:
            f.write("{not json " + SECRET + "\n")


def run(args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = cm.main(args)
    return code, out.getvalue(), err.getvalue()


class Fixture(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = os.path.join(self.tmp.name, "projects")
        # Conversation A: three calls on 2.1.339, one call written on two lines, a shell result
        # of 1 000 chars, a Read result of 300 chars with an image, then a compaction (drop).
        a1 = assistant("m1", 20000, tools=[("t1", "Bash")])
        a1b = assistant("m1", 20000, tools=[("t2", "Read")])        # same call, second block line
        write(os.path.join(self.root, SECRET, "a.jsonl"), [
            a1, a1b,
            result("t1", "x" * 1000), result("t2", "y" * 300, image=True),
            assistant("m2", 23000, tools=[("t3", "PowerShell")]),
            result("t3", "z" * 3000),
            assistant("m3", 8000),                                 # compaction: a drop
        ], garbage=True)
        # Conversation B: switches version mid-way; one synthetic message; a subagent line.
        write(os.path.join(self.root, SECRET, "b.jsonl"), [
            assistant("n1", 30000, version="2.1.339"),
            assistant("n2", 31000, version="2.1.346", tools=[("u1", "Bash")]),
            result("u1", "w" * 6000, version="2.1.346"),
            assistant("n3", 36000, version="2.1.346"),
            assistant("syn", 99999, version="2.1.346", model="<synthetic>"),
            assistant("s1", 50000, version="2.1.346", sidechain=True),
        ])
        # Conversation C: names that are not of the expected shape (a path as version, text as model).
        write(os.path.join(self.root, SECRET, "c.jsonl"), [
            assistant("k%d" % i, 1000 + i, version="/home/" + SECRET, model=SECRET, surface=SECRET) for i in range(3)])
        # A subagent file, in its own folder.
        write(os.path.join(self.root, SECRET, "b", "subagents", "agent-1.jsonl"), [
            assistant("x1", 70000, version="2.1.346", sidechain=True),
        ])

    def tearDown(self):
        self.tmp.cleanup()

    def groups(self, *extra):
        code, out, _ = run(["--dir", self.root, "--min-calls", "1", "--format", "json"] + list(extra))
        self.assertEqual(code, 0)
        return {tuple(g[d] for d in json.loads(out)["grouped_by"]): g for g in json.loads(out)["groups"]}


class TestMeasures(Fixture):
    def test_calls_counted_once_per_message_and_synthetic_ignored(self):
        g = self.groups("--by", "version")
        self.assertEqual(g[("2.1.339",)]["calls"], 4)          # m1, m2, m3, n1
        self.assertEqual(g[("2.1.346",)]["calls"], 2)          # n2, n3 (not syn, not sidechain)
        self.assertEqual(g[("2.1.339",)]["conversations"], 2)
        self.assertEqual(g[("2.1.346",)]["conversations"], 1)

    def test_tool_results(self):
        v1 = self.groups("--by", "version")[("2.1.339",)]
        self.assertEqual(v1["shell_results"], 2)
        self.assertEqual(v1["shell_result_mean"], 2000)        # (1000 + 3000) / 2
        self.assertEqual(v1["tool_results"], 3)
        self.assertEqual(v1["tool_result_median"], 1000)
        self.assertEqual(v1["tool_chars_per_call"], 1075)      # 4300 / 4

    def test_context_growth_drops_and_first_context(self):
        v1 = self.groups("--by", "version")[("2.1.339",)]
        self.assertEqual(v1["context_growth_median"], 3000)    # only m1 -> m2 grows; m2 -> m3 is a drop
        self.assertEqual(v1["context_drops"], 1)
        self.assertEqual(v1["first_context_median"], 25000)    # median of 20000 (A) and 30000 (B)
        v2 = self.groups("--by", "version")[("2.1.346",)]
        self.assertEqual(v2["context_growth_median"], 5000)    # n2 -> n3, within 2.1.346 only

    def test_grouping_by_model_and_surface(self):
        g = self.groups()
        self.assertIn(("2.1.339", "claude-vscode", "claude-opus-5-5"), g)

    def test_subagents_apart_only_on_request(self):
        g = self.groups("--by", "version", "--include-subagents")
        self.assertEqual(g[("2.1.346", "subagent")]["calls"], 2)   # the sidechain line and the subagent file
        self.assertEqual(g[("2.1.346", "main")]["calls"], 2)

    def test_date_filter(self):
        g = self.groups("--by", "version", "--since", "2026-12-11")
        self.assertEqual(g, {})

    def test_min_calls_hides_small_groups(self):
        code, out, _ = run(["--dir", self.root, "--by", "version", "--format", "json"])
        self.assertEqual(json.loads(out)["groups"], [])

    def test_unreadable_line_is_counted_not_fatal(self):
        code, _, err = run(["--dir", self.root, "--min-calls", "1"])
        self.assertEqual(code, 0)
        self.assertIn("1 unreadable line(s) skipped", err)

    def test_empty_folder(self):
        with tempfile.TemporaryDirectory() as d:
            code, _, err = run(["--dir", d])
        self.assertEqual(code, 1)
        self.assertIn("No transcript found", err)

    def test_unsafe_names_become_other(self):
        g = self.groups()
        self.assertEqual(g[("other", "other", "other")]["calls"], 3)


class TestReviewCases(unittest.TestCase):
    """Cases from the review before the first release, red before their fix."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = os.path.join(self.tmp.name, "projects")

    def tearDown(self):
        self.tmp.cleanup()

    def test_first_context_is_the_conversations_first_call_even_with_since(self):
        write(os.path.join(self.root, "p", "a.jsonl"),
              [assistant("d1-%d" % i, 20000 + i * 1000, ts="2026-12-01T10:00:00Z") for i in range(3)] +
              [assistant("d2-%d" % i, 300000 + i * 1000, ts="2026-12-02T10:00:00Z") for i in range(3)])
        code, out, _ = run(["--dir", self.root, "--by", "version", "--min-calls", "1", "--format", "json"])
        self.assertEqual(json.loads(out)["groups"][0]["first_context_median"], 20000)
        code, out, _ = run(["--dir", self.root, "--by", "version", "--min-calls", "1", "--format", "json", "--since", "2026-12-02"])
        g = json.loads(out)["groups"][0]
        self.assertIsNone(g["first_context_median"])
        self.assertEqual(g["calls"], 3)

    def test_model_or_surface_of_another_shape_becomes_other(self):
        write(os.path.join(self.root, "p", "a.jsonl"),
              [assistant("m%d" % i, 1000 + i, model="acme-corp-internal-proxy", surface="acme-billing-client") for i in range(3)])
        code, out, _ = run(["--dir", self.root, "--min-calls", "1", "--share"])
        self.assertNotIn("acme", out)
        self.assertIn('"model": "other"', out)

    def test_share_refuses_subagents(self):
        with self.assertRaises(SystemExit):
            run(["--dir", self.root, "--share", "--include-subagents"])

    def test_fingerprint_survives_bom_and_final_newline(self):
        base = b"x = 1\ny = 2\n"
        variants = [base, base.replace(b"\n", b"\r\n"), b"\xef\xbb\xbf" + base, base.rstrip(b"\n"), base + b"\n"]
        hashes = set()
        for i, v in enumerate(variants):
            p = os.path.join(self.tmp.name, "v%d.py" % i)
            with open(p, "wb") as f:
                f.write(v)
            hashes.add(cm.script_sha256(p))
        self.assertEqual(len(hashes), 1)


class TestNumbersOnly(Fixture):
    def test_no_text_from_transcripts_reaches_any_output(self):
        for fmt in ("md", "csv", "json"):
            code, out, err = run(["--dir", self.root, "--min-calls", "1", "--format", fmt, "--share", "--settings", "no"])
            self.assertEqual(code, 0)
            for s in (SECRET, self.root, self.tmp.name, "a.jsonl"):
                self.assertNotIn(s, out + err, (fmt, s))

    def test_share_block(self):
        code, out, _ = run(["--dir", self.root, "--min-calls", "1", "--share", "--settings", "yes"])
        block = json.loads(out.split("```json", 1)[1].split("```", 1)[0])
        self.assertEqual(block["format"], cm.SHARE_FORMAT)
        self.assertEqual(block["context_saving_settings"], "yes")
        self.assertTrue(block["groups"])


class TestRelease(unittest.TestCase):
    def test_hash_ignores_line_endings(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = os.path.join(d, "a.py"), os.path.join(d, "b.py")
            with open(a, "wb") as f:
                f.write(b"x = 1\ny = 2\n")
            with open(b, "wb") as f:
                f.write(b"x = 1\r\ny = 2\r\n")
            self.assertEqual(cm.script_sha256(a), cm.script_sha256(b))

    def test_this_version_is_released_with_this_hash(self):
        """Changing the script means a new version: bump TOOL_VERSION and add it to RELEASES.json."""
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "RELEASES.json"), encoding="utf-8") as f:
            releases = json.load(f)
        self.assertEqual(releases.get(cm.TOOL_VERSION), cm.script_sha256())

    def test_share_block_carries_version_and_hash(self):
        b = cm.share_block([], ["version"], "no")
        self.assertEqual((b["tool_version"], b["script_sha256"]), (cm.TOOL_VERSION, cm.script_sha256()))


class TestConfig(unittest.TestCase):
    def test_config_file_lists_folders(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "context_meter.json"), "w", encoding="utf-8") as f:
                json.dump({"dirs": ["~/somewhere"]}, f)
            self.assertEqual(cm.config_dirs(d), [os.path.expanduser("~/somewhere")])
            self.assertEqual(cm.config_dirs(os.path.join(d, "nothing")), [])


if __name__ == "__main__":
    unittest.main()
