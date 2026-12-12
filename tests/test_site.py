"""Run with: python -m unittest discover tests"""
import fnmatch, os, sys, tempfile, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import toolbox


class Site(unittest.TestCase):
    def test_no_input_box_takes_the_name_of_the_form_or_results(self):
        taken = []
        for _, _, items in toolbox.GROUPS:
            for slug, *_, fields, code in items:
                ids = [f[0] for f in fields]
                if {"calc", "out"} & set(ids) or len(ids) != len(set(ids)):
                    taken.append(slug)
        self.assertEqual(taken, [])

    def test_search_engines_are_told_about_every_calculator(self):
        import indexnow
        for slug in toolbox.slugs():
            path = f"calculators/{slug}.html"
            self.assertTrue(any(fnmatch.fnmatch(path, p) for p in indexnow.PAGES), path)

    def test_self_check_requires_every_calculator_page(self):
        import monitor
        self.assertEqual([s for s in toolbox.slugs() if f"calculators/{s}.html" not in monitor.KEY_PAGES], [])

    def test_code_change_asks_for_a_rebuild_once(self):
        import buildstate
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "pipeline"))
            os.makedirs(os.path.join(root, "data"))
            os.makedirs(os.path.join(root, "template"))
            src = os.path.join(root, "pipeline", "a.py")
            open(src, "wb").write(b"x = 1\n")
            self.assertTrue(buildstate.changed(root))
            buildstate.save(root)
            self.assertFalse(buildstate.changed(root))
            open(src, "wb").write(b"x = 1\r\n")  # Windows line endings are the same code
            self.assertFalse(buildstate.changed(root))
            open(src, "wb").write(b"x = 2\n")
            self.assertTrue(buildstate.changed(root))


if __name__ == "__main__":
    unittest.main()
