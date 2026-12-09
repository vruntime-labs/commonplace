# Commonplace Website

**Status:** Initial static website foundation implemented; content integration and deployment remain pending.

The site provides the approved reader-facing areas: Home, Discover (five MVP categories), Learn (approved learning subjects), Contribute (GitHub route and planned website intake), and About. A taxonomy-level search helps visitors find category and subject starting points; it does not claim to search a published resource library that does not exist yet.

## Source-of-truth boundary

GitHub remains the source of truth for published content and review history. This first interface contains product orientation and approved taxonomy only. It does not seed resource records, invent authorship, or create a duplicate content library under `website/src/content`. Future editorial and community content must be integrated from a shared GitHub-controlled content source outside this application directory, following the approved content model and a reviewed technical architecture.

## Implementation

- Framework-free static HTML, CSS, and progressive-enhancement JavaScript in one page.
- No application dependencies, database, accounts, API, or backend.
- Core content and navigation remain readable without JavaScript; theme and taxonomy search are enhancements.
- Responsive layouts support phones, tablets, laptops, desktops, and foldable viewport widths without requiring device-posture APIs.
- Light, dark, and system themes; reduced-motion preference; semantic landmarks, skip navigation, and visible focus.

This dependency-light first pass deliberately avoids selecting Astro, Pagefind, a hosting provider, or a deployment workflow before technical architecture review.

## Not implemented

Published resource records, shared content ingestion, full-text search, website-based contribution intake, hosting, domain, CI, preview deployments, and production deployment. Website submissions require a separately designed secure server-side or GitHub-backed mechanism; no write token may be exposed in browser code.

See [Design Foundation](../docs/design/design-foundation.md) and [Website Architecture](../docs/architecture/website-architecture.md).
