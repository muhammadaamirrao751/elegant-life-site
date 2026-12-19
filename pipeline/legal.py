"""Terms of use and cookie policy pages."""
import os

import guides

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIL = "elegantlifeguides@hotmail.com"
CONTACT = f'<h2>Contact</h2><p>Email <a href="mailto:{MAIL}">{MAIL}</a>.</p>'

TERMS = """<p>Last updated: 10 December 2026</p>
<p>Elegant Life (elegantlifeguides.com) is run by Muhammad Aamir Rao, a sole trader in Australia. By using this website you agree to these terms.</p>
<h2>General information only</h2><p>Our guides and calculators give general ideas and estimates. They are not professional, medical or trade advice. Check your own measurements and product labels before you buy. For a skin, hair or health concern, ask a qualified professional.</p>
<h2>Shops, payments and refunds</h2><p>We do not sell products or take payments. When you buy from a shop we link to, your contract is with that shop, and its delivery, return and refund rules apply.</p>
<h2>Affiliate links</h2><p>Some links are affiliate links. We may earn a commission if you buy through them, at no extra cost to you.</p>
<h2>Our content</h2><p>Please do not copy or republish our text or images without permission. Sharing a link or saving our Pins is welcome. Brand names belong to their owners. If you believe something here uses your work without permission, email us and we will review it.</p>
<h2>Responsibility</h2><p>We try to keep information correct, but we cannot promise it is complete or always up to date. As far as the law allows, we are not responsible for loss from relying on it or from other websites. Nothing in these terms limits any right you have under the Australian Consumer Law or other laws that cannot be excluded.</p>
<h2>Law and changes</h2><p>These terms are governed by the law of New South Wales, Australia. We may update them and will change the date above.</p>"""

COOKIES = """<p>Last updated: 19 December 2026</p>
<p>Cookies are small files a website can save in your browser.</p>
<h2>What this site uses</h2><ul>
<li><b>Your choices (browser storage).</b> Remembers your cookie answer and your colour theme.</li>
<li><b>Google Analytics and Google Tag Manager.</b> Count visits. They load, and set cookies, only if you tap Accept.</li>
<li><b>Microsoft Clarity.</b> Shows how pages are used (clicks and scrolling). It loads only if you tap Accept, is not used on the calculator pages, and page text and anything typed is masked. Microsoft may set cookies.</li>
<li><b>Cloudflare.</b> Protects the site and may set a necessary security cookie.</li>
<li><b>Shops and affiliate networks.</b> If you click a shop link, the shop and networks such as Awin or Sovrn may set cookies on their own sites.</li></ul>
<h2>Change your choice</h2><p><a href="#" onclick="elCookieSettings();return false">Open cookie settings</a>. You can also delete cookies in your browser settings.</p>
<p>See also our <a href="privacy.html">privacy policy</a>.</p>"""


def write(site):
    guides.SITE = guides.SITE or site
    for slug, name, text, desc in (("terms", "Terms of use", TERMS, "The terms for using Elegant Life guides, calculators and links."),
                                   ("cookies", "Cookie policy", COOKIES, "What cookies Elegant Life uses and how to change your choice.")):
        body = f'<p class="crumbs"><a href="./">Home</a> \u203a {name}</p><h1>{name}</h1>{text}{CONTACT}'
        open(os.path.join(ROOT, slug + ".html"), "w", encoding="utf-8").write(
            guides.page(f"{name} | Elegant Life", desc, f"{site}/{slug}.html", body, []))
