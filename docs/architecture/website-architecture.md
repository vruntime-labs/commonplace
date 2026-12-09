# Website Architecture

**Status:** Draft for remaining architecture decisions; initial static deployment is implemented  
**Last updated:** 2026-12-09  
**Scope:** Repository layout, website/content boundaries, publishing workflow, and hosting options.

## 1. Purpose

Commonplace will provide two connected ways to use the project:

1. **GitHub repository:** the source, contributor workspace, documentation, issue and pull-request workflow, and canonical history of published knowledge.
2. **Public website:** the approachable, responsive interface for discovering resources, reading learning material, exploring editorial collections, and contributing.

The website should be built and deployed from this same repository. It is not a second project or a separate content source.

## 2. Guiding decisions

The following are the proposed direction for review:

- Keep the website application in the repository-root `/website` directory.
- Keep published knowledge in a shared repository content area outside `/website`.
- Treat GitHub as the source of truth for published content and its history.
- Make the website a presentation and discovery layer over that shared content.
- Do not maintain a second, manually copied content library under `website/src/content`.
- Keep public reading and basic navigation useful without client-side JavaScript wherever practical.
- Use static generation for the public reading experience unless a demonstrated requirement justifies a server component.
- Keep contribution intake secure: never expose GitHub write credentials in browser-side code.
- Do not execute contributed prompts, skills, MCP servers, scripts, or other third-party code on the hosting infrastructure.

The framework and shared content-directory implementation remain undecided; the current presentation layer does not require a framework. GitHub Pages is the current host for the initial static website; its workflow and limits are recorded in section 6.

## 3. Proposed repository boundary

The intended high-level shape is:

```text
commonplace/
├── website/                    # Website application and its build configuration
│   ├── index.html              # Static website implementation
│   └── README.md               # Website implementation and deployment notes
├── content/                    # Proposed shared published-content directory
│                               # Not created by this change
├── docs/                       # Product, design, content, governance and architecture docs
├── .github/                    # Pull-request templates and automation
├── README.md                   # GitHub-facing project entry point
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
└── SECURITY.md
```

The `/content` location is a proposal, not an existing directory or final filesystem decision. Its relationship to the approved content model, schemas, editorial sources, and future generated indexes must be specified before content implementation.

The `/website` directory contains the deployed multi-page static site. Its five pages share navigation, styles, and progressive-enhancement JavaScript; they remain independent crawlable HTML documents.

## 4. Source of truth and content flow

The repository remains authoritative:

1. An editorial author or community contributor proposes a content change.
2. The contribution enters the shared review process through a pull request or the future secure website submission route.
3. Automated checks validate structure and required metadata; human review determines whether the contribution is publishable.
4. An approved change is merged into the repository.
5. The website build reads the shared published content and generates the public pages, navigation, search index, and relevant feeds.
6. A successful production build is deployed from the repository's production branch.

The website must not become an independent database of published entries. Generated HTML, search indexes, and other build artifacts are outputs, not canonical source material.

The website may contain presentation-specific configuration and copy, but resource and learning content should have one maintained source.

## 5. Website responsibilities

The website will implement the approved product information architecture:

- Discover: Prompts, Skills, MCP Servers, Developer Tools, and Rules & Configurations.
- Learn: the approved learning subject areas, guides, and learning tracks.
- Contribute: GitHub pull requests and the planned guided website submission route.
- About: mission, principles, governance, and project information.
- Global search across Discover and Learn.
- Maintainer-curated public collections.

The website is not a templates gallery, marketplace, social feed, or replacement for GitHub contribution history.

The root repository README remains useful as a GitHub landing page. Once a production URL exists, it should link prominently to the live website. The website should, in turn, provide clear links to the repository, contribution guidelines, source files, and issue tracker.

## 6. Current build and deployment

The current website is a framework-free, multi-page static site. `index.html`, `discover/index.html`, `learn/index.html`, `contribute/index.html`, and `about/index.html` are separate documents with shared assets under `website/assets/`. GitHub Pages publishes the `website/` directory through `.github/workflows/deploy-pages.yml`.

- Pushes to `main` that change `website/**` or the deployment workflow trigger publication.
- `workflow_dispatch` supports a manual deployment.
- The workflow uses `actions/configure-pages`, `actions/upload-pages-artifact`, and `actions/deploy-pages`.
- Workflow permissions are limited to `contents: read`, `pages: write`, and `id-token: write`.
- The Pages deployment uses the `github-pages` environment.

Current limitations:

- No pull-request preview deployment is configured.
- No HTML, accessibility, link, or application test suite currently gates deployment.
- No shared content build or content validation pipeline exists yet.
- The deployment uploads the static website directory directly; there is no framework build step.

These are current implementation facts, not claims that the future content publishing pipeline is complete.

## 7. Hosting options

The current host needs to serve static output from this repository over HTTPS. Custom-domain support is available if needed. Pull-request previews are not configured; preview support is a consideration for any future host change.

| Provider | Role | Notes |
|---|---|---|
| GitHub Pages | Current host | Publishes the static `website/` directory from `main`; see section 6. |
| Cloudflare Pages | Future alternative | Reassess if preview deployments, build integration, or other demonstrated requirements exceed the current setup. |
| Netlify | Alternative | Recheck current free-plan credit, bandwidth, build, and preview limits before adoption. |
| Vercel | Alternative | Recheck current Hobby-plan eligibility and usage terms, as well as build and bandwidth limits before adoption. |

**Current choice:** GitHub Pages is hosting the initial static website. This is a deliberately simple first deployment, not a decision to host future dynamic submission infrastructure there. Reassess Cloudflare Pages or another host only if concrete requirements—such as preview deployments, build integration, or secure server-side intake—justify a change.

A static host can serve the public reading experience. It does not, by itself, solve secure website-based submissions. That route will require a separately designed server-side or GitHub-backed intake mechanism with validation, rate limiting, abuse protection, and no browser-exposed write token.

## 8. Framework and search candidates

- **Astro:** leading framework candidate based on the content-led, static-first requirements; not selected.
- **Pagefind:** leading static-search candidate for generated pages; not selected.
- **GitHub Pages:** current host for the initial static website. Hosting for any future dynamic submission endpoint remains undecided.

These candidates must be checked together against the final page architecture, content loading strategy, accessibility, search behaviour, preview deployments, and free-tier constraints. Do not introduce a database, custom worker, or server runtime solely because it may be useful later.

## 9. Quality, accessibility, and performance requirements

The implementation must follow the approved product and design requirements, including:

- Responsive layouts for phones, foldables, tablets, laptops, and desktop screens.
- Keyboard access, visible focus, semantic landmarks, and screen-reader-friendly structure.
- WCAG 2.2 AA as the accessibility target.
- Reduced-motion support and no essential information conveyed only through animation.
- Useful reading and navigation when JavaScript is unavailable or delayed.
- Search and filters that do not make core content inaccessible to assistive technology.
- Optimised fonts, images, scripts, and CSS; avoid unnecessary client-side dependencies.
- Clear source, licence, publisher, compatibility, maintenance, and verification information where relevant.

## 10. Security and trust boundaries

- Never place GitHub tokens, private keys, or other secrets in website source, generated assets, public environment variables, or browser bundles.
- Website submissions must be handled through a server-side or otherwise secure mechanism.
- Validate submitted data against the content model and schemas before it enters review.
- Apply rate limits and abuse controls to public submission endpoints.
- Treat contributed prompts, skills, MCP instructions, scripts, links, and configuration as untrusted input.
- Escape rendered content and validate URLs before linking or embedding.
- Do not describe an automated link check or editorial review as a security audit.
- Keep human approval in the publication path.

## 11. Lessons from the reference projects

The research reviewed these references:

- [VibeFather GitHub repository](https://github.com/liyupi/awesome-vibe-coding-websites)
- [VibeFather website](https://vibefather.ai/)
- [Public APIs repository](https://github.com/public-apis/public-apis)
- [Public APIs website](https://publicapis.lol/)

Useful patterns for Commonplace:

- Use structured, resource-specific metadata rather than one generic record for every resource type.
- Make the website easier to search and browse than a long repository README.
- Keep contribution instructions explicit and run predictable validation before human review.
- Give each entry enough context to evaluate its source, purpose, requirements, licence, compatibility, and maintenance.
- Keep repository history and review as the publication backbone.

Important differences:

- VibeFather's repository is a generated mirror of its live catalogue; Commonplace intends the Git repository to remain the source of truth.
- VibeFather is centred on website templates and includes paid content and licensing. Commonplace will not adopt a templates library, paywalled public knowledge, or that commercial catalogue model.
- Public APIs is a useful example of a GitHub-maintained catalogue with a searchable web presentation, but Commonplace needs richer editorial content, learning journeys, provenance, and resource-specific review.

These references are design and workflow examples, not sources to copy. Any third-party content reused by Commonplace must meet the project's attribution and licensing requirements.

## 12. Decisions still open

The following decisions require separate review:

1. Confirm the proposed `/website` boundary and the final shared content directory layout.
2. Select the website framework and package/dependency strategy.
3. Select the static search implementation.
4. Reassess the hosting provider only if the static GitHub Pages deployment no longer meets demonstrated requirements.
5. Add appropriate deployment checks and decide whether pull-request previews are needed.
6. Design the secure website submission endpoint and its hosting requirements.
7. Decide how content schemas, generated indexes, feeds, and validation are shared between the content repository and website build.
8. Define the custom-domain and DNS plan.

This document does not itself configure infrastructure. The repository currently contains a GitHub Pages deployment workflow; no custom domain, backend, database, or submission endpoint is configured.

### Theme transition

The static site vendors Vruntime Labs' Vruntime Ink Theme in `website/assets/inkbleed.js` and imports it locally from the shared page module. The theme controller stores the selected light/dark mode in local storage, initializes from the stored choice or the operating-system preference, and uses the View Transitions API for an organic ink-mask reveal. Unsupported browsers and reduced-motion preferences use an immediate theme change. The source, attribution notice, and Vruntime Labs Attribution License v1.0 are retained in `website/assets/`; every page footer visibly credits Vruntime Labs and links to the GitHub organisation and email contact. This is a local vendored module, not a CDN or package dependency.


### Public page routes

GitHub Pages serves the home document at `/commonplace/` and the four section documents from `website/discover/index.html`, `website/learn/index.html`, `website/contribute/index.html`, and `website/about/index.html`. The resulting public routes are `/commonplace/discover/`, `/commonplace/learn/`, `/commonplace/contribute/`, and `/commonplace/about/`. Internal navigation and taxonomy-search destinations use these routes rather than query strings or hash-only section navigation. Shared assets are referenced from the repository Pages base path.
