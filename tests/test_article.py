import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "pipeline"))
import article


class ArticleTest(unittest.TestCase):
    def test_contents_links_every_section(self):
        body, nav = article.contents('<h2>One &amp; two</h2><p>x</p><h2 id="keep">Three</h2><h2>Four</h2>')
        self.assertIn('<h2 id="one-two">One &amp; two</h2>', body)  # same id the site's own links use
        self.assertIn('href="#one-two">One &amp; two</a>', nav)
        self.assertIn('href="#keep">Three</a>', nav)

    def test_short_pages_get_no_contents(self):
        self.assertEqual(article.contents("<h2>Only</h2>")[1], "")

    def test_share_links_are_plain_and_encoded(self):
        out = article.share("https://example.com/a.html", "A & B", "https://example.com/i.webp")
        self.assertIn("pinterest.com/pin/create/button/?url=https%3A%2F%2Fexample.com%2Fa.html", out)
        self.assertIn("A%20%26%20B", out)
        self.assertNotIn("<script", out)

    def test_every_calculator_guide_link_points_at_real_pages(self):
        import toolbox
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        for calc, (guide, _) in article.CALC_GUIDES.items():
            self.assertIn(calc, toolbox.slugs())
            self.assertTrue(os.path.exists(os.path.join(root, "guides", guide + ".html")), guide)

    def test_calculator_finder_hides_cards_and_empty_groups(self):
        self.assertIn('id="find-calc"', article.FINDER)
        self.assertIn(".cg[hidden]{display:none}", article.FINDER)


if __name__ == "__main__":
    unittest.main()
