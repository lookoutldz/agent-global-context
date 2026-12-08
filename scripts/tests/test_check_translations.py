# Run with: python3 -B scripts/tests/test_check_translations.py
import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "check_translations.py"
SPEC = importlib.util.spec_from_file_location("check_translations", SCRIPT)
check_translations = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_translations)


def numbers(text):
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "rule.md"
        path.write_text(text, encoding="utf-8")
        return check_translations.outline(path)["numbers"]


class NumberTest(unittest.TestCase):
    def test_numbers_next_to_chinese_characters_are_counted(self):
        self.assertEqual({"10": 1, "3": 1}, dict(numbers("- 超过10分钟或第3次失败时升级\n")))

    def test_digits_inside_ascii_words_and_inline_code_are_ignored(self):
        self.assertEqual({"7.6": 1}, dict(numbers("- IPv6 needs OpenSSH 7.6 and `v2`\n")))


class ScopeTest(unittest.TestCase):
    def test_checks_root_and_common_while_ignoring_personal(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "AGENTS.md").write_text("# Root\n\n- Keep `common/`.\n", encoding="utf-8")
            (root / "AGENTS_ZH.md").write_text("# 根\n\n- 保留 `common/`。\n", encoding="utf-8")
            common_dev = root / "common" / "development"
            common_dev.mkdir(parents=True)
            (common_dev / "rule.md").write_text("# Rule\n\n- Use `foo`.\n", encoding="utf-8")
            (common_dev / "rule_ZH.md").write_text("# 规则\n\n- 使用 `foo`。\n", encoding="utf-8")
            personal = root / "personal" / "development"
            personal.mkdir(parents=True)
            # Unpaired file in personal/ must be ignored by agent-global-context validator.
            (personal / "notes.md").write_text("# Unpaired personal note\n", encoding="utf-8")

            problems = check_translations.find_problems(root)
            self.assertEqual([], problems)

    def test_catches_root_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "AGENTS.md").write_text("# Root\n\n- Keep `common/`.\n", encoding="utf-8")
            (root / "AGENTS_ZH.md").write_text("# 根\n\n- 缺少行内代码。\n", encoding="utf-8")
            (root / "common").mkdir()

            problems = check_translations.find_problems(root)
            self.assertEqual(1, len(problems))
            self.assertIn("AGENTS.md", problems[0])


class LinkAndPathTest(unittest.TestCase):
    def test_catches_broken_common_path_and_relative_link_while_ignoring_personal(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "README.md").write_text(
                "See [broken](common/missing.md) and `~/agent-global-context/personal/machine/hosts.yaml`.\n",
                encoding="utf-8",
            )
            common = root / "common" / "development"
            common.mkdir(parents=True)
            (common / "rule.md").write_text(
                "# Rule\n\n- Missing `~/agent-global-context/common/development/nope.md`.\n"
                "```md\n~/agent-global-context/common/development/ignored-in-fence.md\n```\n",
                encoding="utf-8",
            )
            (common / "rule_ZH.md").write_text(
                "# 规则\n\n- 缺失 `~/agent-global-context/common/development/nope.md`。\n"
                "```md\n~/agent-global-context/common/development/ignored-in-fence.md\n```\n",
                encoding="utf-8",
            )

            problems = check_translations.find_problems(root)
            self.assertEqual(3, len(problems))
            self.assertTrue(any("README.md: broken link: common/missing.md" in p for p in problems))
            self.assertTrue(any("rule.md: missing path:" in p for p in problems))
            self.assertTrue(any("rule_ZH.md: missing path:" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
