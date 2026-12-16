"""Tests of the check and of the comparison page.  Run: python -m unittest discover -s tests"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import build_results as br  # noqa: E402

SHA = "a" * 64
REL = {"1.0.0": SHA}


def block(settings="no", **group):
    g = {"version": "2.1.346", "surface": "claude-vscode", "model": "claude-opus-5-5", "calls": 590,
         "shell_result_mean": 5329, "tool_chars_per_call": 7439, "context_growth_median": 2760,
         "calls_per_conversation_median": 89, "max_context_median": 645803}
    g.update(group)
    return {"format": 1, "tool_version": "1.0.0", "script_sha256": SHA, "os": "windows", "grouped_by": ["version", "surface", "model"],
            "context_saving_settings": settings, "groups": [g]}


def body(b, settings=None):
    text = "### Results block\n\n```json\n%s\n```\n" % json.dumps(b, indent=2)
    if settings:
        text += "\n### Context-saving settings\n\n%s\n" % settings
    return text


class TestValidate(unittest.TestCase):
    def test_valid_block_accepted(self):
        self.assertEqual(br.validate(br.extract(body(block())), REL), [])

    def test_block_with_a_path_refused(self):
        self.assertTrue(br.validate(block(version="/home/someone/project"), REL))
        self.assertTrue(br.validate(block(model="C:\\Users\\someone"), REL))

    def test_text_in_a_measure_refused(self):
        self.assertTrue(br.validate(block(calls="590 calls in my secret project"), REL))

    def test_extra_key_refused(self):
        b = block()
        b["groups"][0]["cwd"] = "/home/someone"
        self.assertTrue(br.validate(b, REL))
        b = block()
        b["note"] = "hello"
        self.assertTrue(br.validate(b, REL))

    def test_unknown_format_refused_without_echo(self):
        b = block()
        b["format"] = "<script>"
        errs = br.validate(b, REL)
        self.assertTrue(errs)
        self.assertNotIn("<script>", " ".join(errs))

    def test_modified_script_refused(self):
        b = block()
        b["script_sha256"] = "b" * 64
        self.assertTrue(br.validate(b, REL))
        b = block()
        b["tool_version"] = "9.9.9"
        self.assertTrue(br.validate(b, REL))
        b = block()
        del b["script_sha256"]
        self.assertTrue(br.validate(b, REL))

    def test_releases_file_is_read(self):
        self.assertIsInstance(br.load_releases(), dict)

    def test_not_json(self):
        with self.assertRaises(ValueError):
            br.extract("no block here")

    def test_body_written_by_hand_or_gh(self):
        self.assertEqual(br.validate(br.extract("```json\n" + json.dumps(block()) + "\n```"), REL), [])

    def test_form_settings_answer_wins(self):
        self.assertEqual(br.extract(body(block("unknown"), "Yes"))["context_saving_settings"], "yes")


class TestReviewCases(unittest.TestCase):
    """Cases from the review before the first release, red before their fix."""

    def test_names_of_another_shape_refused(self):
        self.assertTrue(br.validate(block(model="www.example-evil.com"), REL))
        self.assertTrue(br.validate(block(surface="acme-billing-client"), REL))
        self.assertEqual(br.validate(block(model="other", surface="cli"), REL), [])

    def test_subagents_and_repeated_groups_refused(self):
        b = block()
        b["grouped_by"] = ["version", "surface", "model", "thread"]
        self.assertTrue(br.validate(b, REL))
        b = block()
        b["groups"].append(dict(b["groups"][0]))
        self.assertTrue(br.validate(b, REL))

    def test_hand_made_issues_never_raise(self):
        b = block()
        b["grouped_by"] = [["version"]]
        for body_text in ("```json\n%s\n```" % json.dumps(b), "[" * 60000 + "]" * 60000, '{"format": 1, "groups": [[]]}'):
            parsed, errs = br.check(body_text, REL)
            self.assertTrue(errs)


class TestAction(unittest.TestCase):
    """run_action with a fake GitHub API: no network."""

    def run_action(self, issues, current, action):
        import tempfile
        calls = []

        def fake_api(method, path, data=None):
            calls.append((method, path, data))
            return issues if method == "GET" and "page=1" in path else ([] if method == "GET" else {})
        old_api, old_cwd = br.api, os.getcwd()
        with tempfile.TemporaryDirectory() as d:
            ev = os.path.join(d, "event.json")
            with open(ev, "w", encoding="utf-8") as f:
                json.dump({"action": action, "issue": {"number": current}}, f)
            os.environ.update(GITHUB_REPOSITORY="o/r", GITHUB_EVENT_PATH=ev)
            br.api = fake_api
            os.chdir(d)
            try:
                br.run_action()
                with open("RESULTS.md", encoding="utf-8") as f:
                    page = f.read()
            finally:
                br.api = old_api
                os.chdir(old_cwd)
        return page, [c for c in calls if c[0] == "POST"]

    def issues(self):
        rel = br.load_releases()
        version, sha = sorted(rel.items())[-1]

        def official(**group):
            b = block(**group)
            b.update(tool_version=version, script_sha256=sha)
            return b
        broken = official()
        broken["grouped_by"] = [["version"]]
        return [
            {"number": 1, "labels": [{"name": "results"}], "body": body(official())},
            {"number": 2, "labels": [], "body": "```json\n%s\n```" % json.dumps(official(shell_result_mean=4000))},
            {"number": 3, "labels": [{"name": "results"}], "body": body(broken)},
            {"number": 4, "labels": [{"name": "tip"}], "body": "Use a smaller output."},
            {"number": 5, "labels": [{"name": "tip"}], "body": "Before:\n" + body(official()) + "After:\n" + body(official(calls=99))},
        ]

    def test_a_tip_with_blocks_is_never_a_submission(self):
        page, posts = self.run_action(self.issues(), 5, "opened")
        self.assertNotIn("| #5 |", page)
        self.assertEqual(posts, [])
        self.assertIn("| 2.1.346 | claude-opus-5-5 | claude-vscode | 2 |", page)   # #1 and #2 only

    def test_the_block_the_script_really_prints_is_accepted(self):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
        import context_meter as cm
        row = dict(block()["groups"][0])
        real = cm.share_block([row], ["version", "surface", "model"], "no")
        self.assertIn(real["os"], ("windows", "linux", "macos"))
        self.assertEqual(br.validate(real), [])
        self.assertEqual([cm.os_name(s) for s in ("Windows", "Linux", "Darwin", "FreeBSD")],
                         ["windows", "linux", "macos", "other"])

    def test_one_broken_issue_does_not_stop_the_page(self):
        page, posts = self.run_action(self.issues(), 1, "opened")
        self.assertIn("| #1 |", page)
        self.assertIn("| #2 |", page)          # created by gh, without its label
        self.assertNotIn("| #3 |", page)
        self.assertNotIn("| #4 |", page)
        self.assertEqual(len(posts), 1)        # the comparison reply to #1, accepted

    def test_accepted_submission_gets_its_comparison(self):
        page, posts = self.run_action(self.issues(), 1, "opened")
        reply = posts[0][2]["body"]
        self.assertIn("Your figures are counted", reply)
        # shell result mean: #1 has 5,329; the only other same-setup submission, #2, has 4,000
        self.assertIn("| 2.1.346 | claude-opus-5-5 | shell result, chars (mean) | 5,329 | 4,000 | 1 |", reply)
        self.assertIn("https://github.com/o/r/blob/main/RESULTS.md", reply)
        self.assertNotIn("@", reply)
        self.assertEqual(self.run_action(self.issues(), 1, "labeled")[1], [])

    def test_reply_lists_own_submissions_and_links_first(self):
        issues = self.issues()
        issues[0]["user"] = {"login": "alice"}
        issues[1]["user"] = {"login": "bob"}
        later = dict(issues[0], number=6)
        page, posts = self.run_action(issues + [later], 1, "opened")
        reply = posts[0][2]["body"]
        self.assertIn("Your other submissions: #6.", reply)
        self.assertNotIn("#2", reply.split("Your other submissions")[1].split("\n")[0])
        self.assertLess(reply.index("RESULTS.md"), reply.index("| version |"))   # the link comes first
        self.assertIn("issues?q=author%3A%40me", reply)
        self.assertNotIn("alice", page + reply)
        self.assertNotIn("bob", page + reply)

    def test_page_has_charts(self):
        page, _ = self.run_action(self.issues(), 1, "labeled")
        self.assertIn("```mermaid\nxychart-beta\n", page)
        self.assertIn('x-axis ["2.1.346"]', page)
        self.assertIn("bar [4664]", page)      # median of 5,329 and 4,000

    def test_one_reply_only_when_opened_or_edited(self):
        self.assertEqual(len(self.run_action(self.issues(), 3, "opened")[1]), 1)
        self.assertEqual(len(self.run_action(self.issues(), 3, "labeled")[1]), 0)
        self.assertEqual(len(self.run_action(self.issues(), 3, "closed")[1]), 0)
        self.assertEqual(len(self.run_action(self.issues(), 4, "opened")[1]), 0)   # a tip gets no refusal


class TestPage(unittest.TestCase):
    def subs(self):
        return [(3, block()), (7, block(shell_result_mean=4000)), (9, block("yes", shell_result_mean=1500))]

    def test_same_input_same_page(self):
        self.assertEqual(br.build_page(self.subs()), br.build_page(list(reversed(self.subs()))))

    def test_median_and_split_by_settings(self):
        page = br.build_page(self.subs())
        default, tuned = page.split("## With context-saving settings")
        self.assertIn("| 2.1.346 | claude-opus-5-5 | claude-vscode | 2 | 89 | 4,664 |", default)  # median of 5329 and 4000
        self.assertIn("| #9 |", tuned)
        self.assertNotIn("| #9 |", default)

    def test_script_version_shown(self):
        self.assertIn("| #3 | 1.0.0 | windows |", br.build_page(self.subs()))

    def test_no_author_names(self):
        self.assertNotIn("@", br.build_page(self.subs()))


if __name__ == "__main__":
    unittest.main()
