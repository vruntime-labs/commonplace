# Phase 1 learning briefs

**Status:** Drafts for maintainer review  
**Batch:** Six proposed Phase 1 topics from `docs/content/learning-backlog.md`  
**Research date:** 2026-12-13  
**Research scope:** English-language search-result sample and primary technical documentation; no measured keyword volumes, difficulty scores, rankings, or Search Console data.

These briefs are editorial starting points, not approved publication assignments. The six topics remain proposals until a maintainer approves the briefs, assigns authors and reviewers, and confirms the article-page implementation.

## Sequence

| Order | Backlog ID | Working title | Proposed category | Brief |
|---:|---|---|---|---|
| 1 | LRN-006 | How the Web Works: From URL to Rendered Page | Start Here | [LRN-006](LRN-006-how-the-web-works.md) |
| 2 | LRN-007 | HTML Semantics and Accessible Interfaces | UI/UX & Accessibility | [LRN-007](LRN-007-semantic-html-accessibility.md) |
| 3 | LRN-014 | HTTP, REST and API Design Fundamentals | Software Architecture | [LRN-014](LRN-014-http-rest-api-design.md) |
| 4 | LRN-016 | SQL and Relational Database Fundamentals | Software Architecture | [LRN-016](LRN-016-sql-fundamentals.md) |
| 5 | LRN-019 | Git Fundamentals: Commits, Branches and Merging | Developer Fundamentals | [LRN-019](LRN-019-git-fundamentals.md) |
| 6 | LRN-021 | Debugging: A Systematic Approach | Testing & QA | [LRN-021](LRN-021-systematic-debugging.md) |

## Shared editorial and UX requirements

- Write original explanations for Commonplace; use external sources to verify claims, not as copy to paraphrase section-by-section.
- State the intended reader, prerequisites, observable learning outcomes, tested environment and version assumptions.
- Open each major section with a concise answer, then develop it with an example, limitation or decision.
- Prefer short paragraphs, descriptive headings, lists where steps are genuinely sequential, and tables only when comparison is clearer than prose.
- Make diagrams optional aids, not the only carrier of meaning. Provide text equivalents and meaningful alt text for informative images.
- Use semantic HTML for article structure; preserve heading hierarchy, keyboard access, visible focus, sufficient contrast and readable code examples.
- Do not rely on color alone to distinguish network steps, query results, Git states or debugging outcomes.
- On narrow screens, keep code and tables usable without forcing page-wide horizontal scrolling. Provide copyable code only when the interface can implement it accessibly.
- Add contextual links only when the destination exists and is relevant. The cross-links below are planned relationships, not live URLs.
- Never invent an author, test result, compatibility claim, user story, keyword metric or review status.

## Proposed shared publication metadata

| Field | Draft value |
|---|---|
| `content_type` | Guide or Article / Explainer, as specified in each brief |
| `provenance` | `commonplace_editorial` only if written and maintained by the Commonplace editorial team |
| `authors` | Unassigned; add real credited authors only |
| `maintainers` | Unassigned |
| `review_status` | Draft; record review dimensions separately when performed |
| `lifecycle_status` | `draft` |
| `published_at` | Omit until publication |
| `updated_at` | Set only after a substantive update |
| `last_reviewed_at` | Omit until an actual review occurs |

The proposed article slugs are planning values. The current Learn page is a category landing page and does not yet expose these article URLs. Do not publish internal links to these paths until the corresponding pages exist.

## Research limitations

- Search intent, query phrasing and content-format notes are editorial hypotheses informed by a small sample of English-language results. They are not a comprehensive SERP study.
- No live search volume, keyword difficulty, traffic, rankings or conversion data is asserted here.
- The India keyword database can be checked separately in Semrush; its data should not be treated as global demand.
- Search result formats vary by country, device, query wording and time. Re-check the target query before final article production.
- Sources under moving paths such as PostgreSQL `/current/` documentation must be checked again against the version actually tested.

## Maintainer decisions still required

1. Approve, revise or defer each proposed topic and its search intent.
2. Assign authors and technical reviewers.
3. Confirm article length and depth against authoring capacity.
4. Choose supported versions and how code examples will be tested.
5. Decide when article routes and the Learn reading experience will be implemented.
6. Confirm final category placement and editorial update cadence.
