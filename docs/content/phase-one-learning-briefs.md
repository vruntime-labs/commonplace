# Commonplace Phase 1 Learning Article Briefs

**Status:** Draft briefs for maintainer review  
**Backlog:** [Commonplace Learning Content Backlog](learning-backlog.md)  
**Scope:** First six recommended Phase 1 articles  
**Last updated:** 2026-12-17

> These briefs define the editorial job each article should do. They are not finished articles, technical verification reports, or publication approvals. Authors must check current primary sources and test examples before publication.

## Editorial rules shared by all six articles

- Write original explanations for Commonplace; do not reproduce roadmap.sh or other learning sites.
- Be beginner-accessible without flattening technical accuracy.
- Distinguish protocol or platform facts from implementation-specific behaviour.
- Use diagrams only when they clarify a real sequence, boundary, or relationship; provide equivalent text explanations.
- Prefer official specifications and documentation. Put references close to the claims they support.
- State assumptions, versions, limitations, and whether examples were tested.
- Avoid fabricated author experience, benchmarks, compatibility claims, or “industry standard” claims without evidence.
- Each article is commonplace_editorial unless the eventual author/provenance changes; editorial authorship is not independent verification.

---

## LRN-006 — How the Web Works: From URL to Rendered Page

**Area:** Web development  
**Priority:** P0 — Foundation  
**Audience:** New developers, curious beginners, and developers who want a coherent mental model  
**Prerequisites:** Basic familiarity with a browser and the idea of a website  
**Reader outcome:** Explain the major stages between entering a URL and seeing a usable page, and identify which layer to investigate when something fails.

### Learning objectives

1. Distinguish a URL's parts and explain what a browser uses them for.
2. Describe, at a high level, DNS resolution, connection setup, TLS, and an HTTP request/response.
3. Explain the browser's broad parsing, resource-loading, layout, paint, and interaction work.
4. Identify where HTML, CSS, JavaScript, images, fonts, and APIs fit.
5. Use browser developer tools to inspect a request without assuming every site follows one identical sequence.

### Proposed structure

1. A browser navigation as the opening example.
2. Read a URL: scheme, host, port, path, query, and fragment.
3. Find the server: DNS lookup and caching, with a careful note that caches and connection reuse can change what happens.
4. Establish communication: TCP or QUIC transport context, TLS, and HTTP version at a conceptual level.
5. Request and response: methods, headers, status, body, redirects, and caching.
6. Browser work: parse HTML, discover resources, build DOM/CSSOM concepts, calculate layout, paint, composite, and run scripts.
7. Dynamic pages: fetch/XHR, APIs, client-side updates, and server-rendered content.
8. What can go wrong: DNS, certificate, network, server, response, parsing, and application errors.
9. Inspect one navigation with the browser Network panel.
10. Summary mental model and glossary.

### Practical exercise

Ask readers to inspect a page they control or a public documentation page using browser developer tools. Identify the document request, one stylesheet, one script, one image, response status, and any redirect. Do not ask them to bypass access controls or inspect private data.

### Misconceptions to address

- A browser does not always perform a fresh DNS lookup or new connection for every navigation.
- HTTPS is not a synonym for HTTP/2 or HTTP/3.
- A page is not necessarily “loaded” when the first response arrives.
- Not every website is a single HTML file or a client-side application.
- Rendering details vary by browser engine and implementation.

### Primary references to verify

- [MDN: How the Web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Your_first_website/How_the_web_works)
- [WHATWG HTML Living Standard](https://html.spec.whatwg.org/)
- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 1034 — Domain Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034)
- [web.dev: Rendering performance](https://web.dev/articles/rendering-performance)

**Authoring checks:** Confirm the transport explanation is current; avoid presenting one request waterfall as universal; verify all browser-tool instructions against a current browser.

---

## LRN-007 — HTML Semantics and Accessible Interfaces

**Area:** Web development / UI/UX & Accessibility  
**Priority:** P0 — Foundation  
**Audience:** Beginners building their first pages and developers improving existing interfaces  
**Prerequisites:** Basic HTML familiarity; no framework required  
**Reader outcome:** Choose HTML elements based on meaning and interaction, and understand how semantic structure improves keyboard and assistive-technology use.

### Learning objectives

1. Distinguish semantic elements from generic containers.
2. Use headings, landmarks, lists, links, buttons, forms, and tables appropriately.
3. Explain the difference between a link (navigation) and a button (an action).
4. Build a label-connected form control and communicate errors clearly.
5. Test a page using keyboard navigation and basic accessibility inspection.
6. Recognise when ARIA is unnecessary and when native HTML is insufficient.

### Proposed structure

1. Semantics: structure that communicates meaning.
2. Document structure in practice: header, nav, main, section, article, aside, and footer.
3. Headings and reading order: meaningful hierarchy, not visual sizing.
4. Links versus buttons: navigation, actions, and expected keyboard behaviour.
5. Forms: labels, instructions, required state, errors, and field grouping.
6. Images and alternatives: informative, decorative, and complex images.
7. Tables for tabular data, not page layout.
8. Native HTML first; a restrained introduction to ARIA.
9. Keyboard walkthrough and focus visibility.
10. A before/after semantic markup exercise.

### Practical exercise

Refactor a deliberately generic page made mostly of div elements into semantic HTML. Add a labelled form, a navigation region, a main heading hierarchy, and keyboard-visible focus. Compare the DOM and keyboard experience before and after.

### Misconceptions to address

- Semantic HTML is not merely an SEO trick.
- ARIA does not automatically make an inaccessible custom control accessible.
- A heading's visual size should not determine its semantic level.
- Placeholder text is not a replacement for a persistent form label.
- A clickable div is not equivalent to a native button.

### Primary references to verify

- [WHATWG HTML Living Standard](https://html.spec.whatwg.org/)
- [W3C WAI: Semantic Structure](https://www.w3.org/WAI/fundamentals/semantic-structure/)
- [W3C WAI: Forms Concepts](https://www.w3.org/WAI/tutorials/forms/)
- [WAI-ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

**Authoring checks:** Use valid native examples; distinguish WCAG requirements from optional implementation advice; verify that examples work without a mouse.

---

## LRN-014 — HTTP, REST and API Design Fundamentals

**Area:** Backend and APIs  
**Priority:** P0 — Foundation  
**Audience:** New frontend and backend developers, API consumers, and people integrating services  
**Prerequisites:** Basic understanding of URLs and client/server communication  
**Reader outcome:** Read an HTTP exchange, understand common API design choices, and make a simple request safely.

### Learning objectives

1. Explain HTTP as a request/response application protocol.
2. Identify methods, request targets, headers, status codes, and message bodies.
3. Distinguish safe and idempotent method semantics.
4. Explain resources and representations in REST-style API design.
5. Understand JSON as a common representation, not a requirement of HTTP.
6. Recognise pagination, validation errors, authentication boundaries, and rate limits.

### Proposed structure

1. What an API exposes and why clients use it.
2. Anatomy of an HTTP request and response.
3. Methods: GET, HEAD, POST, PUT, PATCH, DELETE, and their semantics.
4. Status-code families and useful examples.
5. Headers, content types, caching, and content negotiation.
6. Resources, identifiers, representations, and REST constraints at a practical level.
7. Designing predictable endpoints and error responses.
8. Pagination, filtering, sorting, versioning, and rate limits.
9. Authentication and authorisation: a conceptual preview linked to LRN-015.
10. Make a read-only request to a documented public API and inspect the response.

### Practical exercise

Use a public API that explicitly documents unauthenticated read access. Make a GET request, inspect the status and headers, identify the JSON shape, and document how the API signals an invalid request. Do not embed secrets or use endpoints that mutate data.

### Misconceptions to address

- REST is an architectural style, not a synonym for JSON over HTTP.
- HTTP status codes and application-level error fields serve different purposes.
- POST is not automatically “create” in every API; semantics depend on the target resource and contract.
- PATCH is not universally implemented with one patch format.
- HTTPS protects transport; it does not make an API's authorisation logic correct.

### Primary references to verify

- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 9111 — HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111)
- [Fielding: Architectural Styles and the Design of Network-based Software Architectures](https://ics.uci.edu/~fielding/pubs/dissertation/top.htm)
- [MDN: HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP)
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)

**Authoring checks:** Do not reduce REST to endpoint naming conventions; accurately describe method semantics; use a live API only after checking its terms, stability, and current documentation.

---

## LRN-016 — SQL and Relational Database Fundamentals

**Area:** Backend and APIs  
**Priority:** P0 — Foundation  
**Audience:** Beginners working with application data and developers new to relational databases  
**Prerequisites:** Basic data/table familiarity; no database administration experience required  
**Reader outcome:** Model a small dataset relationally and write basic SQL queries while understanding keys and constraints.

### Learning objectives

1. Explain tables, rows, columns, and relations.
2. Distinguish primary keys and foreign keys.
3. Write basic SELECT, WHERE, ORDER BY, INSERT, UPDATE, and DELETE statements.
4. Explain why constraints and data types matter.
5. Use JOIN to combine related records.
6. Understand transactions and why database-specific behaviour must be checked.

### Proposed structure

1. Why applications store structured data.
2. Tables, rows, columns, and relational thinking.
3. Data types, NULL, and constraints.
4. Primary keys, foreign keys, and referential integrity.
5. Reading data with SELECT, WHERE, ORDER BY, and LIMIT.
6. Creating and changing data safely.
7. Joining related tables.
8. Basic normalisation and avoiding duplicated facts.
9. Transactions and the idea of atomic work.
10. A small schema exercise with two or three related tables.

### Practical exercise

Design a tiny library or reading-list schema with authors and books. Define primary and foreign keys, insert sample data, query records, and use a JOIN. Include a transaction example only if the selected database's syntax and behaviour are verified.

### Misconceptions to address

- SQL is a language; database products differ in dialect, types, functions, and behaviour.
- A primary key does not have to be a sequential integer.
- NULL is not the same as zero or an empty string.
- JOIN does not inherently mean a slow query.
- Normalisation is a design tool, not an instruction to split every field into a separate table.

### Primary references to verify

- [PostgreSQL: Tutorial](https://www.postgresql.org/docs/current/tutorial.html)
- [PostgreSQL: Data Definition](https://www.postgresql.org/docs/current/ddl.html)
- [PostgreSQL: Queries](https://www.postgresql.org/docs/current/queries.html)
- [SQLite: SQL Language](https://www.sqlite.org/lang.html)
- [SQL Standard overview — ISO/IEC 9075](https://www.iso.org/standard/76583.html)

**Authoring checks:** State which database is used for examples; run every query against that version; identify dialect-specific syntax; avoid destructive statements without a safe test database.

---

## LRN-019 — Git Fundamentals: Commits, Branches and Merging

**Area:** Developer tools and practice  
**Priority:** P0 — Foundation  
**Audience:** New developers and contributors who need to collaborate through version control  
**Prerequisites:** Basic command-line or terminal familiarity; a Git installation for the exercise  
**Reader outcome:** Explain the working tree, staging area, commits, branches, remotes, and a safe basic collaboration workflow.

### Learning objectives

1. Distinguish Git from hosting platforms such as GitHub.
2. Explain working tree, index/staging area, and repository history.
3. Create and inspect commits.
4. Create, switch, and merge branches.
5. Explain remotes, fetch, pull, and push.
6. Recognise and resolve a simple merge conflict without discarding another person's work.

### Proposed structure

1. Why version control exists.
2. Git versus GitHub and other hosting services.
3. Repository, working tree, staging area, and commit graph.
4. Initialise or clone a repository.
5. Inspect changes with status and diff.
6. Stage intentionally and write useful commits.
7. Branches as movable references and isolated lines of work.
8. Merge and understand a basic conflict.
9. Remotes: fetch, pull, and push.
10. A safe small-team pull-request workflow.
11. Recovery basics: inspect history before resetting or rewriting anything.

### Practical exercise

Create a local practice repository, make two small commits on separate branches, merge them, and resolve one intentional text conflict. Use a disposable directory and explain the result of each command before running it.

### Misconceptions to address

- Git is distributed; a remote hosting service is optional.
- A branch is not a separate copy of the entire repository.
- git add stages a snapshot; it does not publish a change.
- git pull combines fetching with integration behaviour that can vary by configuration.
- Reset, rebase, and force-push can rewrite history and should not be presented as casual conflict fixes.

### Primary references to verify

- [Pro Git Book](https://git-scm.com/book/en/v2)
- [Git Reference](https://git-scm.com/docs)
- [GitHub: About Git](https://docs.github.com/en/get-started/using-git/about-git)
- [GitHub: About branches](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-branches)

**Authoring checks:** Test commands on a clean repository with a current Git version; explain platform-specific steps separately; avoid recommending destructive history commands without explicit context.

---

## LRN-021 — Debugging: A Systematic Approach

**Area:** Developer tools and practice  
**Priority:** P0 — Foundation  
**Audience:** Beginners, self-taught developers, and developers working with unfamiliar codebases  
**Prerequisites:** Ability to run a program or follow a basic reproduction  
**Reader outcome:** Turn a vague failure into a reproducible investigation, test hypotheses, and verify a fix without guessing.

### Learning objectives

1. Distinguish symptoms, errors, causes, and contributing conditions.
2. Create a minimal, reliable reproduction.
3. Gather useful evidence from logs, errors, browser tools, and runtime state.
4. Form and test one hypothesis at a time.
5. Narrow the fault domain using controlled changes.
6. Verify the fix and check for regressions.
7. Write a useful bug report with steps, expected behaviour, actual behaviour, and environment details.

### Proposed structure

1. Debugging as evidence-based investigation.
2. Reproduce the problem and record the exact conditions.
3. Read the full error message and locate the first relevant failure.
4. Inspect inputs, outputs, state, logs, and network activity.
5. Form a hypothesis and design a small test.
6. Reduce the problem: isolate a component, input, dependency, or recent change.
7. Use breakpoints and targeted logging without leaking secrets.
8. Fix the cause rather than hiding the symptom.
9. Add a regression test where appropriate.
10. Verify the expected behaviour and nearby cases.
11. Write a concise, reproducible bug report.

### Practical exercise

Provide a small intentionally faulty program or web page with one deterministic defect. Ask readers to record reproduction steps, identify evidence, state a hypothesis, test it, apply a fix, and add a regression check. Keep the exercise self-contained and safe.

### Misconceptions to address

- The first visible error is not always the root cause.
- Random edits and repeated restarts are not a debugging method.
- More logging is not automatically better; logs should be targeted and safe.
- A fix that makes one example pass may still introduce regressions.
- AI-generated explanations are hypotheses until checked against evidence.

### Primary references to verify

- [Chrome DevTools: Debug JavaScript](https://developer.chrome.com/docs/devtools/javascript/)
- [Chrome DevTools: Network panel](https://developer.chrome.com/docs/devtools/network/)
- [Python: The Python Debugger](https://docs.python.org/3/library/pdb.html)
- [GitHub: About issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/about-issues)
- [Google SRE Book: Effective Troubleshooting](https://sre.google/sre-book/effective-troubleshooting/)

**Authoring checks:** Ensure the exercise has a deterministic expected result; distinguish browser-specific tooling from general debugging principles; never include real secrets in logs or sample output.

---

## Cross-article consistency and review checklist

Before any brief becomes a draft article:

- [ ] Confirm the brief fits the approved Learn taxonomy and content model.
- [ ] Assign an author and an editorial reviewer; do not invent contributor credits.
- [ ] Check that the scope does not duplicate another planned article.
- [ ] Recheck all reference URLs and current specification/documentation status.
- [ ] Decide which examples need execution or browser testing.
- [ ] State tool, language, runtime, database, and version assumptions.
- [ ] Include an accessible text explanation for every essential diagram.
- [ ] Record limitations and unresolved technical questions.
- [ ] Confirm provenance, attribution, licensing, and review metadata.
- [ ] Keep the article in draft until human editorial review is complete.

## Recommended next authoring step

Start with **LRN-006 — How the Web Works: From URL to Rendered Page**. It establishes shared vocabulary for the later HTTP, HTML, API, and debugging articles. Draft and technically verify that article independently before using it as a style and depth reference for the remaining five.
