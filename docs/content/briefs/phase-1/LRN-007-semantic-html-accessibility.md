# LRN-007 — HTML Semantics and Accessible Interfaces

**Status:** Draft brief for maintainer review  
**Backlog priority:** P0  
**Proposed content form:** Guide  
**Proposed category:** UI/UX & Accessibility  
**Proposed slug:** `semantic-html-accessibility`  
**Proposed route (not implemented):** `/commonplace/learn/semantic-html-accessibility/`  
**Provenance if editorially authored:** `commonplace_editorial`  
**Author / accessibility reviewer:** Unassigned

## Purpose

Show how choosing the right HTML element gives an interface useful structure and native behavior. Readers should learn to choose links, buttons, headings, landmarks and form labels intentionally, then test the result with a keyboard and accessibility inspection tools.

## Audience and prerequisites

- **Reader:** Beginner frontend developers, designers who work with HTML, and experienced developers who want a practical semantic-markup refresher.
- **Prerequisites:** Basic HTML elements and attributes.
- **Learning outcomes:** Choose native elements based on purpose; structure headings and landmarks; associate labels with form controls; understand when ARIA is and is not appropriate; and perform a basic keyboard and accessibility-tree check.

## SEO brief

- **Primary keyword:** `semantic HTML accessibility`
- **Secondary queries:** `button vs link accessibility`; `HTML headings and landmarks for screen readers`; `how to label HTML form inputs accessibly`
- **Intent:** Informational / practical implementation guide. Confirm with the target SERP before drafting.
- **Observed format sample:** MDN uses annotated markup examples; W3C WAI organizes guidance around page regions, labels, headings and structure.
- **SEO title:** Semantic HTML and Accessibility: A Guide (42 characters)
- **Meta description:** Learn how semantic HTML supports accessible interfaces. Build with native elements, clear headings, labels, and keyboard-first checks. (131 characters)
- **Slug:** `semantic-html-accessibility`
- **Proposed H1:** Semantic HTML and Accessible Interfaces

## Editorial angle

Take a visually clickable card and a small form, then improve their markup without changing their visual design. Compare the keyboard interaction, accessible name, role and document outline before and after. Make the central lesson concrete: semantic HTML is not decorative naming; it provides browser-native meaning and behavior.

## Outline

1. **What makes HTML semantic?** Explain meaning, structure and native browser behavior with a small example.
2. **When should you use a link or a button?** Compare navigation with actions and show why clickable generic containers are usually the wrong starting point.
3. **How should headings and landmarks structure a page?** Demonstrate one H1, meaningful heading levels and useful page regions.
4. **How do you label form controls?** Show explicit labels, grouping, instructions and useful error associations.
5. **What does ARIA add, and what does it not add?** Explain accessible names, roles and states while warning that ARIA does not automatically supply keyboard interaction.
6. **How do native elements help keyboard and assistive-technology users?** Show focus order, activation behavior and accessible names.
7. **How can you test semantic markup?** Walk through keyboard-only checks, browser accessibility inspection and a limited assistive-technology spot check.
8. **What are common semantic HTML mistakes?** Correct empty links, placeholder-only labels, heading-level jumps and misuse of interactive elements.

## Required examples and practice

- A navigation link and a submit button with distinct purposes.
- A page outline using headings and landmarks.
- A labelled form with grouped related controls and an error message association.
- Before/after example of a generic clickable card converted to semantic markup.
- A reader exercise: navigate the sample page using only the keyboard and record focus order, visible focus, activation behavior and any missing accessible names.

## Accuracy guardrails

- Semantic markup is a strong foundation, not proof of WCAG conformance.
- ARIA does not automatically add keyboard support, focus management or expected interaction behavior.
- Do not use heading levels only for visual size; style headings with CSS.
- Avoid claiming that every screen reader announces elements identically. State the browser and assistive technology when describing observed output.
- Reference WCAG 2.2 criteria precisely and avoid presenting a quick check as a full accessibility audit.

## Internal links

Planned relationships only; link when destinations exist.

| Related article | Placement | Reason |
|---|---|---|
| LRN-006 — How the Web Works | DOM and document structure | Connect browser parsing to the document readers navigate. |
| LRN-021 — Debugging: A Systematic Approach | Testing section | Apply reproducible investigation to keyboard and focus defects. |

## Further reading / primary sources

- [WHATWG — HTML sections](https://html.spec.whatwg.org/multipage/sections.html)
- [W3C WAI — Page Structure Tutorial](https://www.w3.org/WAI/tutorials/page-structure/)
- [W3C WAI — WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref)
- [MDN — HTML: A good basis for accessibility](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/HTML)

## Reader experience and accessibility

- The examples must themselves demonstrate accessible patterns; avoid a visually polished but inaccessible demo.
- Use code snippets with language labels and short explanatory captions.
- Make before/after comparisons understandable without color alone.
- Ensure any interactive demo has a static, readable equivalent and does not require a mouse.

## FAQs to validate before drafting

- What is semantic HTML?
- Is a button or a link better for a clickable element?
- Do semantic HTML elements improve accessibility?
- When should I use ARIA?
- How do I test HTML accessibility without a screen reader?

## Internal CTA

Invite readers to continue to the web-loading guide and debugging guide when those article pages are available. Do not imply that reading this guide certifies an accessible interface.

## Verification before publication

- Test all examples in current target browsers.
- Check keyboard operation and visible focus.
- Inspect accessible names, roles, states and heading structure.
- Validate statements against WHATWG, W3C WAI and WCAG 2.2.
- If reporting assistive-technology behavior, name the tested browser/AT combination and date.
