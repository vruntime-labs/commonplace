# Commonplace — Design Foundation

**Version:** 0.1  
**Status:** Coastal Caramel visual direction approved; implemented in the static website  
**Date:** 2026-12-10  
**Direction:** Editorial Workbench / Coastal Caramel

## Design intent

Commonplace should feel like a well-organised working reference: editorial in its typography, precise in its hierarchy, and practical in its interactions. It is not a developer dashboard, social feed, marketplace, generic blog, or templates catalogue. The interface supports three postures: browse, read, and contribute. Spacing, typography, alignment, and fine rules take precedence over cards, shadows, and decoration.

## Visual system

| Token | Light value | Dark value | Role |
|---|---|---|---|
| Paper | `#F5EBDD` | `#211F1B` | Main page background |
| Paper deep | `#EAD9C4` | `#302A23` | Grouped sections and editorial notes |
| Surface | `#FFF8ED` | `#2A2721` | Inputs and reference surfaces |
| Ink | `#29251F` | `#F3EADC` | Primary text |
| Soft | `#5F554A` | `#D0C2B0` | Supporting text |
| Muted | `#75685A` | `#AA9A86` | Secondary labels |
| Line | `#CDB79E` | `#4B4034` | Fine rules and borders |
| Toffee | `#9F602F` | `#D99A68` | Primary accent and wordmark stop |
| Aqua | `#85CED1` | `#85CED1` | Accent surfaces and focus |
| Aqua deep | `#286D6A` | `#9BDADD` | Text links and emphasis |

The palette is tactile and paper-led: warm cream, aqua and toffee are the defining relationship. Use fine rules, paper texture and restrained offset edges; avoid gradients, unrelated teal substitutions, generic dashboard cards and heavy shadows. Contrast must be checked for each rendered pair and state; this token list is not a complete WCAG 2.2 AA audit.

### Typography

- Display headings: heavy condensed sans (`Impact`, `Arial Black`, or system sans fallback), uppercase and tightly tracked.
- Editorial reading headings: system serif (`Georgia`, `Times New Roman`, serif).
- UI and body: system sans-serif. Technical metadata and code: system monospace.
- No remote font request. Self-hosted font files can be added after subfamily and multilingual glyph coverage are verified.
- Fluid display sizing; body copy uses a comfortable reading line-height.

### Layout and components

- Maximum reading width around 1120px; fluid page gutters.
- A 4px-derived spacing rhythm with generous editorial section spacing.
- Dividers and typography establish structure; shadows are used sparingly.
- Shared patterns: header/navigation, theme control, search, numbered directory rows, editorial note, empty state, contribution steps, and footer.

## Responsive behaviour

- 320–600px: compact disclosure navigation, single-column content, reflowed search controls.
- 601–800px: reduce metadata and columns as space narrows.
- Above 800px: full navigation and wider editorial layouts.
- Foldables use ordinary responsive reflow. Viewport-segment and posture APIs are not required for core navigation or content.
- Layouts must remain usable in portrait, landscape, and browser zoom.

## Accessibility and interaction

Semantic landmarks, labelled navigation and search, real links and buttons, skip link, visible keyboard focus, and reduced-motion support. The mobile menu uses native `details` disclosure. Theme cycles System → Dark → Light and persists locally where storage is available. Search indexes only approved category and subject labels; it must not imply that published resource entries already exist.

## Content and trust boundaries

The website now includes a small source-led first edition: eight Index entries and three technical guides. Each entry distinguishes third-party origin from Commonplace editorial material, links to its source, and records review scope and unknowns. It avoids claims of blanket testing, security endorsement or universal compatibility. The pages are maintained as static HTML for now; future repository-driven generation should read from a shared GitHub-controlled content source outside the website application directory. Contributed code, prompts, skills, MCP servers, scripts, and shell instructions are untrusted and are never executed by the website. Editorial review is not a security audit.

## Implementation boundary

The first implementation is framework-free static HTML, CSS, and a small progressive-enhancement script. This avoids prematurely locking the project into Astro, a search engine, a backend, hosting, or deployment before the technical architecture is approved. No database, account system, API, submission endpoint, hosting account, deployment configuration, or workflow is introduced in this pass.

## Review checklist

- [ ] Verify all colour combinations and focus indicators against WCAG 2.2 AA.
- [ ] Test keyboard-only navigation and screen-reader announcements.
- [ ] Test at 320, 360, 390, 600, 768, 1024, 1280, and 1440 CSS pixels.
- [ ] Test foldable cover and unfolded widths without relying on posture APIs.
- [ ] Test dark/system themes, reduced motion, and storage-disabled behaviour.
- [ ] Integrate shared content and full-text search only after architecture approval.
