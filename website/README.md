# Commonplace Website

**Status:** Multi-page static website deployed through GitHub Pages from `main`.

## Pages

- `index.html` — Home and taxonomy-level search.
- `discover/index.html` (public route `/commonplace/discover/`) — an eight-entry source-led index with live text search and category/origin filters.
- `learn/index.html` (public route `/commonplace/learn/`) — the Reading Room directory, including three published technical guides.
- `contribute/index.html` (public route `/commonplace/contribute/`) — contribution routes and review expectations.
- `about/index.html` (public route `/commonplace/about/`) — mission and project principles.
- `assets/site.css` and `assets/site.js` — shared presentation and progressive enhancements.

The public website is published at:

https://vruntime-labs.github.io/commonplace/

The workflow in `.github/workflows/deploy-pages.yml` deploys the contents of this `website/` directory when relevant changes reach `main`, and supports manual runs from the Actions tab. It configures GitHub Pages through `actions/configure-pages`.

## Source-of-truth boundary

GitHub remains the source of truth for published content and review history. These pages provide product orientation and approved taxonomy only. They do not seed resource records, invent authorship, or create a duplicate content library under `website/src/content`. Future editorial and community content must be integrated from a shared GitHub-controlled content source outside this application directory, following the approved content model and a reviewed technical architecture.

## Implementation

- Framework-free, multi-page static HTML with shared CSS and progressive-enhancement JavaScript.
- No application dependencies, database, accounts, API, or backend.
- Core content and navigation remain readable without JavaScript; theme, live Index filtering and clipboard actions are progressive enhancements. The Index search uses the current page's published entry text and URL query parameters.
- Shared navigation and footer link the five pages through clean directory URLs (`/`, `/discover/`, `/learn/`, `/contribute/`, `/about/`); each route serves its own `index.html` and page content is ordinary crawlable HTML.
- Responsive layouts support phones, tablets, laptops, desktops, and foldable viewport widths without requiring device-posture APIs.
- Light/dark themes with an organic ink-bleed transition, system-preference initial theme, persistent choice, and reduced-motion fallback.
- Vruntime Ink Theme is vendored locally (no CDN or runtime dependency); its required licence and notice are retained in `assets/`.
- Visible attribution: Theme transition by Vruntime Labs, linking to its GitHub organisation and email contact.
- GitHub Actions publishes the static `website/` directory to GitHub Pages.

## Not implemented

Shared content ingestion and repository-driven page generation, larger-scale full-text search, website-based contribution intake, custom domain, backend, and database. Website submissions require a separately designed secure server-side or GitHub-backed mechanism; no write token may be exposed in browser code.

See [Design Foundation](../docs/design/design-foundation.md) and [Website Architecture](../docs/architecture/website-architecture.md).


## Editorial research and originality

The website presents Commonplace's independently written explanations of resources discovered across the open web. Search is a discovery method, not a source of publishable copy: editors inspect canonical documentation, specifications, repositories, release notes, research and other primary evidence, then write an original reader-focused explanation. External projects retain their canonical links, author/maintainer credit and licence information. Commonplace does not copy or lightly paraphrase third-party descriptions, README files, articles, metadata or marketing copy.

All articles, tools, plugins, skills, prompts, MCP servers and curated links follow [the Research, Discovery & Originality Workflow](../docs/content/research-discovery-workflow.md). Existing entries are reviewed against this standard before being described as newly verified or tested.
