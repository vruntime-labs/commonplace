# Commonplace — Design Foundation

**Version:** 0.1  
**Status:** Cobalt, warm-paper and deep-navy palette approved; implementation and regression checks included in the site-wide colour correction branch  
**Date:** 2026-12-10  
**Direction:** Editorial Workbench / Coastal Caramel

## Design intent

Commonplace should feel like a well-organised working reference: editorial in its typography, precise in its hierarchy, and practical in its interactions. It is not a developer dashboard, social feed, marketplace, generic blog, or templates catalogue. The interface supports three postures: browse, read, and contribute. Spacing, typography, alignment, and fine rules take precedence over cards, shadows, and decoration.

## Visual system

| Token | Light value | Dark value | Role |
|---|---|---|---|
| Warm paper | `#F7F0DF` | `#101E2B` | Main page background |
| Raised surface | `#FFFDF7` | `#183044` | Cards, reading surfaces and panels |
| Deep navy | `#183044` | `#0C1823` | Structural bands and dark surfaces |
| Ink | `#252B35` | `#F7F0DF` | Primary text |
| Supporting text | `#5D6673` | `#D6E0F2` | Secondary copy |
| Border | `#D8D2C4` | `#40596C` | Dividers and card edges |
| Strong border | `#7C8794` | `#71879A` | Inputs and controls |
| Cobalt | `#1749B8` | `#1749B8` | Brand, navigation, primary actions and links |
| Aqua | `#85CED1` | `#85CED1` | Restrained focus and secondary accent |
| Sunshine | `#F2C94C` | `#F2C94C` | Restrained highlight and selected accent |
| Coral | `#F08070` | `#F08070` | Rare semantic/editorial use |
| Mint | `#A8D8B9` | `#A8D8B9` | Rare semantic/editorial use |

The visual hierarchy is cobalt navigation and key actions, warm-paper reading surfaces, and deep-navy structural sections. Keep cards neutral and use one accent at a time; do not create rainbow card grids or introduce unrelated colours. Dark mode keeps the same hierarchy with navy surfaces and light text. Check every foreground/background pair and interactive state against WCAG 2.2 AA rather than assuming a token is accessible in every context.

### Typography

- Display and editorial reading headings: system serif (`Georgia`, `Times New Roman`, serif), matching the homepage and guide pages.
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

Semantic landmarks, labelled navigation and search, real links and buttons, skip link, visible keyboard focus, and reduced-motion support. The mobile menu uses native `details` disclosure. Theme cycles System → Dark → Light and persists locally where storage is available. Homepage search routes to the published Index. The Index filters its crawlable entry list by text, category and origin; its query state is represented in the URL.

## Content and trust boundaries

The website now includes a small source-led first edition: eight Index entries and three technical guides. Each entry distinguishes third-party origin from Commonplace editorial material, links to its source, and records review scope and unknowns. It avoids claims of blanket testing, security endorsement or universal compatibility. The pages are maintained as static HTML for now; future repository-driven generation should read from a shared GitHub-controlled content source outside the website application directory. Contributed code, prompts, skills, MCP servers, scripts, and shell instructions are untrusted and are never executed by the website. Editorial review is not a security audit.

## Implementation boundary

The current implementation is framework-free static HTML, CSS, and a small progressive-enhancement script, published through the repository's GitHub Pages workflow. It has no database, account system, API, or submission endpoint. Shared content ingestion and larger-scale search remain future work.

## Review checklist

- [ ] Verify all colour combinations and focus indicators against WCAG 2.2 AA.
- [ ] Test keyboard-only navigation and screen-reader announcements.
- [ ] Test at 320, 360, 390, 600, 768, 1024, 1280, and 1440 CSS pixels.
- [ ] Test foldable cover and unfolded widths without relying on posture APIs.
- [ ] Test dark/system themes, reduced motion, and storage-disabled behaviour.
- [ ] Integrate shared content and full-text search only after architecture approval.
