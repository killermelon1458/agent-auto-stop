"""Static checks of the checkpoint procedure text (no tmux, model or host tools needed)."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PROCEDURE = (ROOT / "stop-and-compact.md").read_text()
PARAGRAPHS = [p for p in PROCEDURE.split("\n\n") if p.strip()]


def index_of(phrase):
    matches = [i for i, p in enumerate(PARAGRAPHS) if phrase in p]
    if len(matches) != 1:
        raise AssertionError(f"expected one paragraph containing {phrase!r}, found {matches}")
    return matches[0]


class ProcedureTests(unittest.TestCase):
    def test_order_minimal_checkpoint_then_required_duties_then_optional_work(self):
        stop = index_of("Stop starting work on the current assignment")
        minimal = index_of("Write the first useful version before gathering more information")
        duties = index_of("still before optional work, carry out the checkpoint duties")
        optional = index_of("If time and allowance remain, expand the same file")
        finish = index_of("Report its path and any important in-flight operation, then end the turn")
        self.assertLess(stop, minimal)
        self.assertLess(minimal, duties)
        self.assertLess(duties, optional)
        self.assertLess(optional, finish)

    def test_required_duties_are_complete_and_mandatory(self):
        duties = PARAGRAPHS[index_of("carry out the checkpoint duties")]
        for phrase in (
            "global, host and project instructions already in your context",
            "Do not search for other procedures first",
            "list the resources you still hold, or state `none`",
            "Release only your own resources that are no longer needed",
            "each through its own documented procedure",
            "Keep anything an in-flight operation or the next safe action needs",
            "never release another session's resources",
            "If a required procedure or tool is unavailable, keep the resource, record the blocker",
            "These duties are required, not the optional cleanup skipped below",
        ):
            self.assertIn(phrase, duties)

    def test_existing_safeguards_are_preserved(self):
        for phrase in (
            "Write a new persistent Markdown checkpoint immediately",
            "exclusively with private permissions",
            "keep the checkpoint local and untracked",
            "the exact next safe action",
            "do the minimum needed and record it",
            "Exclude credentials, secrets, and sensitive raw data",
            "grants no new authorization",
            "Preserve the minimal file if you cannot expand it",
            "Resume the original assignment only on a new explicit instruction",
        ):
            self.assertIn(phrase, PROCEDURE)

    def test_procedure_is_independent_of_any_particular_host(self):
        for pattern in (r"/home/", r"~/\.", r"agent-activity", r"android", r"AGENTS\.md", r"CLAUDE\.md"):
            self.assertIsNone(re.search(pattern, PROCEDURE, re.I), pattern)

    def test_short_prompt_still_points_at_the_canonical_procedure(self):
        prompt = (ROOT / "stop-and-compact.prompt.md").read_text()
        self.assertIn("Immediately read and follow", prompt)
        self.assertTrue(prompt.strip().endswith("/stop-and-compact.md"))


if __name__ == "__main__":
    unittest.main()
