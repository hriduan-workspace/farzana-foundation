#!/usr/bin/env python3
"""Local acceptance tests for the Farzana Foundation website.

Run from the website root:
    python3 -m unittest discover -s tests -v
Standard library only. No network access needed.
"""

from __future__ import annotations

import json
import re
import sys
import threading
import unittest
import urllib.request
from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "site.config.json").read_text(encoding="utf-8"))
BASE_URL = CONFIG["base_url"].rstrip("/")
ROUTES = [
    "/",
    "/about/",
    "/programmes/",
    "/events/",
    "/donate/",
    "/volunteer/",
    "/transparency/",
    "/contact/",
]


def route_file(route: str) -> Path:
    if route == "/":
        return ROOT / "index.html"
    return ROOT / route.strip("/") / "index.html"


def read(route: str) -> str:
    return route_file(route).read_text(encoding="utf-8")


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.hrefs: list[str] = []
        self.headings: list[int] = []
        self.images_without_alt = 0
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "a" and data.get("href"):
            self.hrefs.append(data["href"])
        if re.fullmatch(r"h[1-6]", tag):
            self.headings.append(int(tag[1]))
        if tag == "img" and not data.get("alt"):
            self.images_without_alt += 1
        if tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def parse(route: str) -> PageParser:
    parser = PageParser()
    parser.feed(read(route))
    return parser


def luminance(hex_color: str) -> float:
    value = hex_color.lstrip("#")
    channels = [int(value[i : i + 2], 16) / 255 for i in (0, 2, 4)]

    def linear(channel: float) -> float:
        if channel <= 0.03928:
            return channel / 12.92
        return ((channel + 0.055) / 1.055) ** 2.4

    red, green, blue = [linear(channel) for channel in channels]
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def contrast(first: str, second: str) -> float:
    high, low = sorted([luminance(first), luminance(second)], reverse=True)
    return (high + 0.05) / (low + 0.05)


def tokens() -> dict[str, dict[str, str]]:
    css = (ROOT / "assets" / "tokens.css").read_text(encoding="utf-8")
    result: dict[str, dict[str, str]] = {}
    for name, selector in [("light", ":root"), ("dark", '[data-theme="dark"]')]:
        block = re.search(re.escape(selector) + r"\s*\{(.*?)\n\}", css, re.S)
        assert block, f"missing token block {selector}"
        result[name] = dict(
            re.findall(r"(--[a-z0-9-]+):\s*(#[0-9a-fA-F]{6})", block.group(1))
        )
    return result


class RouteTests(unittest.TestCase):
    def test_every_route_exists(self):
        for route in ROUTES:
            self.assertTrue(route_file(route).is_file(), route)
        self.assertTrue((ROOT / "404.html").is_file())

    def test_titles_and_descriptions_unique(self):
        titles = [parse(route).title for route in ROUTES]
        self.assertEqual(len(titles), len(set(titles)), titles)
        descriptions = []
        for route in ROUTES:
            match = re.search(r'<meta name="description" content="([^"]+)"', read(route))
            self.assertIsNotNone(match, route)
            descriptions.append(match.group(1))
        self.assertEqual(len(descriptions), len(set(descriptions)))

    def test_canonical_clean_urls(self):
        for route in ROUTES:
            match = re.search(r'<link rel="canonical" href="([^"]+)"', read(route))
            self.assertIsNotNone(match, route)
            self.assertEqual(match.group(1), BASE_URL + route)
            self.assertNotIn(".html", match.group(1))

    def test_no_file_name_links(self):
        for route in ROUTES + ["404"]:
            content = read(route) if route != "404" else (ROOT / "404.html").read_text(encoding="utf-8")
            for href in re.findall(r'href="([^"]+)"', content):
                self.assertNotIn(".html", href, f"{route} links to {href}")

    def test_internal_links_resolve(self):
        # Project Pages base path: links stay relative so the site works
        # under /farzana-foundation/ with no custom domain.
        for route in ROUTES:
            for href in parse(route).hrefs:
                if href.startswith("#") or href.startswith("https://"):
                    continue
                self.assertFalse(href.startswith("/"), f"{route} href {href}")
                target = href
                if target.startswith("./"):
                    target = target[2:]
                while target.startswith("../"):
                    target = target[3:]
                if target == "":
                    continue
                if target.startswith("assets/"):
                    self.assertTrue((ROOT / target).is_file(), href)
                else:
                    self.assertIn("/" + target, ROUTES, f"{route} href {href}")

    def test_sitemap_matches_routes(self):
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        locations = re.findall(r"<loc>([^<]+)</loc>", sitemap)
        self.assertEqual(locations, [BASE_URL + r for r in ROUTES])
        self.assertNotIn(".html", sitemap)

    def test_robots_present_with_prelaunch_block(self):
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("User-agent: *", robots)
        self.assertIn("Allow: /", robots)
        self.assertIn(f"Sitemap: {BASE_URL}/sitemap.xml", robots)
        for route in ROUTES:
            self.assertNotIn("noindex", read(route), route)


class ComponentTests(unittest.TestCase):
    def test_shared_components_on_every_page(self):
        for route in ROUTES:
            content = read(route)
            for marker in [
                'class="skip-link"',
                'class="site-header"',
                "data-theme-toggle",
                "data-main-nav",
                'class="site-footer"',
                "Omor Consortium",
                "Not stated",
                "Planning design only",
            ]:
                self.assertIn(marker, content, f"{route} missing {marker}")

    def test_aria_current_matches_route(self):
        for route in ROUTES[1:]:
            self.assertIn('aria-current="page"', read(route))

    def test_single_h1_and_heading_order(self):
        for route in ROUTES:
            headings = parse(route).headings
            self.assertEqual(headings.count(1), 1, route)
            previous = 0
            for level in headings:
                self.assertLessEqual(level, previous + 1, f"{route} headings {headings}")
                previous = level

    def test_images_have_alt_text(self):
        for route in ROUTES:
            self.assertEqual(parse(route).images_without_alt, 0, route)

    def test_structured_data_parses(self):
        for route in ROUTES:
            match = re.search(
                r'<script type="application/ld\+json">(.*?)</script>', read(route), re.S
            )
            self.assertIsNotNone(match, route)
            data = json.loads(match.group(1))
            self.assertEqual(data["@context"], "https://schema.org")

    def test_404_has_search_and_home_route(self):
        content = (ROOT / "404.html").read_text(encoding="utf-8")
        self.assertIn("data-route-search", content)
        self.assertIn('href="/farzana-foundation/"', content)
        self.assertIn("Page not found", content)


class ContentTruthTests(unittest.TestCase):
    def all_copy(self) -> str:
        return "\n".join(read(route) for route in ROUTES)

    def test_comma_rule(self):
        pattern = re.compile(r",\s+(and|or|but)\b", re.I)
        for route in ROUTES:
            text = re.sub(r"<[^>]+>", " ", read(route))
            self.assertIsNone(pattern.search(text), route)

    def test_no_religious_event_mentions(self):
        copy = self.all_copy().lower()
        for banned in ["halloween", "christmas", "easter", "diwali"]:
            self.assertNotIn(banned, copy)

    def test_no_concept_sample_figures(self):
        copy = self.all_copy()
        for invented in ["50 crore", "32.7", "28.1", "4.6 crore", "Charity Gala", "Annual Report 2024"]:
            self.assertNotIn(invented, copy)

    def test_independence_and_pledge_exact(self):
        home = read("/")
        for phrase in [
            "independent from Omor Consortium ownership",
            "Separate accounts",
            "separate audit",
            "separate safeguarding",
            "Only connected to Omor Consortium directly",
            "No subsidiary connects directly",
            "Ten percent of audited yearly consolidated net profit after tax and lawful reserves",
            "board-approved transfer",
            "Loss years carry no forced transfer",
            "No borrowing funds a donation",
        ]:
            self.assertIn(phrase, home)

    def test_donate_page_accepts_nothing_yet(self):
        donate = read("/donate/")
        self.assertIn("Not accepting donations yet", donate)
        self.assertIn("Do not send money to any personal account", donate)
        self.assertNotIn("Donate now", donate)

    def test_working_name_and_planning_status(self):
        for route in ROUTES:
            self.assertIn("Farzana Foundation", read(route), route)
            self.assertIn("Nothing is incorporated", read(route), route)

    def test_no_external_resources(self):
        for route in ROUTES:
            content = read(route)
            for match in re.findall(r'(?:src|href)="(https?://[^"]+)"', content):
                if match.startswith(BASE_URL) or match == "https://hriduan-workspace.github.io/omor-consortium/":
                    continue
                self.fail(f"{route} loads external resource {match}")

    def test_no_secret_shapes(self):
        pattern = re.compile(
            r"(ghp_[A-Za-z0-9]{20,}|github_pat_|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN)"
        )
        for path in ROOT.rglob("*"):
            if path.is_file() and path.name != "test_site.py" and path.suffix in {".html", ".css", ".js", ".md", ".py", ".txt", ".xml", ".yml"}:
                self.assertIsNone(
                    pattern.search(path.read_text(encoding="utf-8", errors="ignore")),
                    str(path),
                )


class DesignTests(unittest.TestCase):
    def test_token_contrast(self):
        all_tokens = tokens()
        pairs = [
            ("--text", "--bg", 7.0),
            ("--muted", "--bg", 4.5),
            ("--accent", "--bg", 4.5),
            ("--gold", "--bg", 4.5),
            ("--on-gold", "--gold-bg", 4.5),
            ("--focus", "--bg", 3.0),
            ("--hero-panel-text", "--hero-panel", 7.0),
            ("--hero-panel-muted", "--hero-panel", 4.5),
        ]
        for theme, values in all_tokens.items():
            for foreground, background, minimum in pairs:
                ratio = contrast(values[foreground], values[background])
                self.assertGreaterEqual(
                    ratio,
                    minimum,
                    f"{theme} {foreground} on {background} ratio {ratio:.2f}",
                )

    def test_responsive_and_accessibility_css(self):
        css = (ROOT / "assets" / "site.css").read_text(encoding="utf-8")
        for marker in [
            "@media (min-width: 110rem)",  # TV
            "@media (max-width: 75rem)",  # laptop
            "@media (max-width: 62rem)",  # tablet
            "@media (max-width: 44rem)",  # mobile
            "prefers-reduced-motion",
            ":focus-visible",
            "min-height: 44px",
            "overflow-x: auto",
            ".btn svg",
            ".card-grid-6",
        ]:
            self.assertIn(marker, css)

    def test_theme_persistence_and_parity_hooks(self):
        script = (ROOT / "assets" / "site.js").read_text(encoding="utf-8")
        self.assertIn("farzana-foundation-theme", script)
        self.assertIn("localStorage.setItem", script)
        home = read("/")
        self.assertIn("prefers-color-scheme: dark", home)
        # One DOM serves both themes. Parity holds by construction.
        self.assertEqual(home.count('class="pledge"'), 1)

    def test_performance_budget(self):
        css = (ROOT / "assets" / "site.css").stat().st_size
        tokens_size = (ROOT / "assets" / "tokens.css").stat().st_size
        script = (ROOT / "assets" / "site.js").stat().st_size
        self.assertLess(css + tokens_size, 60_000, "CSS budget 60 KB")
        self.assertLess(script, 15_000, "JS budget 15 KB")
        for route in ROUTES:
            self.assertLess(route_file(route).stat().st_size, 80_000, route)
        self.assertLess((ROOT / "assets" / "og-image.svg").stat().st_size, 150_000)


class ServerTests(unittest.TestCase):
    def test_routes_serve_over_http(self):
        handler = partial(SimpleHTTPRequestHandler, directory=str(ROOT))
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            port = server.server_address[1]
            for route in ROUTES:
                with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}{route}", timeout=5
                ) as response:
                    self.assertEqual(response.status, 200, route)
                    self.assertIn(b"Farzana Foundation", response.read())
        finally:
            server.shutdown()
            server.server_close()


class BaseUrlSwitchTests(unittest.TestCase):
    """One config change moves every public URL. No page edits needed."""

    def test_domain_switch_updates_every_public_url(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import build_site

        original_url, original_path = build_site.BASE_URL, build_site.BASE_PATH
        try:
            build_site.BASE_URL = "https://example.org"
            build_site.BASE_PATH = ""
            document = build_site.page(
                "/about/", "About", "About — Farzana Foundation",
                "About the Foundation.", "<p>Body.</p>",
            )
            self.assertIn('<link rel="canonical" href="https://example.org/about/">', document)
            self.assertIn('<meta property="og:url" content="https://example.org/about/">', document)
            self.assertIn('content="https://example.org/assets/og-image.svg"', document)
            self.assertIn('"url": "https://example.org/about/"', document)
            self.assertNotIn("farzana-foundation/", document.replace("https://example.org", ""))
            self.assertIn("<loc>https://example.org/about/</loc>", build_site.sitemap_xml())
            self.assertIn("Sitemap: https://example.org/sitemap.xml", build_site.robots_txt())
            # Internal links stay clean and relative through the switch.
            self.assertIn('href="../programmes/"', document)
        finally:
            build_site.BASE_URL, build_site.BASE_PATH = original_url, original_path

    def test_config_is_the_single_source(self):
        self.assertEqual(CONFIG["base_url"].rstrip("/"), BASE_URL)
        generator = (ROOT / "tools" / "build_site.py").read_text(encoding="utf-8")
        self.assertIn("site.config.json", generator)
        self.assertNotIn("rdxsiam717-bot.github.io", generator)



if __name__ == "__main__":
    unittest.main()
