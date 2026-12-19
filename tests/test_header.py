import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "pipeline"))
import guides, motion, search

LINKS = ("topics/home-decor-ideas.html", "topics/fashion-style.html", "topics/skincare-routine.html",
         "calculators/", "search.html")


class HeaderTest(unittest.TestCase):
    def test_inner_pages_and_home_share_the_menu(self):
        doc = guides.page("T", "D", "https://example.test/", "<h1>T</h1>", [], prefix="../")
        head = doc.split("<header")[1].split("</header>")[0]
        for link in LINKS:
            self.assertIn(f'href="../{link}"', head)
        src = open(motion.__file__, encoding="utf-8").read()
        nav = src.split('<nav id="nav">')[1].split("</nav>")[0]
        for link in LINKS:
            self.assertIn(f'href="{link}"', nav)

    def test_studio_button_is_in_both_menus_and_on_home(self):
        doc = guides.page("T", "D", "https://example.test/", "<h1>T</h1>", [], prefix="../")
        self.assertIn('href="../motion.html#studio">Studio</a>', doc)
        self.assertIn('href="motion.html#studio">Studio</a>', open(motion.__file__, encoding="utf-8").read())
        import home
        self.assertIn("Open the Room Studio", open(home.__file__, encoding="utf-8").read())

    def test_search_lists_guides_and_calculators(self):
        kinds = {e["k"] for e in search.entries()}
        self.assertTrue({"Guide", "Calculator"} <= kinds)


if __name__ == "__main__":
    unittest.main()
