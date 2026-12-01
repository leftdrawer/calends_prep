"""System brightness: no toggle, both palettes follow the device, stored choice is cleared.
No screenshots or live API requests. Run: python3 tests/theme_toggle_test.py
"""
import functools
import os
import shutil
import unittest
from http.server import ThreadingHTTPServer
from threading import Thread

from playwright.sync_api import sync_playwright, expect
from browser_test import ROOT, QuietHandler, Fixture, parse_rgb


LIGHT = (240, 240, 247)
DARK = (16, 16, 24)


class SystemThemeRegression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(ROOT)))
        Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.server.server_port}/"
        cls.pw = sync_playwright().start()
        exe = os.environ.get("CALENDS_CHROMIUM") or shutil.which("chromium")
        cls.browser = cls.pw.chromium.launch(headless=True, **({"executable_path": exe} if exe else {}))

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        self.contexts = []
        self.errors = []
        self.fixtures = []

    def tearDown(self):
        for ctx in self.contexts:
            ctx.close()
        self.assertEqual(self.errors, [], "Unexpected JavaScript errors")
        for fixture in self.fixtures:
            self.assertEqual(fixture.writes, [], "Theme changes must not write preparation records")
            self.assertEqual(fixture.auth_requests, [])
            self.assertEqual(fixture.unexpected, [])

    def open(self, width=1440, height=1000, color_scheme="light", stored_theme=None, path=""):
        ctx = self.browser.new_context(
            viewport={"width": width, "height": height},
            color_scheme=color_scheme,
            reduced_motion="reduce",
            timezone_id="Asia/Seoul",
        )
        self.contexts.append(ctx)
        fixture = Fixture()
        self.fixtures.append(fixture)
        ctx.route("**/*", fixture.route)
        if stored_theme:
            ctx.add_init_script("localStorage.setItem('sangbogi:theme', " + repr(stored_theme) + ")")
        page = ctx.new_page()
        page.on("pageerror", lambda error: self.errors.append(str(error)))
        page.goto(self.url + path, wait_until="domcontentloaded")
        return page

    def login(self, page):
        page.locator('button[data-name="은호당"]').click()
        page.locator("#familycode").fill("102938")
        expect(page.locator("#app")).to_be_visible()
        expect(page.locator("#mename")).to_have_text("은호당")

    def assert_no_toggle(self, page):
        for selector in (".theme-toggle", ".theme-slot", ".duskdot-frame", "iframe[data-theme-frame]", ".theme-slot-lab"):
            expect(page.locator(selector)).to_have_count(0)
        self.assertEqual(page.get_by_text("밝기", exact=True).count(), 0)
        self.assertNotIn("theme-toggle.js", page.content())
        self.assertFalse(page.evaluate("document.documentElement.hasAttribute('data-theme')"))
        self.assertIsNone(page.evaluate("localStorage.getItem('sangbogi:theme')"))

    def colors(self, page):
        measured = page.evaluate("""() => {
          const body = getComputedStyle(document.body);
          const mark = document.querySelector('.sign-image, .brand-image');
          return {bg: body.backgroundColor, filter: mark ? getComputedStyle(mark).filter : ''};
        }""")
        return parse_rgb(measured["bg"]), measured["filter"]

    def header_metrics(self, page):
        return page.evaluate("""() => {
          const top = document.querySelector('#app .top');
          const style = getComputedStyle(top);
          const box = top.getBoundingClientRect();
          const brand = document.querySelector('.brand-home').getBoundingClientRect();
          const pill = document.querySelector('#changeme').getBoundingClientRect();
          const visible = [...top.children].filter(el => {
            const child = el.getBoundingClientRect();
            return child.width > 1 && child.height > 1;
          }).map(el => el.id || el.className);
          return {
            height: box.height,
            brandLeft: brand.left,
            brandRight: brand.right,
            pillLeft: pill.left,
            pillRight: pill.right,
            contentLeft: box.left + parseFloat(style.paddingLeft),
            contentRight: box.right - parseFloat(style.paddingRight),
            sameRow: brand.top < pill.bottom && pill.top < brand.bottom,
            visible,
            overflow: Math.max(document.documentElement.scrollWidth, document.body.scrollWidth) - innerWidth,
          };
        }""")

    def test_toggle_markup_and_script_are_gone(self):
        self.assertFalse((ROOT / "theme-toggle.js").exists())
        index = (ROOT / "index.html").read_text(encoding="utf-8")
        jibang = (ROOT / "jibang.html").read_text(encoding="utf-8")
        styles = (ROOT / "styles.css").read_text(encoding="utf-8")
        for source in (index, jibang, styles):
            self.assertNotIn("theme-toggle", source)
            self.assertNotIn("theme-slot", source)
            self.assertNotIn("밝기", source)
            self.assertNotIn("duskdot-frame", source)
        page = self.open(stored_theme="dark")
        expect(page.locator("#gate")).to_be_visible()
        self.assert_no_toggle(page)
        self.login(page)
        self.assert_no_toggle(page)
        viewer = self.open(path="jibang.html", stored_theme="light")
        expect(viewer.locator("#jibang")).to_be_visible()
        self.assert_no_toggle(viewer)

    def test_stored_choice_cannot_lock_the_palette(self):
        for scheme, stored, expected in (("light", "dark", LIGHT), ("dark", "light", DARK)):
            with self.subTest(scheme=scheme, stored=stored):
                page = self.open(color_scheme=scheme, stored_theme=stored)
                expect(page.locator("#gate")).to_be_visible()
                bg, mark_filter = self.colors(page)
                self.assertEqual(bg, expected)
                self.assertIsNone(page.evaluate("localStorage.getItem('sangbogi:theme')"))
                self.assertFalse(page.evaluate("document.documentElement.hasAttribute('data-theme')"))
                if scheme == "dark":
                    self.assertIn("invert", mark_filter)
                else:
                    self.assertEqual(mark_filter, "none")
                page.evaluate("localStorage.setItem('sangbogi:theme', " + repr(stored) + ")")
                page.wait_for_timeout(50)
                bg_after, _ = self.colors(page)
                self.assertEqual(bg_after, expected)
                page.reload(wait_until="domcontentloaded")
                expect(page.locator("#gate")).to_be_visible()
                self.assertIsNone(page.evaluate("localStorage.getItem('sangbogi:theme')"))
                bg_reloaded, _ = self.colors(page)
                self.assertEqual(bg_reloaded, expected)

    def test_header_follows_device_without_a_gap(self):
        for width in (1440, 390, 320):
            page = self.open(width=width, height=900, color_scheme="light", stored_theme="dark")
            self.login(page)
            light_bg, light_filter = self.colors(page)
            self.assertEqual(light_bg, LIGHT)
            self.assertEqual(light_filter, "none")
            metrics = self.header_metrics(page)
            self.assert_header_closed(metrics)
            manifest = self.manifest_color(page)
            self.assertEqual(manifest, "#f0f0f7")

            page.emulate_media(color_scheme="dark")
            page.wait_for_function("matchMedia('(prefers-color-scheme: dark)').matches")
            dark_bg, dark_filter = self.colors(page)
            self.assertEqual(dark_bg, DARK)
            self.assertIn("invert", dark_filter)
            self.assertFalse(page.evaluate("document.documentElement.hasAttribute('data-theme')"))
            self.assertEqual(self.manifest_color(page), "#101018")
            self.assert_header_closed(self.header_metrics(page))
            self.assertEqual(page.evaluate("localStorage.getItem('sangbogi:theme')"), None)

    def manifest_color(self, page):
        return page.evaluate("""async () => {
          const link = document.querySelector('link[rel="manifest"]');
          const data = JSON.parse(await (await fetch(link.href)).text());
          return data.theme_color;
        }""")

    def assert_header_closed(self, metrics):
        self.assertLess(metrics["height"], 120, metrics)
        self.assertTrue(metrics["sameRow"], metrics)
        self.assertLessEqual(metrics["overflow"], 1, metrics)
        self.assertAlmostEqual(metrics["brandLeft"], metrics["contentLeft"], delta=2)
        self.assertAlmostEqual(metrics["pillRight"], metrics["contentRight"], delta=2)
        self.assertLess(metrics["brandRight"], metrics["pillLeft"])
        self.assertEqual(metrics["visible"], ["brand-home", "changeme"])

    def test_jibang_controls_follow_the_device(self):
        for scheme, expected in (("light", (255, 255, 255)), ("dark", (37, 37, 42))):
            with self.subTest(scheme=scheme):
                page = self.open(path="jibang.html", color_scheme=scheme, stored_theme="dark" if scheme == "light" else "light")
                expect(page.locator("#controls")).to_be_visible()
                self.assertIsNone(page.evaluate("localStorage.getItem('sangbogi:theme')"))
                self.assertFalse(page.evaluate("document.documentElement.hasAttribute('data-theme')"))
                paper = parse_rgb(page.evaluate("getComputedStyle(document.body).backgroundColor"))
                panel = parse_rgb(page.evaluate("getComputedStyle(document.querySelector('#controls')).backgroundColor"))
                self.assertEqual(paper, (238, 229, 209))
                self.assertEqual(panel, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
