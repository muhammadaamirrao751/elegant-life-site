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


if __name__ == "__main__":
    unittest.main()
