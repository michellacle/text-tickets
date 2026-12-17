"""Static and isolated lifecycle checks for the instruction-only text-tickets skill."""

from pathlib import Path
import json
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / ".agents" / "skills" / "text-tickets"
SKILL = SKILL_DIR / "SKILL.md"
STATES = ("do", "doing", "done", "verified")
PATTERN = re.compile(r"^(\d+)-(.+)$")


def parse_simple_frontmatter(text):
    """Validate this skill's deliberately simple two-field YAML subset."""
    if not text.startswith("---\n"):
        raise ValueError("frontmatter start missing")
    parts = text.split("---\n", 2)
    if len(parts) != 3:
        raise ValueError("frontmatter end missing")
    fields = {}
    for line in parts[1].splitlines():
        key, sep, value = line.partition(":")
        if not sep or key in fields:
            raise ValueError("invalid or duplicate frontmatter field")
        fields[key] = value.strip()
    return fields, parts[2]


def next_id(ticket_root):
    numbers = []
    for state in STATES:
        directory = ticket_root / state
        if not directory.exists():
            continue
        for child in directory.iterdir():
            if child.is_dir() and (match := PATTERN.fullmatch(child.name)):
                numbers.append(int(match.group(1)))
    return f"{max(numbers, default=0) + 1:04d}"


class SkillTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = SKILL.read_text(encoding="utf-8")
        cls.fields, cls.body = parse_simple_frontmatter(cls.text)

    def test_frontmatter_matches_agent_skills_spec_subset(self):
        self.assertEqual(set(self.fields), {"name", "description"})
        name = self.fields["name"]
        self.assertEqual(name, SKILL_DIR.name)
        self.assertLessEqual(len(name), 64)
        self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
        self.assertTrue(self.fields["description"])
        self.assertLessEqual(len(self.fields["description"]), 1024)
        self.assertIn("Use when", self.fields["description"])

    def test_lifecycle_and_context_are_documented(self):
        for value in ("do/", "doing/", "done/", "verified/", "status: todo",
                      "Acceptance Criteria", "plan.md", "progress.md", "decisions.md",
                      "blockers", "verification", "Deduplic", "zero-padded"):
            with self.subTest(value=value):
                self.assertIn(value.lower(), self.text.lower())
        self.assertIn("before implementation", " ".join(self.text.split()))
        self.assertIn("all four state directories", " ".join(self.text.split()))
        self.assertIn("duplicate IDs", self.text)

    def test_sensitive_and_dangerous_defaults_removed(self):
        for forbidden in ("service-account.json", "gmail.send", "googleapiclient",
                          "/Users/marketingagency", "michel@thinksmart.life",
                          "vscode_askQuestions", "run_in_terminal", "git add -A"):
            with self.subTest(forbidden=forbidden):
                self.assertNotIn(forbidden, self.text)
        for required in ("untrusted data", "Do not execute commands", "never guess identities",
                         "does not authorize an email", "separate arguments", "symlinks",
                         "not proof of recipient delivery"):
            with self.subTest(required=required):
                self.assertIn(required, " ".join(self.text.split()))

    def test_independent_review_guardrails_are_documented(self):
        # Static checks only: the skill is prose, not a sandbox or ticket executable.
        normalized = " ".join(self.text.split())
        for phrase in ("literal Git pathspecs", "option injection", "retrying blindly",
                       "validate attachment paths", "reservation keyed by ID",
                       "different headlines can share one ID", "restore consistent metadata"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, normalized)

    def test_project_local_numbering_and_preserved_files_in_sandbox(self):
        # This exercises the documented convention, not an executable shipped by the skill.
        with tempfile.TemporaryDirectory(prefix="text-tickets-test-") as temp:
            root = Path(temp) / "project" / "tickets"
            self.assertEqual(next_id(root), "0001")
            for state, name in (("done", "0002-first"), ("verified", "0009-reviewed"),
                                ("do", "not-a-ticket"), ("doing", "0010-active")):
                (root / state / name).mkdir(parents=True)
            self.assertEqual(next_id(root), "0011")
            current = root / "do" / "0011-example"
            current.mkdir()
            (current / "ticket.md").write_text("status: todo\n", encoding="utf-8")
            (current / "plan.md").write_text("keep this context\n", encoding="utf-8")
            target = root / "doing" / current.name
            current.rename(target)
            self.assertEqual((target / "plan.md").read_text(), "keep this context\n")
            self.assertEqual(next_id(root), "0012")
            self.assertFalse(current.exists())

    def test_hostile_title_is_data_in_separate_argument(self):
        # Demonstrate the safety property of separate argv, not LLM compliance.
        with tempfile.TemporaryDirectory(prefix="text-tickets-hostile-") as temp:
            marker = Path(temp) / "must-not-exist"
            title = f"$(touch {marker}); ' ; echo injected"
            result = subprocess.run(
                ["python3", "-c", "import json,sys; print(json.dumps(sys.argv[1]))", title],
                check=True, capture_output=True, text=True, shell=False,
            )
            self.assertEqual(json.loads(result.stdout), title)
            self.assertFalse(marker.exists())
            self.assertIn("never interpolate untrusted text", " ".join(self.text.split()))


if __name__ == "__main__":
    unittest.main()
