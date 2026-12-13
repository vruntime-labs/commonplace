# Commonplace Learning Content Backlog

**Status:** Draft for maintainer review  
**Scope:** Proposed original learning resources for the Commonplace Learn section  
**Planning basis:** Topic discovery informed by the public catalogue and learning paths at [roadmap.sh](https://roadmap.sh/), then reframed as an independent editorial backlog.  
**Last updated:** 2026-12-13

> This document is a proposal, not a publication schedule or a claim that the listed articles are already written, reviewed, or published. Priority labels are editorial sequencing decisions, not measured search demand.

## Editorial direction

Commonplace learning resources should explain concepts, trade-offs, and practical engineering decisions. They should be useful to a curious beginner while retaining enough technical depth to remain valuable to experienced developers.

The backlog is organised around foundations, web development, backend systems, engineering practice, infrastructure, and specialist topics. It is not intended to reproduce another site's roadmap structure or content.

### Priority definitions

- **P0 — Foundation:** High-value concepts that establish shared understanding and support later articles.
- **P1 — Applied depth:** Practical topics that build on the foundations or help readers make engineering decisions.
- **P2 — Specialist / emerging:** More advanced or narrower topics; publish when the editorial and source material are strong.

### Proposed content inventory

| ID | Proposed title | Area | Priority | Intended outcome |
|---|---|---|---|---|
| LRN-001 | How Programming Languages Work | Programming foundations | P0 | Explain source code, language design, execution models, and trade-offs. |
| LRN-002 | Variables, Types, Functions and Control Flow | Programming foundations | P0 | Establish the core building blocks shared by many programming languages. |
| LRN-003 | Understanding Data Structures and Algorithms | Programming foundations | P0 | Explain common structures, algorithmic thinking, complexity, and practical selection. |
| LRN-004 | Compilers, Interpreters and Runtimes Explained | Programming foundations | P1 | Distinguish translation, execution, virtual machines, and runtime responsibilities. |
| LRN-005 | Memory, Processes and Threads: The Fundamentals | Programming foundations | P1 | Introduce memory, process isolation, concurrency, and common misconceptions. |
| LRN-006 | How the Web Works: From URL to Rendered Page | Web development | P0 | Trace navigation, DNS, connections, HTTP, browser work, and rendering at a conceptual level. |
| LRN-007 | HTML Semantics and Accessible Interfaces | Web development | P0 | Show how semantic markup supports structure, accessibility, and robust interfaces. |
| LRN-008 | CSS Layout: Flexbox, Grid and Responsive Design | Web development | P0 | Teach layout primitives and responsive design through practical examples. |
| LRN-009 | JavaScript Runtime, Event Loop and Asynchronous Code | Web development | P1 | Explain tasks, microtasks, promises, async/await, and browser scheduling. |
| LRN-010 | TypeScript: Types, Inference and Practical Design | Web development | P1 | Explain the type system, inference, narrowing, and useful design patterns. |
| LRN-011 | Frontend Architecture and Component Design | Web development | P1 | Explore component boundaries, state, composition, and maintainability. |
| LRN-012 | Browser Rendering and Web Performance | Web development | P1 | Connect rendering stages to measurable performance and user experience. |
| LRN-013 | What Happens Inside a Backend Application? | Backend and APIs | P0 | Explain requests, application logic, persistence, integrations, and responses. |
| LRN-014 | HTTP, REST and API Design Fundamentals | Backend and APIs | P0 | Cover HTTP semantics, resource modelling, status codes, and API design choices. |
| LRN-015 | Authentication vs Authorization | Backend and APIs | P0 | Distinguish identity from permissions and introduce secure session patterns. |
| LRN-016 | SQL and Relational Database Fundamentals | Backend and APIs | P0 | Introduce tables, relations, queries, constraints, and data modelling. |
| LRN-017 | Database Indexes, Transactions and Query Planning | Backend and APIs | P1 | Explain query performance, consistency, transactions, and indexing trade-offs. |
| LRN-018 | Caching, Queues and Background Jobs | Backend and APIs | P1 | Explain asynchronous workloads, caching strategies, failure handling, and trade-offs. |
| LRN-019 | Git Fundamentals: Commits, Branches and Merging | Developer tools and practice | P0 | Help readers understand version history and collaborate safely. |
| LRN-020 | Testing Software: Unit, Integration and End-to-End | Developer tools and practice | P0 | Explain test boundaries, confidence, test design, and the limits of each layer. |
| LRN-021 | Debugging: A Systematic Approach | Developer tools and practice | P0 | Teach reproducible investigation, hypothesis testing, and root-cause analysis. |
| LRN-022 | Code Review and Maintainable Code | Developer tools and practice | P1 | Establish constructive review practices and maintainability principles. |
| LRN-023 | CI/CD and Automated Delivery Explained | Developer tools and practice | P1 | Explain build, test, release, deployment, and rollback workflows. |
| LRN-024 | Linux Fundamentals for Developers | Infrastructure and systems | P1 | Introduce the shell, files, permissions, processes, and basic system inspection. |
| LRN-025 | Containers and Docker: What Actually Happens? | Infrastructure and systems | P1 | Explain images, containers, isolation, networking, and persistent data. |
| LRN-026 | DNS, TLS, Proxies and Load Balancers | Infrastructure and systems | P1 | Explain the infrastructure components involved in serving network traffic. |
| LRN-027 | Cloud Computing and Deployment Architecture | Infrastructure and systems | P2 | Compare deployment models and explain common cloud architecture decisions. |
| LRN-028 | Secure Coding: Common Web Application Risks | Security and advanced engineering | P1 | Introduce threat-aware development and practical defensive patterns. |
| LRN-029 | How Large Language Models Work: A Technical Introduction | AI and advanced engineering | P2 | Explain tokens, model training at a high level, inference, and limitations. |
| LRN-030 | MCP: Architecture, Tools and Security Boundaries | AI and advanced engineering | P2 | Explain the protocol's concepts, tool interaction, trust boundaries, and security considerations. |

## Suggested publishing sequence

This sequence is a starting editorial recommendation. Reassess it after reviewing the audience, source quality, and available authoring capacity.

### Phase 1 — Essential foundations

1. LRN-006 — How the Web Works: From URL to Rendered Page
2. LRN-007 — HTML Semantics and Accessible Interfaces
3. LRN-014 — HTTP, REST and API Design Fundamentals
4. LRN-016 — SQL and Relational Database Fundamentals
5. LRN-019 — Git Fundamentals: Commits, Branches and Merging
6. LRN-021 — Debugging: A Systematic Approach

### Phase 2 — Practical development

- LRN-008 — CSS Layout: Flexbox, Grid and Responsive Design
- LRN-009 — JavaScript Runtime, Event Loop and Asynchronous Code
- LRN-010 — TypeScript: Types, Inference and Practical Design
- LRN-013 — What Happens Inside a Backend Application?
- LRN-015 — Authentication vs Authorization
- LRN-020 — Testing Software: Unit, Integration and End-to-End

### Phase 3 — Engineering depth

- LRN-011 — Frontend Architecture and Component Design
- LRN-017 — Database Indexes, Transactions and Query Planning
- LRN-018 — Caching, Queues and Background Jobs
- LRN-022 — Code Review and Maintainable Code
- LRN-023 — CI/CD and Automated Delivery Explained
- LRN-026 — DNS, TLS, Proxies and Load Balancers

### Phase 4 — Specialist and emerging topics

Develop the remaining topics when there is a clear reader need and the editorial team can support the necessary technical review.

## Standard article brief

Every article should begin with a short editorial brief containing:

1. **Title and summary** — A precise title and a concise explanation of the learning value.
2. **Audience** — Who the article is for and what knowledge it assumes.
3. **Prerequisites** — Only the concepts genuinely needed to follow the article.
4. **Learning objectives** — Observable things the reader should understand or be able to do.
5. **Original explanation** — A coherent narrative written for Commonplace, not assembled by copying another resource.
6. **Examples** — Minimal, correct, runnable examples where appropriate, with language and environment versions stated.
7. **Trade-offs and misconceptions** — Explain where a technique is useful, where it is not, and common misunderstandings.
8. **Practice** — A small exercise, investigation, or reflection when it adds learning value.
9. **Further reading** — A short, evaluated list of primary documentation and useful references.
10. **Editorial metadata** — Stable ID, slug, category, difficulty, provenance, author, review status, and dates.

## Source and research policy

Prefer primary sources and authoritative technical references:

- **Web platform:** [MDN Web Docs](https://developer.mozilla.org/), [WHATWG HTML Standard](https://html.spec.whatwg.org/), [W3C Web Accessibility Initiative](https://www.w3.org/WAI/), and [web.dev](https://web.dev/).
- **Languages and runtimes:** Official documentation such as [TypeScript](https://www.typescriptlang.org/docs/), [Python](https://docs.python.org/), and [The Rust Programming Language](https://doc.rust-lang.org/book/).
- **Networking and APIs:** [RFC Editor](https://www.rfc-editor.org/), MDN HTTP documentation, and relevant protocol specifications.
- **Databases and security:** [PostgreSQL documentation](https://www.postgresql.org/docs/) and [OWASP](https://owasp.org/).
- **Engineering and infrastructure:** Official [Git](https://git-scm.com/doc), [Docker](https://docs.docker.com/), and relevant platform documentation.
- **MCP:** The current [Model Context Protocol specification](https://modelcontextprotocol.io/specification) and official implementation documentation.

For each article, verify that references are current and directly support the claims they accompany. Record version-sensitive details. Community discussions can reveal practical problems and differing experiences, but should not replace primary evidence for normative or security claims.

### Inspiration and attribution boundary

[roadmap.sh](https://roadmap.sh/) was used as a discovery aid for identifying broad areas of developer learning. This backlog contains independently written topic proposals; it does not reproduce its roadmaps, diagrams, descriptions, or curated resource lists. Do not copy or republish roadmap.sh material. Link to the original source when discussing or recommending it, and independently research and write all Commonplace content.

## Proposed editorial metadata

Use the existing Commonplace content model as the source of truth. The following fields are a planning checklist, not a request to introduce a second or conflicting schema:

- Stable content ID and URL slug
- Title and description
- Category and relevant tags
- Intended audience and difficulty
- Prerequisites and learning objectives
- Article body and source references
- Provenance value
- Author / contributor attribution
- Review status
- Created, updated, and reviewed dates
- Version or scope notes where the subject is version-sensitive

Possible provenance values already defined by Commonplace include `commonplace_editorial`, `community_contributed`, `external_resource`, and `maintainer_curated`. Editorial authorship must not be presented as independent verification.

## Editorial acceptance checklist

An article is ready for publication only when:

- [ ] It answers a clear learning question and has a defined audience.
- [ ] The explanation is original, coherent, and technically accurate.
- [ ] Important factual and normative claims have appropriate sources.
- [ ] Code and commands have been checked in the stated environment, or clearly labelled as illustrative.
- [ ] Prerequisites and learning objectives match the actual article.
- [ ] Limitations, trade-offs, and common misconceptions are handled honestly.
- [ ] Links work and point to relevant, trustworthy sources.
- [ ] Accessibility, readability, and code-example presentation have been reviewed.
- [ ] Licensing, attribution, and third-party material have been checked.
- [ ] A maintainer has completed editorial review and approved publication.

## Explicit exclusions

This backlog does not authorise or imply:

- Copying, importing, or adapting roadmap.sh articles, diagrams, or curated collections.
- Automatically ingesting or republishing external articles.
- Treating an external link as reviewed or endorsed merely because it is listed.
- Claiming that completing an article or sequence guarantees job readiness.
- Publishing unreviewed community submissions.
- Building an interactive roadmap tracker, progress dashboard, or course platform as part of this content initiative.

## Open editorial decisions

Before production writing begins, maintainers should confirm:

- The final category taxonomy and how it maps to the existing content model.
- The first article briefs and their authors/reviewers.
- The target depth and approximate length for each article type.
- Whether code examples will be tested in CI and which language/runtime versions will be supported.
- The editorial review and update cadence for version-sensitive subjects.

---

**Maintainer note:** Review and approve this backlog before treating it as a committed publishing plan. The first six Phase 1 topics are recommended starting points, not an automatic assignment to authors or a promise of publication dates.
