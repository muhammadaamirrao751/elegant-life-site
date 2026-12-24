"""Quick answers on calculators: one for each, and every number matches the calculator's own worked example."""
import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
import calcquick
import toolbox

NUMBER = r"\d+(?:\.\d+)?"


def numbers(text):
    return {float(n) for n in re.findall(NUMBER, re.sub(r"(?<=\d),(?=\d{3})", "", text))}


class QuickAnswers(unittest.TestCase):
    items = [x for _, _, group in toolbox.GROUPS for x in group]

    def test_every_calculator_has_a_short_answer(self):
        for x in self.items:
            words = len(calcquick.text(x[0], x[4]).split())
            self.assertTrue(12 <= words <= 65, f"{x[0]}: {words} words")

    def test_example_numbers_come_from_the_calculator(self):
        with open(os.path.join(ROOT, "pipeline", "calcexamples.json"), encoding="utf-8") as f:
            real = json.load(f)
        for slug, example in calcquick.EXAMPLE.items():
            pool = numbers(" ".join(a + " " + b for a, b in real[slug]["ins"] + real[slug]["outs"]))
            if slug == "quadratic-formula-calculator":
                pool.add(0.0)  # "= 0" is part of the equation
            self.assertEqual(numbers(example) - pool, set(), slug)


if __name__ == "__main__":
    unittest.main()
