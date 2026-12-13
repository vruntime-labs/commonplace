# LRN-021 — Debugging: A Systematic Approach

**Status:** Draft brief for maintainer review  
**Backlog priority:** P0  
**Proposed content form:** Guide  
**Proposed category:** Testing & QA  
**Proposed slug:** `systematic-debugging`  
**Proposed route (not implemented):** `/commonplace/learn/systematic-debugging/`  
**Provenance if editorially authored:** `commonplace_editorial`  
**Author / technical reviewer:** Unassigned

## Purpose

Teach a repeatable method for investigating software failures: define the symptom, gather evidence, form a testable hypothesis, isolate variables, test the explanation and verify the fix. The guide should replace guess-and-edit habits with a practical investigation loop.

## Audience and prerequisites

- **Reader:** New and intermediate developers, including people working with AI-assisted coding tools who need to validate generated changes.
- **Prerequisites:** Basic familiarity with reading code, using a browser or terminal and describing expected behavior.
- **Learning outcomes:** Create a useful bug report; distinguish observations from assumptions; produce or approximate a minimal reproduction; select logs, breakpoints or other tools; test hypotheses; and add a regression check.

## SEO brief

- **Primary keyword:** `systematic debugging`
- **Secondary queries:** `how to create a minimal reproduction for a bug`; `how to test a debugging hypothesis`; `when to use logs vs breakpoints`
- **Intent:** Informational / practical workflow guide. Confirm the target SERP and audience level before drafting.
- **Observed format sample:** MIT's debugging course reading teaches a hypothesis-and-experiment loop; Chrome DevTools provides a step-by-step JavaScript debugging guide.
- **SEO title:** Systematic Debugging: Find and Fix Software Bugs (49 characters)
- **Meta description:** Use a repeatable debugging process to reproduce problems, test hypotheses, isolate causes, and verify fixes with practical examples. (131 characters)
- **Slug:** `systematic-debugging`
- **Proposed H1:** Debugging: A Systematic Approach to Finding the Cause

## Editorial angle

Use one running symptom in a small reading-list app: the list appears empty even though the user expects saved items. Investigate several plausible layers—browser state, network response and database query—without assuming the root cause. Keep an evidence log in the article: observation → hypothesis → test → result → next step. Finish with a regression check.

## Outline

1. **What is debugging, and why should you avoid guessing?** Define the goal as explaining a failure before changing code.
2. **How do you describe the problem clearly?** Record expected and actual behavior, inputs, environment, timing and reproduction steps.
3. **How do you reproduce and reduce a bug?** Build a minimal case when possible and explain how to handle intermittent failures.
4. **How do you form a useful hypothesis?** Tie each hypothesis to evidence and a test that could disprove it.
5. **When should you use logs, breakpoints or inspection tools?** Compare the questions each tool can answer and their limitations.
6. **How do you isolate the failing layer?** Trace the running example through UI state, HTTP response and database query.
7. **How do you know the fix worked?** Re-run the reproduction, test nearby cases and add an appropriate regression check.
8. **How can you document and prevent repeat failures?** Capture root cause, fix, verification and any follow-up work without blame.

## Required examples and practice

- A concise bug report with expected/actual behavior and reproduction steps.
- An evidence log showing at least two hypotheses rejected before the cause is supported.
- A comparison of logs, breakpoints and network/database inspection.
- A minimal reproduction for a deterministic case and a capture strategy for an intermittent case.
- A regression test or repeatable manual check after the fix.
- A reader exercise: debug the empty reading-list symptom without changing code until the evidence supports a hypothesis.

## Accuracy guardrails

- Do not require a perfectly deterministic reproduction for intermittent failures; capture inputs, environment, timing and frequency.
- Explain that breakpoints and instrumentation can change timing or execution behavior.
- A stack trace is evidence, not proof of root cause.
- Avoid prescribing a single debugging tool for every language or runtime.
- Label screenshots, menus and tool paths with the tested tool version/date.
- Never invent a real incident, customer story or measured improvement. Use a clearly labelled illustrative scenario unless actual project evidence is supplied.

## Internal links

Planned relationships only; create links when destinations exist.

| Related article | Placement | Reason |
|---|---|---|
| LRN-006 — How the Web Works | Browser/network investigation | Understand the browser loading and request path. |
| LRN-014 — HTTP, REST and API Design Fundamentals | Response investigation | Check status codes, payloads and API contracts. |
| LRN-016 — SQL and Relational Database Fundamentals | Data investigation | Explain missing or unexpected query rows. |
| LRN-019 — Git Fundamentals | Regression investigation | Compare a known-good revision and inspect changes. |

## Further reading / primary sources

- [MIT — Debugging course reading](https://web.mit.edu/6.031/www/sp22/classes/13-debugging)
- [Chrome for Developers — Debug JavaScript](https://developer.chrome.com/docs/devtools/javascript)
- [Chrome for Developers — Pause code with breakpoints](https://developer.chrome.com/docs/devtools/javascript/breakpoints)

## Reader experience and accessibility

- Present the investigation loop as a text-first numbered sequence and a diagram with a full text equivalent.
- Use a consistent evidence-log table with clear headers and no color-only status.
- Keep logs and stack traces in labelled code blocks; redact tokens, personal data and internal hostnames in examples.
- Avoid animated debugging demos that cannot be paused or followed with a keyboard.

## FAQs to validate before drafting

- What is a systematic debugging process?
- How do you create a minimal reproducible example?
- Should you use logs or breakpoints?
- How do you find the root cause of a bug?
- How do you know a bug is fixed?

## Internal CTA

Link readers to the web, API, SQL and Git guides as they are published; each supports a different investigation layer.

## Verification before publication

- Run the sample scenario and verify that the evidence supports the stated conclusion.
- Test any DevTools instructions in the named browser version.
- Check code and log examples for secrets and misleading context.
- Have a technical reviewer assess the debugging logic and regression check.
