# LRN-006 — How the Web Works: From URL to Rendered Page

**Status:** Draft brief for maintainer review  
**Backlog priority:** P0  
**Proposed content form:** Guide  
**Proposed category:** Start Here  
**Proposed slug:** `how-the-web-works`  
**Proposed route (not implemented):** `/commonplace/learn/how-the-web-works/`  
**Provenance if editorially authored:** `commonplace_editorial`  
**Author / technical reviewer:** Unassigned

## Purpose

Help a reader build an accurate mental model of what happens after they enter a URL and navigate to a website. Follow one request from browser navigation through name resolution, connection setup, HTTP exchange, document processing and the first visible render. Keep the explanation practical without pretending every browser navigation follows one identical network path.

## Audience and prerequisites

- **Reader:** Beginner web developers, self-taught builders and developers who want a clearer end-to-end model.
- **Prerequisites:** Basic familiarity with files, URLs and using a browser. No networking background required.
- **Learning outcomes:** Readers should be able to describe the main stages of navigation; distinguish DNS, transport security, HTTP and browser rendering; inspect a page load in browser developer tools; and identify where a failure might occur.

## SEO brief

- **Primary keyword:** `how the web works`
- **Secondary queries:** `what happens when you type a URL into a browser`; `how DNS and HTTPS load a website`; `how browsers render HTML and CSS`
- **Intent:** Informational / beginner explainer. This is a working hypothesis; validate the target-country SERP before drafting.
- **Observed format sample:** MDN separates an introductory web overview from a browser-loading walkthrough; Chrome provides a more detailed browser-internals explainer.
- **SEO title:** How the Web Works: From URL to Page (35 characters)
- **Meta description:** Follow a browser request from a URL through DNS, HTTP, HTML parsing, and rendering in a practical, beginner-friendly walkthrough. (129 characters)
- **Slug:** `how-the-web-works`
- **Proposed H1:** How the Web Works: From URL to Rendered Page

## Editorial angle

Use one deliberately simple website as a running example. Trace its document request, identify the response, show how referenced CSS and JavaScript are discovered, and connect the browser's work to what the reader sees. Include one annotated DevTools Network-panel capture from an actual test run, with browser version, test conditions and capture date recorded.

The value is not another list of networking terms: it is a coherent map that helps a reader reason from a visible symptom to the layer that may explain it.

## Outline

1. **What happens when you enter a URL?** Give the end-to-end map first, then define the browser, server and resource.
2. **How does the browser find the server?** Explain URL components, DNS resolution and caching without implying a fresh lookup on every navigation.
3. **How is a secure connection established?** Introduce TLS and the transport options at a conceptual level; distinguish HTTPS from HTTP itself.
4. **How does an HTTP request become a response?** Show a small request/response example, headers, status and redirects.
5. **How does the browser turn HTML into a page?** Explain parsing, DOM, CSSOM, JavaScript, layout, paint and compositing at an appropriate level.
6. **Why does the browser make more than one request?** Explain linked assets, caching, service workers and third-party resources without suggesting every asset is fetched from the origin.
7. **How can you inspect a real page load?** Walk through a reproducible DevTools exercise and a small troubleshooting map.
8. **What changes between a first visit and a repeat visit?** Discuss caches, connection reuse and browser state; distinguish common behavior from guarantees.

## Required examples and practice

- One small URL broken into scheme, host, path, query and fragment.
- One representative HTTP exchange, clearly labelled illustrative if not captured live.
- One actual Network-panel capture with request type, status, timing and initiator visible; redact private URLs, cookies and tokens.
- A reader exercise: inspect a public page, identify the document request and two dependent resources, then explain which observations are evidence and which are assumptions.

## Accuracy guardrails

- Do not claim every navigation triggers a new DNS query or a new TCP connection.
- Do not describe HTTP/3 as running over TCP; verify current transport details against the relevant specifications.
- Explain that caches, connection reuse, redirects, service workers, preloading and browser state change the path.
- Do not equate first paint, DOMContentLoaded, load and a fully interactive page.
- Browser-internal diagrams must be dated and labelled as a simplified model, not a universal implementation contract.

## Internal links

Planned relationships only; create links once destinations exist.

| Related article | Placement | Reason |
|---|---|---|
| LRN-014 — HTTP, REST and API Design Fundamentals | Request/response section | Explain HTTP semantics in greater depth. |
| LRN-007 — HTML Semantics and Accessible Interfaces | DOM and document section | Continue from HTML parsing into semantic document structure. |
| LRN-021 — Debugging: A Systematic Approach | Inspection section | Show how to investigate a failed request or rendering symptom. |

## Further reading / primary sources

- [MDN — How the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works)
- [MDN — How browsers load websites](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_browsers_load_websites)
- [WHATWG — Browsing the web](https://html.spec.whatwg.org/multipage/browsing-the-web.html)
- [Chrome for Developers — Inside look at modern web browser, part 2](https://developer.chrome.com/blog/inside-browser-part2)
- Add current DNS, TLS and HTTP version specifications during production research; cite the exact normative source for protocol claims.

## Reader experience and accessibility

- Use a simple, numbered flow diagram only as a supplement to a text explanation.
- Give the diagram a text equivalent; do not rely on color to distinguish client, network and server.
- Use descriptive headings and keep protocol examples in labelled, horizontally scrollable code blocks that remain keyboard accessible.
- Ensure the DevTools exercise does not require installing extensions or sharing private browsing data.

## FAQs to validate before drafting

- What happens when you type a URL and press Enter?
- What is the difference between DNS and HTTPS?
- Does a browser connect directly to a website's server?
- Why does one webpage make several network requests?
- How does a browser turn HTML into pixels?

## Internal CTA

After the exercise: invite readers to continue with the linked HTTP and HTML guides once those pages are published. Do not use a generic newsletter or sign-up CTA unless that product action exists.

## Verification before publication

- Re-run the example in a named browser/version and record the test date.
- Verify DNS, TLS, HTTP and rendering claims against primary sources.
- Check all screenshots for private data and all diagrams for text alternatives.
- Confirm article route, category, author, maintainer and review metadata.
