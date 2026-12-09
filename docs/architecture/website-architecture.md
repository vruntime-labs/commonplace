# Website Architecture

**Status:** Draft for review  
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

These proposals do not approve a framework, content directory implementation, hosting provider, or deployment configuration.

## 3. Proposed repository boundary

The intended high-level shape is:

```text
commonplace/
├── website/                    # Website application and its build configuration
│   └── README.md               # Current placeholder; app scaffold not yet created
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

The `/website` directory is created as a documented boundary in this change. The application scaffold is intentionally deferred until the design and technical blueprints are approved.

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

## 6. Build and deployment model

Proposed deployment behaviour:

- Production deploys from the repository's `main` branch after required checks pass.
- Pull requests receive preview deployments where supported by the selected host.
- Content and application checks run before publication.
- Build output is generated from the repository; it is not edited manually.
- The build should fail on invalid required metadata or broken internal references.
- External-link checks should report status and last-check time without treating a reachable URL as proof that a resource is safe, accurate, maintained, or compatible.
- No third-party contributed code is run as part of content validation.

The final build command, build output directory, dependency installation strategy, cache policy, preview policy, and deployment permissions must be documented after the framework and host are selected.

## 7. Hosting options

The host must support deployment from this repository, static output, preview builds, custom domains, HTTPS, and a sustainable free tier.

| Provider | Role in evaluation | Notes to verify before selection |
|---|---|---|
| Cloudflare Pages | Leading candidate | Git integration, preview deployments, build limits, asset limits, and whether Pages or Workers Static Assets is the better current fit. |
| GitHub Pages | Fallback candidate | Simplicity and repository integration; confirm build workflow and any required dynamic contribution endpoint separately. |
| Netlify | Alternative | Current free-plan credit, bandwidth, build, and preview limits. |
| Vercel | Alternative | Current Hobby-plan eligibility and usage terms, as well as build and bandwidth limits. |

**Preliminary preference:** evaluate Cloudflare Pages first and keep GitHub Pages as the fallback. This is not a final hosting decision. Free-plan limits and terms change and must be checked against the actual launch requirements before setup.

A static host can serve the public reading experience. It does not, by itself, solve secure website-based submissions. That route will require a separately designed server-side or GitHub-backed intake mechanism with validation, rate limiting, abuse protection, and no browser-exposed write token.

## 8. Framework and search candidates

- **Astro:** leading framework candidate based on the content-led, static-first requirements; not selected.
- **Pagefind:** leading static-search candidate for generated pages; not selected.
- **Cloudflare Pages:** leading hosting candidate; not selected.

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
4. Choose Cloudflare Pages, GitHub Pages, Netlify, or Vercel after checking current terms and limits.
5. Define production and preview deployment permissions and required checks.
6. Design the secure website submission endpoint and its hosting requirements.
7. Decide how content schemas, generated indexes, feeds, and validation are shared between the content repository and website build.
8. Define the custom-domain and DNS plan.

No application code, hosting account, deployment project, domain, repository setting, or workflow is configured by this document.
