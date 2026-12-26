# External collection: Agent skills and design references

**ID:** COL-001  
**Content type:** Editorial collection  
**Provenance:** `maintainer_curated`  
**Curator:** Commonplace editorial team  
**Lifecycle:** `in_review`  
**Review status:** Source metadata checked; editorial approval pending  
**Last source check:** 2026-12-26

## Scope

A directory of external agent-skill collections, design-system references, and one tool for creating skills from source documentation. Individual skill entries are indexed on the website and link to their original source files. Commonplace does not mirror or republish third-party skill contents.

Counts below are claims shown by the source at the time of inspection. They can change and are not quality scores. Compatibility is source-declared and has not been independently tested.

## Entries

### 1. VoltAgent — Agent Skills Directory

- **Type:** Skills collection
- **Canonical source:** https://github.com/VoltAgent/claude-code-skills
- **Publisher / maintainer:** VoltAgent
- **Summary:** Curated collection of official and community agent skills for software development and related workflows.
- **Source-reported scale:** The current README advertises 1,800+ skills. The scan extracted 587 unique individual skill links from the README; this is a partial directly linked index, not the full source-reported total.
- **Compatibility claimed by source:** Claude Code, Codex, Antigravity, Gemini CLI, Cursor, GitHub Copilot, OpenCode, Windsurf and others.
- **Repository licence:** MIT (repository metadata and LICENSE checked). Individual third-party materials may have separate terms.
- **Review notes:** Source and repository licence checked; individual entries, compatibility and safety not independently reviewed.

### 2. getdesign.md — DESIGN.md catalogue

- **Type:** Design-system reference catalogue
- **Canonical source:** https://getdesign.md/
- **Publisher:** getdesign.md / VoltAgent
- **Summary:** Catalogue of design-system analyses describing visual choices such as colour, typography, spacing and components for use as references with AI coding assistants.
- **Source-reported scale:** Website advertises 500+ analyses.
- **Compatibility claimed by source:** Claude Code, Cursor, Codex, Gemini, ChatGPT and other coding assistants.
- **Licence / reuse terms:** Not verified. Link-only listing; do not copy catalogue entries or design files without permission.
- **Review notes:** Landing page checked; individual analyses and their provenance not reviewed.

### 3. DESIGN.md Pro

- **Type:** Developer tool / commercial service
- **Canonical source:** https://getdesign.md/design-md-pro
- **Publisher:** getdesign.md / VoltAgent
- **Summary:** Website-building product that describes generating and editing websites using design references, with one-click publishing.
- **Licence / pricing:** Product terms and current pricing not independently verified. This is not catalogued as an open-source skill collection.
- **Review notes:** Product page checked; no endorsement or performance claim.

### 4. wshobson — Agents

- **Type:** Plugins, agents, skills and commands collection
- **Canonical source:** https://github.com/wshobson/agents
- **Publisher / maintainer:** Seth Hobson (repository owner)
- **Summary:** Multi-harness catalogue with source components written once and adapters that generate formats for supported coding tools.
- **Source-reported scale:** README reports 93 plugins, 199 agents, 186 skills and 103 commands. The repository tree contains 186 `SKILL.md` files.
- **Compatibility claimed by source:** Claude Code, Codex, Cursor, OpenCode, Antigravity CLI, GitHub Copilot and Pi.
- **Repository licence:** MIT (repository metadata and LICENSE checked). Confirm per-file notices before any reuse.
- **Review notes:** Source and repository licence checked; generated artifacts and evaluation claims not independently tested.

### 5. Alireza Rezvani — Claude Skills

- **Type:** Skills, agents and plugins collection
- **Canonical source:** https://github.com/alirezarezvani/claude-skills
- **Publisher / maintainer:** Alireza Rezvani (repository owner)
- **Summary:** Broad role-based collection covering engineering, product, marketing, compliance, finance, executive work and operations.
- **Source-reported scale:** README badge and repository description report different totals (435 and 410). A repository-tree scan found 502 `SKILL.md` files across its supported skill directories; the count includes multiple agent-specific directories and is not treated as the source's canonical total.
- **Compatibility claimed by source:** Claude Code, Codex, Gemini CLI, OpenClaw, Cursor, Aider, Windsurf, Kilo Code, OpenCode, Augment, Antigravity and others.
- **Repository licence:** MIT (repository metadata and LICENSE checked). Confirm per-file notices before any reuse.
- **Review notes:** Source and repository licence checked; individual skills and published verification results not independently assessed.

### 6. travisvn — Awesome Claude Skills

- **Type:** Curated directory
- **Canonical source:** https://github.com/travisvn/awesome-claude-skills
- **Publisher / maintainer:** travisvn (repository owner)
- **Summary:** Curated index of Claude skills, resources and tools, including introductory guidance and security notes.
- **Licence:** No repository licence was declared in GitHub repository metadata and no LICENSE file was found at the checked default-branch path. Treat the collection as all-rights-reserved unless the maintainer states otherwise.
- **Review notes:** Link-only listing. Do not reproduce the list or its descriptions; verify individual project licences at their original sources.

### 7. Skill Seekers

- **Type:** Developer tool
- **Canonical source:** https://github.com/yusufkaraaslan/Skill_Seekers
- **Publisher / maintainer:** Yusuf Karaaslan (repository owner)
- **Summary:** Tool for converting documentation websites, GitHub repositories and other source formats into structured skills and knowledge assets for AI assistants and RAG workflows.
- **Source-reported capabilities:** README describes 18 source types and 22 export targets.
- **Compatibility claimed by source:** Claude, Gemini, OpenAI platforms, coding assistants and multiple RAG/vector targets.
- **Repository licence:** MIT (repository metadata and LICENSE checked).
- **Review notes:** Source and repository licence checked; performance and test-count claims not independently reproduced.

### 8. Orchestra Research — AI Research Skills

- **Type:** AI research skills collection
- **Canonical source:** https://github.com/Orchestra-Research/AI-Research-SKILLs
- **Publisher / maintainer:** Orchestra Research
- **Summary:** Skills for the AI research lifecycle, including ideation, model architecture, fine-tuning, post-training, distributed training, evaluation, inference, agents, RAG and paper writing.
- **Source-reported scale:** README reports 98 skills across 23 categories.
- **Compatibility claimed by source:** Claude Code, Codex, Gemini CLI and other agents.
- **Repository licence:** MIT (repository metadata and LICENSE checked). Confirm per-file notices before any reuse.
- **Review notes:** Source and repository licence checked; individual skill quality, safety and compatibility not independently tested.

## Collection-wide review boundaries

- These are external-resource records, not Commonplace-authored skills.
- No third-party skill code, prompts, documentation files or bundled assets are copied into Commonplace.
- A repository-level MIT licence does not automatically establish the licence of every third-party item it contains.
- A missing licence is not permission to reuse.
- Compatibility statements are attributed to source maintainers, not verified by Commonplace.
- No skill, script, prompt or MCP server was executed during this review.
- No security audit, penetration test or legal review was performed.
- Re-check counts, licences, default branches, releases and maintenance signals before a substantive update.

## Individual-entry index

The website index is available at `/commonplace/skills/` and contains **1,389 attributed skill and community-resource entries** as of 2026-12-26:

| Source | Indexed entries | Method |
|---|---:|---|
| VoltAgent Agent Skills Directory | 587 | Unique individually linked entries extracted from the README; the source advertises 1,800+ overall |
| wshobson/agents | 186 | `SKILL.md` files in the repository tree |
| alirezarezvani/claude-skills | 502 | `SKILL.md` files in the repository tree; includes supported agent-specific skill directories |
| Orchestra-Research/AI-Research-SKILLs | 98 | `SKILL.md` files in the repository tree |
| yusufkaraaslan/Skill_Seekers | 2 | Non-test `SKILL.md` definitions; generated test fixtures excluded |
| travisvn/awesome-claude-skills | 14 | Individual skill and project links listed in the catalogue's Individual Skills section |

The getdesign.md DESIGN.md Library is a separate external directory listing 733 website design references; it is not counted as agent skills. The DESIGN.md Pro product page is catalogued as a commercial tool, not as a skill.

Each entry displays its name, a purpose summary, source-specific usage guidance, and a GitHub link. For repository SKILL.md entries, the purpose summary is a concise index description based on the skill's name and collection category; the linked SKILL.md remains authoritative for exact scope, examples, prerequisites and limitations. VoltAgent's individual directory entries point to the directory detail page and the collection repository because the README links to officialskills.sh rather than a per-skill GitHub file. The index does not copy skill instructions, scripts, reference files, design files or assets. Repository-level licences do not automatically establish the licence of every nested or third-party contribution. Individual skill licences, dependencies, compatibility and safety remain unreviewed. Install commands are based on each source repository's current README and may change; verify them before use. The VoltAgent README advertises a larger total than the number of individual links extracted, so the index must not be described as a complete mirror of that collection.

## Publication checklist

- [x] Canonical source links recorded.
- [x] Repository-level licence metadata checked where applicable.
- [x] Source-reported counts and compatibility labelled as such.
- [x] Conflicting skill-count claims excluded from the public summary.
- [ ] Editorial approval.
- [ ] Individual resource review for indexed skills before recommending installation or execution.
- [ ] Security review before recommending execution or installation.
