# Commonplace — Design Foundation

**Version:** 0.1  
**Status:** Initial foundation implemented; review remains open  
**Date:** 2026-12-09  
**Direction:** Editorial Workbench

## Design intent

Commonplace should feel like a well-organised working reference: editorial in its typography, precise in its hierarchy, and practical in its interactions. It is not a developer dashboard, social feed, marketplace, generic blog, or templates catalogue. The interface supports three postures: browse, read, and contribute. Spacing, typography, alignment, and fine rules take precedence over cards, shadows, and decoration.

## Visual system

| Token | Light | Dark | Role |
|---|---|---|---|
| Paper | `#FAF7F1` | `#171A1C` | Page surface |
| Band | `#F0EBE2` | `#202426` | Grouped section surface |
| Surface | `#FFFDF9` | `#202426` | Inputs and menus |
| Ink | `#1D2530` | `#EEE9DF` | Main text |
| Soft ink | `#4F5861` | `#C0BBB1` | Supporting text |
| Muted | `#626A70` | `#A09B92` | Secondary labels |
| Line | `#DED8CE` | `#3B4142` | Dividers |
| Accent | `#A83D20` | `#EE8354` | Links, focus, actions, wordmark stop |
| Accent soft | `#F2E5DC` | `#382820` | Hover and selected surfaces |

Token contrast calculations: light accent on paper ≈5.86:1; white on the light accent ≈6.26:1; dark accent on dark paper ≈6.67:1. These do not replace a complete WCAG 2.2 AA audit of all rendered states. Accent use is restrained; no gradients or decorative purple surfaces.

### Typography

- Display emphasis: system serif (`Georgia`, `Times New Roman`, serif).
- UI and body: system sans-serif, preferring Inter when installed.
- Technical metadata: system monospace.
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

The initial website contains interface copy and product taxonomy only. It does not fabricate resource listings, authors, activity counts, testimonials, licences, verification badges, or maintenance claims. Future content must be integrated from a shared GitHub-controlled source outside the website application directory. Contributed code, prompts, skills, MCP servers, scripts, and shell instructions are untrusted and are never executed by the website. Editorial review is not a security audit.

## Implementation boundary

The first implementation is framework-free static HTML, CSS, and a small progressive-enhancement script. This avoids prematurely locking the project into Astro, a search engine, a backend, hosting, or deployment before the technical architecture is approved. No database, account system, API, submission endpoint, hosting account, deployment configuration, or workflow is introduced in this pass.

## Review checklist

- [ ] Verify all colour combinations and focus indicators against WCAG 2.2 AA.
- [ ] Test keyboard-only navigation and screen-reader announcements.
- [ ] Test at 320, 360, 390, 600, 768, 1024, 1280, and 1440 CSS pixels.
- [ ] Test foldable cover and unfolded widths without relying on posture APIs.
- [ ] Test dark/system themes, reduced motion, and storage-disabled behaviour.
- [ ] Integrate shared content and full-text search only after architecture approval.
