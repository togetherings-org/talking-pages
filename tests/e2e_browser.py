"""
The game's browser test: plays it in Chromium on Edugame Kit's test page, which pretends to be a learning
system (Kolibri). The Build workflow runs it (game.yml's "browser-tests" input):

    python -m tests.e2e_browser [--screenshots DIR]

Needs Edugame Kit and Playwright: pip install playwright && python -m playwright install chromium.
It checks every language opens and fits a phone, plays tests/kolibri_play.py (the steps a real Kolibri
plays later), checks the website's menu of books and each book's page, and fails on any error or warning in
the browser. Add the game's own checks in main().
"""
import argparse
import os
import sys

from playwright.sync_api import sync_playwright

from edugame import project, testing

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME = project.load(ROOT)


def check_languages(page, base, shots):
    """Each language opens, the page says which it is, and nothing is wider than a phone."""
    for code in GAME.languages:
        frame = testing.open_game(page, base, lang=code)
        assert frame.evaluate("document.documentElement.lang") == code, code
        if shots:
            page.screenshot(path=os.path.join(shots, "%s.png" % code))
        page.set_viewport_size({"width": 390, "height": 800})
        assert testing.fits(frame), "%s: the game is wider than a phone" % code
        page.set_viewport_size({"width": 1100, "height": 900})


READY = "document.querySelectorAll('#text .w').length > 100 && !document.getElementById('play').disabled"


def check_reading(page, base):
    """Reading along: the words light up in order, Repeat sentence goes back, the keys work, and the
    panels hold the keyboard."""
    frame = testing.open_game(page, base)
    frame.wait_for_function(READY)
    words = frame.evaluate("document.querySelectorAll('#text .w').length")
    assert words > 500, "only %d words are narrated" % words
    # Every narrated word is a word on the page, in reading order, with its own time.
    ordered = frame.evaluate("""() => { var w = document.querySelectorAll('#text .w'), ok = true;
        for (var i = 0; i < w.length; i++) if (+w[i].getAttribute('data-i') !== i) ok = false; return ok; }""")
    assert ordered, "the words are out of order"
    frame.click("#play")
    frame.wait_for_function("document.querySelector('#text .w.on') && document.getElementById('elapsed').textContent === '0:03'",
                            timeout=15000)
    lit = frame.evaluate("+document.querySelector('#text .w.on').getAttribute('data-i')")
    assert lit > 3, "the highlight isn't following the reading (word %d after 3 seconds)" % lit
    assert frame.evaluate("document.querySelectorAll('#text .w.s').length") > 0, "no sentence is highlighted"
    frame.press("body", " ")
    frame.wait_for_function("document.getElementById('audio').paused")
    frame.press("body", "ArrowRight")
    frame.wait_for_function("document.getElementById('elapsed').textContent.indexOf('0:1') === 0")
    frame.click("#repeat")
    frame.wait_for_function("!document.getElementById('audio').paused")
    frame.click("#play")
    # Speed: down to 0.5× and no further.
    for _ in range(20):
        if frame.is_disabled("#slower"):
            break
        frame.click("#slower")
    assert frame.inner_text("#speedValue") == "0.5×", frame.inner_text("#speedValue")
    assert frame.is_disabled("#slower")
    testing.check_panel(page, lambda: frame.click("#wordsBtn"), "#wordsPanel", where=frame, opener="#wordsBtn")
    testing.check_keys_list(page, where=frame)


def check_text_size(page, base, shots):
    """The kit's Text size reaches the book's text (#12): at Largest, with Book text size at Extra large too, the
    text is bigger and the reader still fits a phone."""
    frame = testing.open_game(page, base)
    frame.wait_for_function(READY)
    size = "() => parseFloat(getComputedStyle(document.querySelector('#text')).fontSize)"
    normal = frame.evaluate(size)
    page.set_viewport_size({"width": 390, "height": 800})
    frame.evaluate("document.documentElement.style.fontSize = '137.5%'")
    largest = frame.evaluate(size)
    assert largest > normal * 1.3, "the kit's Text size doesn't reach the book (%s px, then %s px)" % (normal, largest)
    frame.evaluate("document.documentElement.style.setProperty('--zoom', 1.45)")
    assert testing.fits(frame), "at the largest text sizes, the reader is wider than a phone"
    # Every control in the player stays on screen (they wrap to another line rather than run off the edge).
    off = frame.evaluate("""() => [].filter.call(document.querySelectorAll('.player button'), function (b) {
        var r = b.getBoundingClientRect(); return r.width && r.right > document.documentElement.clientWidth + 1;
    }).map(function (b) { return b.id || b.className; })""")
    assert not off, "at the largest text sizes, these controls run off the screen: %s" % off
    # The player doesn't cover the end of the chapter: the page leaves room below it.
    room = frame.evaluate("""() => parseFloat(getComputedStyle(document.querySelector('.wrap')).paddingBottom)
        >= document.querySelector('.player').getBoundingClientRect().height""")
    assert room, "at the largest text sizes, the player covers the end of the text"
    if shots:
        page.screenshot(path=os.path.join(shots, "largest-text.png"))
    page.set_viewport_size({"width": 1100, "height": 900})


def check_site(browser, shots):
    """The website: it opens on the menu of books (with Download and the kit's footer), each book has its own
    page with the header's link back to the menu, and old links to the book (play/<book>/) still work."""
    import functools
    import shutil
    import tempfile
    import threading
    from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

    from edugame import pages

    book = GAME.packages()[0]["id"]
    work = tempfile.mkdtemp(prefix="talking-pages-site-")
    pages.build_pages(GAME, os.path.join(work, "site"), repo="togetherings-org/talking-pages")

    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=os.path.join(work, "site")))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:%d/" % server.server_address[1]
    try:
        for scheme in ("light", "dark"):
            page = browser.new_context(viewport={"width": 1000, "height": 900}, locale="en-US",
                                       color_scheme=scheme).new_page()
            page.goto(base)
            page.wait_for_url("**/en/")
            items = page.locator(".eg-menu-item")
            items.first.wait_for()
            assert items.count() == len(GAME.packages()), items.count()
            page.locator("[data-eg=get] h2:has-text('Download Talking Pages')").wait_for()
            assert page.locator("footer.eg-footer[data-eg=footer]").count() == 1
            if shots:
                page.screenshot(path=os.path.join(shots, "site-menu-%s.png" % scheme), full_page=True)
            items.first.click()
            page.wait_for_url("**/en/%s/" % book)
            page.wait_for_function(READY)
            assert page.locator(".eg-menu-link").inner_text().strip() == "Books"
            assert page.locator(".credits [data-eg=views]").count() == 1
            if shots:
                page.screenshot(path=os.path.join(shots, "site-book-%s.png" % scheme))
            page.locator(".eg-menu-link").click()
            page.wait_for_url("**/en/")
            page.close()
        # French: the menu and the link back say books
        page = browser.new_context(viewport={"width": 1000, "height": 900}, locale="fr-FR").new_page()
        page.goto(base + "fr/%s/" % book)
        page.wait_for_function(READY)
        assert page.locator(".eg-menu-link").inner_text().strip() == "Livres"
        page.close()
        # An old link to the book, from when the website had a front page
        phone = browser.new_context(viewport={"width": 390, "height": 800}, is_mobile=True, locale="en-US").new_page()
        phone.goto(base + "play/%s/" % book)
        phone.wait_for_url("**/en/%s/**" % book)
        phone.wait_for_function(READY)
        assert phone.evaluate("document.documentElement.scrollWidth") <= 390
        if shots:
            phone.screenshot(path=os.path.join(shots, "site-book-phone.png"))
        phone.close()
    finally:
        server.shutdown()
        shutil.rmtree(work, ignore_errors=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--screenshots", help="a folder for screenshots")
    args = parser.parse_args()
    if args.screenshots:
        os.makedirs(args.screenshots, exist_ok=True)
    server, base = testing.serve(ROOT)
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            context = browser.new_context(viewport={"width": 1100, "height": 900})
            errors = testing.watch(context)
            page = context.new_page()
            check_languages(page, base, args.screenshots)
            testing.play_steps(page, base, ROOT, shots=args.screenshots)
            check_reading(page, base)
            check_text_size(page, base, args.screenshots)
            check_site(browser, args.screenshots)
            browser.close()
    finally:
        server.shutdown()
    if errors:
        sys.exit("Problems in the browser:\n  " + "\n  ".join(errors))
    print("%s: the browser test passed." % GAME.title)


if __name__ == "__main__":
    main()
