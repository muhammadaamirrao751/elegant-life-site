import ast
import glob
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class OldPythonTest(unittest.TestCase):
    """The site robot runs Python 3.11, which cannot reuse an f-string's own quote inside {...}."""

    def test_no_f_string_reuses_its_quote(self):
        bad = []
        for path in glob.glob(os.path.join(ROOT, "pipeline", "*.py")):
            source = open(path, encoding="utf-8").read()
            for node in ast.walk(ast.parse(source)):
                if not isinstance(node, ast.JoinedStr):
                    continue
                text = ast.get_source_segment(source, node) or ""
                start = re.match(r"""[rRfF]*("{3}|'{3}|"|')""", text)
                if not start:
                    continue
                quote = start.group(1)
                for part in node.values:
                    if isinstance(part, ast.FormattedValue) and quote in (ast.get_source_segment(source, part.value) or ""):
                        bad.append(f"{os.path.basename(path)}:{node.lineno}")
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
