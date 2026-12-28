# Commonplace Research, Discovery & Originality Workflow

**Status:** Editorial operating standard  
**Applies to:** Every article, guide, developer tool, plugin, skill, prompt, MCP server, repository, link, and curated collection published by Commonplace.

## The promise

Commonplace is an independent research and explanation layer. We discover material across the open web, inspect the best available evidence, and publish our own useful account of what we found. A reader should understand the resource without mistaking Commonplace for its publisher—and should be able to follow the evidence back to the people who made it.

**Research broadly. Read primary sources. Write independently. Attribute clearly. Verify honestly.**

## 1. Discover, then investigate

Discovery may begin with web search, official announcements, documentation, standards, GitHub repositories, release notes, technical papers, community discussions, product directories, and user recommendations.

Search results are leads, not evidence. Do not publish from a search snippet alone. Open and inspect the underlying source. For an item with multiple relevant sources, compare them and prefer the original project or author for claims about its own features.

Use a source hierarchy appropriate to the claim:

1. Original specification, standard, official documentation, repository, release notes, package registry, or project-maintainer announcement.
2. Research paper, reproducible benchmark, issue, changelog, implementation, or first-hand test.
3. Reputable independent technical analysis and specialist reporting.
4. Community discussion for user experience, emerging issues, and questions worth investigating.

Community posts can suggest what to investigate; they do not automatically establish technical truth.

## 2. Build a research record before writing

For each candidate, record:

- Candidate name and content type.
- Canonical project or publisher URL.
- Primary sources inspected and the claims each source supports.
- Repository, package, specification, documentation, release, or version identifiers where relevant.
- Date checked and the scope of the check.
- Licence and attribution information, or an explicit unknown.
- Audience, prerequisites, practical value, limitations, and risks.
- Permissions, data access, network access, telemetry, side effects, and security-relevant behavior where applicable.
- Conflicting evidence, unresolved questions, and claims that could not be verified.

Keep a source trail internally and show readers useful primary links near the relevant claims. Never invent a source check, test, maintainer statement, release date, compatibility result, or security review.

## 3. Write from understanding, not from source wording

Do not copy, lightly paraphrase, spin, or translate another publisher's article, landing page, README, documentation page, or metadata into a Commonplace entry.

Instead:

1. Read enough primary material to understand the resource and its context.
2. Close the source text and make an outline from the reader's questions.
3. Explain the subject in Commonplace's own structure, vocabulary, examples, and editorial voice.
4. Synthesize relevant facts from multiple sources where useful; do not simply replace words sentence by sentence.
5. Add practical interpretation: when it is useful, what a reader should inspect, what trade-offs matter, and what remains unknown.
6. Reopen the sources and fact-check every specific claim, quotation, version, command, and link.
7. Quote only when the exact wording is necessary, keep quotations short, mark them clearly, and cite them directly.

Original writing does not mean hiding the source. Cite source-derived facts and ideas. Attribute authors, projects, maintainers, standards bodies, and community contributions. Follow licences and permissions; public availability is not permission to reproduce.

## 4. Requirements by content type

### Articles, guides and explainers

Write an original thesis and reader-focused structure. Explain the problem, relevant context, how the system works, practical implications, trade-offs, limitations, and next steps. Include examples that are authored or independently created for the explanation. Distinguish documented behavior from interpretation and untested examples.

### Developer tools, plugins and skills

Describe the actual product or project rather than repeating its marketing copy. Explain who may benefit, the main workflow, setup requirements, supported environments, integrations, pricing or licence only when verified, maintenance signals, limitations, and relevant data or permission implications. Do not imply hands-on testing unless it occurred.

### MCP servers

Inspect the canonical repository and documentation. Where evidence exists, identify the maintainer, supported protocol versions, installation path, available tools/resources/prompts, required environment variables, network destinations, filesystem or account access, authentication, side effects, and maintenance signals. Distinguish what the README claims from what the source code demonstrates. Never run an untrusted server as part of editorial research. Do not call a server safe because it uses MCP or is popular.

### Prompts, rules and configurations

Describe the intended model or tool, task, inputs, output expectations, assumptions, and likely failure modes. Inspect the original prompt or configuration where permission allows. Do not republish another creator's full prompt or skill unless its licence or permission allows it. Summarize its function and link to the canonical version instead.

### Links and collections

Use descriptive link labels and direct canonical destinations. Avoid link lists with copied descriptions. Add a sentence explaining why the destination is useful and who it serves. Verify that the URL resolves to the intended resource and identify redirects or mirrors where relevant. A collection must have explicit inclusion criteria and retain the provenance of every item.

## 5. Make the editorial voice recognizably Commonplace

Write for people who code, design, build websites, use AI coding tools, and experiment with vibe coding—from curious beginners to experienced practitioners.

Prefer:
- Plain English and concrete explanations.
- Specific verbs and useful examples.
- Honest trade-offs instead of promotional adjectives.
- Clear distinctions between capability, integration, compatibility, and tested behavior.
- A human editorial voice that sounds like a knowledgeable builder explaining what matters.

Avoid:
- Reproducing taglines, marketing language, README paragraphs, headings, or meta descriptions.
- Generic summaries that could describe any tool.
- Search-keyword stuffing, fake rankings, fake metrics, invented hands-on experience, or empty superlatives.
- Claims such as “best”, “secure”, “officially verified”, “fully compatible”, or “tested” without defined evidence.
- Describing a resource as Commonplace-made when it is third-party.

## 6. Attribution and source presentation

Every external resource must retain its canonical source link and appropriate author or maintainer credit. Add supporting references near the claims they support. Where an official source is unavailable, identify the best available source and state that limitation.

A source link is an evidence trail, not a substitute for original explanation. Commonplace descriptions must not impersonate the source publisher or conceal the resource's origin.

Do not copy another site's screenshots, diagrams, illustrations, logos, source code, or substantial text without permission or a suitable licence. Link to the original visual or create an original illustration where appropriate.

## 7. Review and publication checklist

Before publication, a reviewer should be able to answer yes to the relevant items:

- [ ] The candidate was discovered and the underlying source was opened and inspected.
- [ ] The canonical destination is correct and reachable.
- [ ] Claims are supported by the cited source or clearly labelled as interpretation.
- [ ] The title, summary, headings, examples, and descriptions are independently written.
- [ ] No third-party wording or assets have been copied without permission.
- [ ] Author, maintainer, provenance, licence, and attribution are clear where known.
- [ ] Version, compatibility, installation, permissions, and side effects are accurate or explicitly unknown.
- [ ] Testing claims describe what was actually tested, in what environment, and when.
- [ ] Security review is not implied by editorial or source review.
- [ ] Limitations and unresolved questions are visible.
- [ ] The writing is useful, readable, accessible, and aimed at the intended audience.
- [ ] The review date and scope are recorded.

If important evidence is missing, do not fill the gap with guesses. Request more information, narrow the claim, mark the item as unverified, or decline publication.

## 8. Ongoing maintenance

Revisit entries when a source changes, a release affects compatibility, a repository becomes inactive or archived, a link breaks, a security advisory appears, or a reader reports an error. Update the research record and the public review date only after a real re-check. Mark stale entries as needing an update rather than presenting them as current.

## 9. Editorial boundary

Commonplace is not a mirror, scraped-content directory, affiliate catalogue, or replacement for original documentation. It may use web discovery and automated assistance to find candidates and organize research, but publication requires editorial judgment, original synthesis, attribution, and evidence. Automation must never fabricate verification or silently republish third-party content.
