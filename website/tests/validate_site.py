#!/usr/bin/env python3
"""Dependency-free checks for the Commonplace static website."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE_PATH = "/commonplace/"
REQUIRED_ROUTES = (
    "index.html",
    "discover/index.html",
    "learn/index.html",
    "contribute/index.html",
    "about/index.html",
)
LEGACY_PAGES = (
    "discover.html",
    "learn.html",
    "contribute.html",
    "about.html",
)


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.duplicates = set()
        self.references = []
        self.h1_count = 0

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "h1":
            self.h1_count += 1
        element_id = attributes.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicates.add(element_id)
            self.ids.add(element_id)

        for attribute in ("href", "src"):
            value = attributes.get(attribute)
            if value:
                self.references.append((tag, attribute, value))


def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    return False


def validate_homepage():
    homepage = (ROOT / "index.html").read_text(encoding="utf-8")
    ok = True
    ledger_start = homepage.find('<ol class="ledger-list"')
    ledger_end = homepage.find("</ol>", ledger_start)
    if ledger_start < 0 or ledger_end < 0:
        return fail("Homepage is missing the published ledger.")
    ledger = homepage[ledger_start:ledger_end]

    if ledger.count('class="ledger-entry"') != 3:
        ok = fail("Homepage must contain exactly three published ledger entries.") and ok

    for field in ("Category", "Origin", "Review status", "Source record", "What remains unknown"):
        if ledger.count(f"<dt>{field}</dt>") != 3:
            ok = fail(f"Each homepage entry must include exactly one {field!r} field.") and ok

    required_content = (
        "3 published entries · 16 topics mapped · Public reading · No account required",
        "Model Context Protocol (MCP) Specification",
        "Strict TypeScript",
        "Structured System Prompt Skeleton",
        "Source verified",
        "Source checked",
        "Editorial review",
        "Traceable",
        "Provenance",
        "Scoped",
        "Honest",
        "How to read an entry",
        'href="/commonplace/discover/mcp-specification/"',
        'href="/commonplace/discover/typescript-config-baseline/"',
        'href="/commonplace/discover/structured-system-prompt/"',
        'id="ways-through"',
    )
    for content in required_content:
        if content not in homepage:
            ok = fail(f"Homepage is missing required ledger or editorial content: {content}") and ok

    if '<details class="entry-guide-details">' not in homepage:
        ok = fail("Homepage entry guide must be collapsed by default using details.") and ok
    if '<figure class="hero-figure entry-preview">' in homepage:
        ok = fail("The old standalone entry anatomy figure should be replaced by the drawer.") and ok
    return ok


def validate_reference_pages():
    entries = (
        "discover/mcp-specification/index.html",
        "discover/typescript-config-baseline/index.html",
        "discover/structured-system-prompt/index.html",
        "discover/mcp-typescript-sdk/index.html",
        "discover/anthropic-prompting-guide/index.html",
        "discover/zod-schema-validation/index.html",
        "discover/json-schema-2020-12/index.html",
        "discover/deterministic-tool-schemas/index.html",
    )
    guides = (
        "learn/mcp-fundamentals/index.html",
        "learn/mcp-transports/index.html",
        "learn/deterministic-tool-schemas/index.html",
    )
    ok = True

    for route in entries:
        page = ROOT / route
        if not page.is_file():
            ok = fail(f"Reference entry is missing: {route}") and ok
            continue
        source = page.read_text(encoding="utf-8")
        for marker in ('<main id="main">', 'rel="canonical"', 'Last checked', 'What remains unknown', 'data-copy='):
            if marker not in source:
                ok = fail(f"{route} is missing required entry content: {marker}") and ok
        for marker in ("Origin", "Review status", "Source record"):
            if marker not in source:
                ok = fail(f"{route} is missing metadata field: {marker}") and ok

    for route in guides:
        page = ROOT / route
        if not page.is_file():
            ok = fail(f"Reading Room guide is missing: {route}") and ok
            continue
        source = page.read_text(encoding="utf-8")
        for marker in ('<main id="main">', 'rel="canonical"', 'Last verified: 26 Dec 2026', 'class="guide-toc"', 'id="sources"'):
            if marker not in source:
                ok = fail(f"{route} is missing required reading layout: {marker}") and ok

    homepage = (ROOT / "index.html").read_text(encoding="utf-8")
    for marker in ('action="/commonplace/discover/"', 'method="get"', 'name="q"', 'name="q" type="search"'):
        if marker not in homepage:
            ok = fail(f"Homepage search does not route to the Index: {marker}") and ok

    index = (ROOT / "discover/index.html").read_text(encoding="utf-8")
    for marker in ('data-resource-filters', 'data-index-search', 'data-filter="category"', 'data-filter="origin"', 'data-resource-card', 'data-filter-reset'):
        if marker not in index:
            ok = fail(f"Index is missing interactive search/filter behaviour: {marker}") and ok
    if index.count('data-resource-card') != 8:
        ok = fail("Index must contain exactly eight published reference entries.") and ok
    for category in ("mcp-servers", "prompts", "developer-tools", "architecture"):
        if f'data-value="{category}"' not in index:
            ok = fail(f"Index is missing category filter {category!r}.") and ok
    for anchor_id in ("mcp", "prompts", "tools", "skills", "rules"):
        if ('id="' + anchor_id + '"') not in index:
            ok = fail(f"Index is missing the preserved topic anchor #{anchor_id}.") and ok
    if "No resources published yet." in index:
        ok = fail("Index still displays the stale empty state despite published entries.") and ok

    learn = (ROOT / "learn/index.html").read_text(encoding="utf-8")
    for slug in ("mcp-fundamentals", "mcp-transports", "deterministic-tool-schemas"):
        if f"/commonplace/learn/{slug}/" not in learn:
            ok = fail(f"Reading Room does not link to guide {slug!r}.") and ok
    for shelf in ("start-here", "developer-fundamentals", "seo-website-growth", "geo-ai-search-visibility", "ui-ux-accessibility", "testing-qa", "deployment-infrastructure", "legal-awareness"):
        if '<a id="' + shelf + '" href="#' + shelf + '"' in learn:
            ok = fail(f"Reading Room shelf {shelf!r} must not link to itself.") and ok
    if learn.count("No guide published yet") != 8:
        ok = fail("Unpublished Reading Room shelves must be clearly identified.") and ok
    return ok


def validate_seo_pages(pages, parsed):
    """Check crawl metadata, heading hierarchy, and the canonical sitemap."""
    ok = True
    titles = set()
    canonicals = set()
    base = "https://vruntime-labs.github.io/commonplace/"

    for page in pages:
        html = page.read_text(encoding="utf-8")
        relative = page.relative_to(ROOT).as_posix()
        title = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
        description = re.search(
            r'<meta\\s+name="description"\\s+content="([^"]*)"',
            html,
            re.IGNORECASE,
        )
        canonical = re.search(
            r'<link\\s+rel="canonical"\\s+href="([^"]*)"',
            html,
            re.IGNORECASE,
        )
        if not title or not title.group(1).strip():
            ok = fail(f"{relative} is missing a unique page title.") and ok
        else:
            value = title.group(1).strip()
            if value in titles:
                ok = fail(f"Duplicate page title: {value!r}.") and ok
            titles.add(value)

        if not description:
            ok = fail(f"{relative} is missing a meta description.") and ok
        else:
            value = description.group(1).strip()
            if not 70 <= len(value) <= 160:
                ok = fail(f"{relative} meta description length is {len(value)}; expected 70–160 characters.") and ok

        if not canonical:
            ok = fail(f"{relative} is missing a canonical URL.") and ok
        else:
            value = canonical.group(1).strip()
            route = relative[:-10] if relative.endswith("index.html") else relative
            expected = base + route
            if value != expected:
                ok = fail(f"{relative} canonical URL should be {expected!r}, not {value!r}.") and ok
            if value in canonicals:
                ok = fail(f"Duplicate canonical URL: {value!r}.") and ok
            canonicals.add(value)

        parser = parsed.get(page)
        if parser and parser.h1_count != 1:
            ok = fail(f"{relative} must contain exactly one h1; found {parser.h1_count}.") and ok

    sitemap = ROOT / "sitemap.xml"
    if not sitemap.is_file():
        return fail("Missing website/sitemap.xml.") and ok
    try:
        root = ET.parse(sitemap).getroot()
        namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        listed = {
            node.text.strip()
            for node in root.findall("sm:url/sm:loc", namespace)
            if node.text and node.text.strip()
        }
        if listed != canonicals:
            missing = sorted(canonicals - listed)
            extra = sorted(listed - canonicals)
            ok = fail(f"Sitemap and canonical URLs differ; missing={missing}, extra={extra}.") and ok
    except (ET.ParseError, OSError) as error:
        ok = fail(f"Could not parse website/sitemap.xml: {error}") and ok

    security = (ROOT.parent / "SECURITY.md").read_text(encoding="utf-8").lower()
    contributing = (ROOT.parent / "CONTRIBUTING.md").read_text(encoding="utf-8").lower()
    for marker in ("untrusted data", "instructions embedded", "does not execute submitted prompts"):
        if marker not in security:
            ok = fail(f"SECURITY.md is missing the current security boundary: {marker!r}.") and ok
    for marker in ("treat every submission and external source as untrusted data", "must not override maintainer instructions"):
        if marker not in contributing:
            ok = fail(f"CONTRIBUTING.md is missing the untrusted-content rule: {marker!r}.") and ok
    return ok


def main():
    ok = True
    pages = sorted(ROOT.rglob("*.html"))
    if not pages:
        return 1 if fail("No HTML pages found under website/.") else 0

    parsed = {}
    for page in pages:
        parser = PageParser()
        try:
            parser.feed(page.read_text(encoding="utf-8"))
            parser.close()
        except (OSError, UnicodeError, ValueError) as error:
            ok = fail(f"Could not parse {page.relative_to(ROOT)}: {error}") and ok
            continue
        parsed[page] = parser
        for duplicate in sorted(parser.duplicates):
            ok = fail(f"{page.relative_to(ROOT)} has duplicate id={duplicate!r}.") and ok

    for route in REQUIRED_ROUTES:
        if not (ROOT / route).is_file():
            ok = fail(f"Required route is missing: {route}") and ok

    for legacy in LEGACY_PAGES:
        if (ROOT / legacy).exists():
            ok = fail(f"Legacy flat page still exists: {legacy}") and ok

    ok = validate_homepage() and ok
    ok = validate_reference_pages() and ok
    ok = validate_seo_pages(pages, parsed) and ok

    for page, parser in parsed.items():
        for tag, attribute, reference in parser.references:
            parts = urlsplit(reference)
            if parts.scheme or parts.netloc:
                continue

            raw_path = unquote(parts.path)
            if raw_path.startswith("/"):
                if raw_path == "/commonplace":
                    target = ROOT / "index.html"
                elif raw_path.startswith(BASE_PATH):
                    relative = raw_path[len(BASE_PATH):]
                    target = ROOT / (relative or "index.html")
                else:
                    ok = fail(
                        f"{page.relative_to(ROOT)} has root URL outside "
                        f"{BASE_PATH}: {reference}"
                    ) and ok
                    continue
            elif raw_path:
                target = page.parent / raw_path
            else:
                target = page

            target = target.resolve()
            if not target.is_relative_to(ROOT.resolve()):
                ok = fail(f"{page.relative_to(ROOT)} escapes website/: {reference}") and ok
                continue

            if target.is_dir():
                target = target / "index.html"
            elif not target.suffix and not target.is_file():
                target = target / "index.html"

            if not target.is_file():
                ok = fail(
                    f"{page.relative_to(ROOT)} has missing {attribute} "
                    f"target ({tag}): {reference}"
                ) and ok
                continue

            fragment = unquote(parts.fragment)
            if fragment and target.suffix.lower() == ".html":
                target_parser = parsed.get(target)
                if target_parser is None:
                    target_parser = PageParser()
                    try:
                        target_parser.feed(target.read_text(encoding="utf-8"))
                        target_parser.close()
                    except (OSError, UnicodeError, ValueError) as error:
                        ok = fail(f"Could not inspect {target}: {error}") and ok
                        continue
                if fragment not in target_parser.ids:
                    ok = fail(
                        f"{page.relative_to(ROOT)} links to missing fragment "
                        f"#{fragment} in {target.relative_to(ROOT)}"
                    ) and ok

    if ok:
        print(
            f"PASS: checked {len(parsed)} HTML pages, required clean routes, "
            "unique IDs, local href/src targets, fragments, SEO metadata, sitemap, and security policy."
        )
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
