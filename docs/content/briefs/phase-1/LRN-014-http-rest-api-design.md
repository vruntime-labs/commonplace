# LRN-014 — HTTP, REST and API Design Fundamentals

**Status:** Draft brief for maintainer review  
**Backlog priority:** P0  
**Proposed content form:** Guide  
**Proposed category:** Software Architecture  
**Proposed slug:** `http-rest-api-design`  
**Proposed route (not implemented):** `/commonplace/learn/http-rest-api-design/`  
**Provenance if editorially authored:** `commonplace_editorial`  
**Author / API reviewer:** Unassigned

## Purpose

Help readers design and reason about a small HTTP API by separating protocol semantics from architectural constraints and local design conventions. The article should give a practical resource-based example without reducing REST to JSON endpoints or CRUD-shaped URLs.

## Audience and prerequisites

- **Reader:** Developers building or consuming web APIs, from beginners with basic programming knowledge to experienced builders who want a standards-grounded refresher.
- **Prerequisites:** Basic understanding of requests, responses and JSON; the web fundamentals guide is a useful companion, not a prerequisite.
- **Learning outcomes:** Explain HTTP methods and status codes; distinguish safe and idempotent methods; identify REST constraints; design a simple resource API; and produce useful error responses.

## SEO brief

- **Primary keyword:** `REST API design fundamentals`
- **Secondary queries:** `HTTP methods safe vs idempotent`; `PUT vs PATCH in an HTTP API`; `REST API error responses RFC 9457`
- **Intent:** Informational / practical API design guide. Confirm the result-page mix before drafting.
- **Observed format sample:** Microsoft Learn provides a design guide with examples and method tables; RFCs and Fielding's dissertation are normative or foundational references rather than beginner tutorials.
- **SEO title:** REST API Design: HTTP Methods and Status Codes (47 characters)
- **Meta description:** Understand HTTP semantics, REST constraints, status codes, and API error responses through a practical resource-based API design. (128 characters)
- **Slug:** `http-rest-api-design`
- **Proposed H1:** HTTP, REST and API Design Fundamentals

## Editorial angle

Design one small reading-list API with collection and item resources. Include concrete request/response examples for creation, retrieval, update, deletion, validation failure and a retry after a client timeout. Label each decision as an HTTP requirement, a REST architectural constraint or a convention chosen for this example.

## Outline

1. **What is an API, and where does HTTP fit?** Define the interface, client/server exchange and protocol boundary.
2. **What does REST actually mean?** Explain the architectural constraints and why JSON plus resource-like URLs alone do not establish REST.
3. **How should you model resources and URLs?** Build collection and item resources for the running example.
4. **Which HTTP methods should an API use?** Compare GET, POST, PUT, PATCH and DELETE with safety and idempotency explained separately.
5. **Which status codes should an API return?** Cover success, client error and server error classes through specific scenarios.
6. **How should an API describe errors?** Introduce RFC 9457 Problem Details and show a useful validation response.
7. **How should an API handle retries and repeated requests?** Explain timeouts, idempotent effects and why identical response bodies are not the definition.
8. **How can you make an API easier to evolve?** Discuss validation, pagination, caching, compatibility and clear documentation at a fundamentals level.

## Required examples and practice

- A small resource model with collection and item endpoints.
- Request/response pairs for GET, POST, PUT or PATCH, and DELETE.
- A safe/idempotent comparison table with caveats.
- One RFC 9457 Problem Details example.
- A reader exercise: design an endpoint for adding an item, then justify method, status code, request body and error shape.

## Accuracy guardrails

- Use RFC 9110 as the current HTTP semantics reference for this article.
- Use RFC 9457 for Problem Details; do not rely on the superseded RFC 7807 as the normative source.
- Safe and idempotent are distinct properties. Idempotency concerns the intended effect of repeated requests, not necessarily identical response messages.
- Do not state that REST requires JSON, noun-only URLs or CRUD mappings.
- Avoid claiming that every HTTP API is RESTful. Identify the REST constraints accurately and distinguish practical API conventions from the architectural style.
- Mark any framework-specific implementation as an example, not a protocol rule.

## Internal links

Planned relationships only; link after article routes exist.

| Related article | Placement | Reason |
|---|---|---|
| LRN-006 — How the Web Works | HTTP exchange section | Explain how browser navigation uses HTTP. |
| LRN-016 — SQL and Relational Database Fundamentals | Resource modelling section | Show why API resources and relational tables are different models. |
| LRN-021 — Debugging: A Systematic Approach | Error and retry sections | Teach investigation of unexpected status codes and response bodies. |

## Further reading / primary sources

- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [Roy Fielding — REST architectural style, Chapter 5](https://www.ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)
- [RFC 9457 — Problem Details for HTTP APIs](https://www.rfc-editor.org/rfc/rfc9457.html)
- [Microsoft Learn — Web API design best practices](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design)

## Reader experience and accessibility

- Put the method comparison in a compact, readable table with a prose explanation for small screens.
- Use labelled request/response blocks; don't communicate success and failure through color alone.
- Ensure long headers and JSON examples can be read on mobile.
- Use meaningful captions for sequence diagrams and include a text description.

## FAQs to validate before drafting

- What is the difference between HTTP and REST?
- What is the difference between PUT and PATCH?
- Which HTTP methods are safe and idempotent?
- Which status code should an API return for invalid input?
- What is RFC 9457 Problem Details?

## Internal CTA

Point readers to the SQL fundamentals guide for persistence and the debugging guide for tracing API failures once both destinations exist.

## Verification before publication

- Re-check all method and status-code descriptions against RFC 9110.
- Verify Problem Details fields against RFC 9457.
- Test every sample request against a small reference implementation or clearly label it illustrative.
- Have an API-experienced reviewer check the resource model and retry discussion.
