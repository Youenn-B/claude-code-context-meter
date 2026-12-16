"""Tests of the check and of the comparison page.  Run: python -m unittest discover -s tests"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import build_results as br  # noqa: E402


def block(settings="no", **group):
    g = {"version": "2.1.346", "surface": "claude-vscode", "model": "claude-opus-5-5", "calls": 590,
         "shell_result_mean": 5329, "tool_chars_per_call": 7439, "context_growth_median": 2760,
         "calls_per_conversation_median": 89, "max_context_median": 645803}
    g.update(group)
    return {"format": 1, "tool_version": "1.0.0", "os": "windows", "grouped_by": ["version", "surface", "model"],
            "context_saving_settings": settings, "groups": [g]}


def body(b, settings=None):
    text = "### Results block\n\n```json\n%s\n```\n" % json.dumps(b, indent=2)
    if settings:
        text += "\n### Context-saving settings\n\n%s\n" % settings
    return text


class TestValidate(unittest.TestCase):
    def test_valid_block_accepted(self):
        self.assertEqual(br.validate(br.extract(body(block()))), [])

    def test_block_with_a_path_refused(self):
        self.assertTrue(br.validate(block(version="/home/someone/project")))
        self.assertTrue(br.validate(block(model="C:\\Users\\someone")))

    def test_text_in_a_measure_refused(self):
        self.assertTrue(br.validate(block(calls="590 calls in my secret project")))

    def test_extra_key_refused(self):
        b = block()
        b["groups"][0]["cwd"] = "/home/someone"
        self.assertTrue(br.validate(b))
        b = block()
        b["note"] = "hello"
        self.assertTrue(br.validate(b))

    def test_unknown_format_refused_without_echo(self):
        b = block()
        b["format"] = "<script>"
        errs = br.validate(b)
        self.assertTrue(errs)
        self.assertNotIn("<script>", " ".join(errs))

    def test_not_json(self):
        with self.assertRaises(ValueError):
            br.extract("no block here")

    def test_body_written_by_hand_or_gh(self):
        self.assertEqual(br.validate(br.extract("```json\n" + json.dumps(block()) + "\n```")), [])

    def test_form_settings_answer_wins(self):
        self.assertEqual(br.extract(body(block("unknown"), "Yes"))["context_saving_settings"], "yes")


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

    def test_no_author_names(self):
        self.assertNotIn("@", br.build_page(self.subs()))


if __name__ == "__main__":
    unittest.main()
