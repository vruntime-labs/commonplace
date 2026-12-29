#!/usr/bin/env python3
"""Dependency-free checks for the Commonplace static website."""

from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE_PATH = "/commonplace/"
REQUIRED_ROUTES = (
    "index.html",
    "discover/index.html",
    "learn/index.html",
    "contribute/index.html",
    "about/index.html",
    "glossary/index.html",
    "open-source/index.html",
    "workflows/index.html",
    "apis/index.html",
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
        "Notes on layout, type, and CSS for people who build sites.",
        "Fluid type with clamp()",
        "Intrinsic auto-fit card grid",
        "Two-tier CSS variable tokens",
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




def validate_knowledge_directories():
    """Ensure the four new directories are real, sourced and discoverable."""
    expected = {
        "glossary/index.html": ("Technical Glossary", "JSON Schema", "Webhook", "Reference ↗"),
        "open-source/index.html": ("Open-source Projects", "Astro", "TypeScript", "Not independently checked in this release"),
        "workflows/index.html": ("Workflows &amp; Automations", "Pull request validation", "Webhook-driven automation", "approval"),
        "apis/index.html": ("APIs &amp; Integrations", "REST", "GraphQL", "OAuth 2.0"),
    }
    ok = True
    for route, markers in expected.items():
        path = ROOT / route
        if not path.is_file():
            ok = fail(f"Knowledge directory is missing: {route}") and ok
            continue
        source = path.read_text(encoding="utf-8")
        for marker in ('<main id="main">', 'rel="canonical"', 'Last reviewed: 29 Dec 2026', 'How this directory is maintained'):
            if marker not in source:
                ok = fail(f"{route} is missing directory metadata or editorial method: {marker}") and ok
        for marker in markers:
            if marker not in source:
                ok = fail(f"{route} is missing expected directory content: {marker}") and ok

    index = (ROOT / "discover/index.html").read_text(encoding="utf-8")
    for href in (
        '/commonplace/glossary/',
        '/commonplace/open-source/',
        '/commonplace/workflows/',
        '/commonplace/apis/',
    ):
        if href not in index:
            ok = fail(f"Index does not link to knowledge directory: {href}") and ok
    return ok


def relative_luminance(hex_color):
    values = [int(hex_color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [
        value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
        for value in values
    ]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast_ratio(foreground, background):
    lighter, darker = sorted(
        (relative_luminance(foreground), relative_luminance(background)),
        reverse=True,
    )
    return (lighter + 0.05) / (darker + 0.05)


def validate_theme_contrast():
    """Check the approved semantic palette in light and dark themes."""
    pairs = {
        "light body text on warm paper": ("#252B35", "#F7F0DF", 4.5),
        "light card text on raised surface": ("#252B35", "#FFFDF7", 4.5),
        "light muted card text on raised surface": ("#46515F", "#FFFDF7", 4.5),
        "light muted text on warm paper": ("#5D6673", "#F7F0DF", 4.5),
        "light cobalt link on warm paper": ("#1749B8", "#F7F0DF", 4.5),
        "white text on cobalt": ("#FFFFFF", "#1749B8", 4.5),
        "navy text on yellow accent": ("#183044", "#F2C94C", 4.5),
        "navy text on aqua accent": ("#183044", "#85CED1", 4.5),
        "dark primary text on navy paper": ("#F7F0DF", "#101E2B", 4.5),
        "dark card text on navy surface": ("#F7F0DF", "#183044", 4.5),
        "dark muted card text on navy surface": ("#D6E0F2", "#183044", 4.5),
        "dark supporting text on navy paper": ("#D6E0F2", "#101E2B", 4.5),
        "dark input text on raised surface": ("#F7F0DF", "#203B50", 4.5),
        "dark placeholder on raised surface": ("#D6E0F2", "#203B50", 4.5),
        "dark aqua link on navy paper": ("#85CED1", "#101E2B", 4.5),
        "dark action button text": ("#FFFFFF", "#1749B8", 4.5),
        "light input border": ("#7C8794", "#FFFDF7", 3.0),
        "dark input border": ("#71879A", "#203B50", 3.0),
        "light callout text": ("#183044", "#E7F3F0", 4.5),
        "light focus indicator on paper": ("#1749B8", "#F7F0DF", 3.0),
        "dark focus indicator on navy paper": ("#85CED1", "#101E2B", 3.0),
        "dark callout text": ("#F7F0DF", "#203B50", 4.5),
    }
    ok = True
    for label, (foreground, background, minimum) in pairs.items():
        ratio = contrast_ratio(foreground, background)
        if ratio < minimum:
            ok = fail(f"{label} contrast is {ratio:.2f}:1; needs {minimum:.1f}:1.") and ok

    site_css = (ROOT / "assets/site.css").read_text(encoding="utf-8")
    home_css = (ROOT / "assets/home-reference.css").read_text(encoding="utf-8")
    page_css = (ROOT / "assets/page-reference.css").read_text(encoding="utf-8")
    required_styles = (
        (site_css, "--brand-cobalt:#1749B8", "Shared cobalt brand token is missing."),
        (site_css, "--brand-paper:#F7F0DF", "Shared warm-paper token is missing."),
        (site_css, "--brand-navy:#183044", "Shared navy token is missing."),
        (home_css, "--home-blue:#1749B8", "Homepage cobalt token is missing."),
        (home_css, "--home-cream:#F7F0DF", "Homepage paper token is missing."),
        (home_css, "background:var(--home-white)", "Homepage cards must use a calm shared surface."),
        (page_css, "--ref-blue:#1749B8", "Inner-page cobalt token is missing."),
        (page_css, "--ref-cream:#F7F0DF", "Inner-page paper token is missing."),
        (page_css, "--ref-navy:#183044", "Inner-page navy token is missing."),
        (page_css, "body.page-reference select option", "Inner-page native option colours are not defined."),
        (page_css, "body.page-reference input::placeholder", "Inner-page placeholder colours are not defined."),
        (page_css, "--ref-input-border", "Semantic input border token is missing."),
        (page_css, "--ref-focus", "Theme-aware focus colour is missing."),
    )
    for source, marker, message in required_styles:
        if marker not in source:
            ok = fail(message) and ok
    if "color-scheme:dark" not in page_css or ":root[data-theme=dark]{color-scheme:dark}" not in site_css:
        ok = fail("Dark colour-scheme hints are missing for native browser controls.") and ok
    return ok


def validate_typography_system():
    """Keep the site on exactly two self-hosted font families."""
    css_paths = (
        ROOT / "assets/site.css",
        ROOT / "assets/home-reference.css",
        ROOT / "assets/page-reference.css",
    )
    css = "\\n".join(path.read_text(encoding="utf-8") for path in css_paths)
    declared = set(re.findall(
        r"""@font-face\s*\{[^}]*font-family:\s*['"]([^'"]+)['"]""",
        css,
        flags=re.IGNORECASE,
    ))
    if declared != {"Fraunces", "Lora"}:
        return fail(
            "The site must declare exactly Fraunces and Lora; "
            f"found {sorted(declared)!r}."
        )

    forbidden = (
        "Inter", "Georgia", "Times New Roman", "Impact", "Arial Black",
        "Haettenschweiler", "ui-sans-serif", "system-ui", "Segoe UI",
        "ui-monospace", "SFMono-Regular", "Consolas", "monospace",
    )
    for family in forbidden:
        if re.search(rf"(?<![\w-]){re.escape(family)}(?![\w-])", css, flags=re.IGNORECASE):
            return fail(f"Unexpected third-party or system font remains in CSS: {family}.")

    required_assets = (
        "fonts/Fraunces-Variable.ttf",
        "fonts/Fraunces-Italic-Variable.ttf",
        "fonts/Lora-Variable.ttf",
        "fonts/Lora-Italic-Variable.ttf",
        "fonts/Fraunces-OFL.txt",
        "fonts/Lora-OFL.txt",
    )
    for asset in required_assets:
        if not (ROOT / "assets" / asset).is_file():
            return fail(f"Self-hosted font asset or license is missing: {asset}.")
    return True


def validate_responsive_text_safety():
    """Guard against long content escaping cards and colliding at narrow widths."""
    home_css = (ROOT / "assets/home-reference.css").read_text(encoding="utf-8")
    page_css = (ROOT / "assets/page-reference.css").read_text(encoding="utf-8")
    about = (ROOT / "about/index.html").read_text(encoding="utf-8")
    checks = (
        (home_css, "overflow-wrap:anywhere", "Homepage text wrapping safeguard is missing."),
        (home_css, "grid-template-columns:minmax(0,1fr)", "Homepage narrow-grid safeguard is missing."),
        (home_css, "@media(max-width:620px)", "Homepage mobile layout rules are missing."),
        (home_css, ".contribute-inner{align-items:flex-start;flex-direction:column}", "Homepage CTA stacking rule is missing."),
        (page_css, "body.page-reference :is(h1,h2,h3,h4,p,li,dt,dd,small,strong,a,button,label,summary)", "Inner-page text wrapping safeguard is missing."),
        (page_css, "flex-wrap:wrap", "Inner-page flex wrapping safeguard is missing."),
        (page_css, "overflow-x:auto", "Scrollable code/table overflow safeguard is missing."),
        (page_css, "@media(max-width:360px)", "Narrow-phone layout rules are missing."),
        (page_css, ".research-method-grid", "Research-method section styling is missing."),
        (about, "Found across the web. Explained in our own words.", "About page does not explain the independent research method."),
    )
    ok = True
    for source, marker, message in checks:
        if marker not in source:
            ok = fail(message) and ok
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
        relative = page.relative_to(ROOT).as_posix()
        if parser.h1_count != 1:
            ok = fail(f"{relative} must contain exactly one h1; found {parser.h1_count}.") and ok
        source = page.read_text(encoding="utf-8")
        if relative == "index.html":
            for marker in ('class="home-reference"', 'home-reference.css', 'data-feature-tab', 'aria-selected="true"'):
                if marker not in source:
                    ok = fail(f"Homepage is missing reference design or interactive hero marker: {marker}") and ok
        else:
            for marker in ('class="page-reference"', 'page-reference.css', 'aria-label="Footer navigation"'):
                if marker not in source:
                    ok = fail(f"{relative} is missing shared page design marker: {marker}") and ok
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
    ok = validate_knowledge_directories() and ok
    ok = validate_theme_contrast() and ok
    ok = validate_typography_system() and ok
    ok = validate_responsive_text_safety() and ok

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
            "one h1 per page, shared reference styling, WCAG AA theme colour pairs, responsive text safeguards, unique IDs, local href/src targets and HTML fragments."
        )
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
