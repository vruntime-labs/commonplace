# Commonplace Website

**Status:** Planned — application scaffold not yet created.

This directory is reserved for the public Commonplace website application.

The website will provide the reader-facing experience for:

- Discovering developer resources.
- Reading original editorial and community-contributed learning material.
- Exploring learning tracks and maintainer-curated collections.
- Searching across Discover and Learn.
- Finding the approved contribution routes.

## Repository relationship

The website will be built and deployed from this same `vruntime-labs/commonplace` repository.

GitHub remains the source of truth for published content and its review history. The website is a presentation and discovery layer over shared content maintained outside this directory.

**Do not create a duplicate published-content library under `website/src/content`.** The shared content directory and its build-time integration must be decided in the technical architecture before application code is added.

## Implementation status

This directory currently contains only this README. The following are not selected or configured:

- Framework (Astro is a candidate).
- Search implementation (Pagefind is a candidate).
- Hosting provider (Cloudflare Pages is the leading candidate; GitHub Pages is the fallback candidate).
- Build and deployment configuration.
- Website-based contribution backend.

See [Website Architecture](../docs/architecture/website-architecture.md) for the current proposal, reference research, constraints, and open decisions.

Do not add application dependencies, deployment files, or generated build output until the relevant architecture decisions are reviewed and approved.
