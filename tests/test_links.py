import os, sys, unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pipeline"))
import links

PAGE = '<main><h2 id="a">A</h2><p>Text.</p><h2 id="b">B</h2><p>More.</p></main>'


class PlaceTests(unittest.TestCase):
    def test_adds_at_end_of_section_once(self):
        once = links.place(PAGE, "a", "x", "See [this].")
        self.assertIn('<a href="../guides/x.html">this</a>.</p>', once)
        self.assertLess(once.index("x.html"), once.index('<h2 id="b">'))
        self.assertEqual(links.place(once, "a", "x", "See [this]."), once)

    def test_two_links_share_a_paragraph(self):
        both = links.place(links.place(PAGE, "a", "x", "See [x]."), "a", "y", "Or [y].")
        self.assertEqual(both.count('<p class="more">'), 1)

    def test_missing_section_leaves_page_alone(self):
        self.assertEqual(links.place(PAGE, "nope", "x", "See [x]."), PAGE)


if __name__ == "__main__":
    unittest.main()
