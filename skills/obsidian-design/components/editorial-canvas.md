# Editorial Canvas

## Purpose
Composition patterns for expressive content: landing pages, product stories, media, dashboards with a narrative lead. Precision Editorial at page scale.

## Use
- Any surface whose first job is to communicate one idea, object, or reading with authority.

## Avoid
- Identical feature-card grids, centered-everything hero templates, eyebrow labels, decorative section numbers, gradient washes.

## Anatomy
Anchor (headline, hero metric, artwork, or product) → support (one paragraph or 2–4 facts) → primary action → following sections, each with one idea.

## Layout
Patterns, chosen by content:

| Pattern | Anchor | Fits |
| --- | --- | --- |
| Offset statement | Large headline spanning 7–8 of 12 columns from the left, support in the remaining columns lower | Launch, editorial |
| Instrument lead | Hero Metric top-left, Open Data Rows below, chart right | Dashboards, trackers |
| Gallery stage | Full-bleed image or artwork on Void Black, caption-free, type over a quiet area | Media, commerce |
| Object focus | Product or artwork at large scale, specification as Open Data Rows | Product detail |

Section spacing 64–128 px on wide. One anchor per viewport.

## Tokens
`typography.role.hero/display`, `spacing.section`, `color.surface.canvas`, `color.data.*` for charts, `color.brand.accent` once.

## Typography
Fixel Display at display/hero scale, weight 600–700; body Fixel Text 16–18 px, 60–75 characters per line.

## Material
Void Black canvas. Imagery and data carry color. One floating control layer at most.

## Interaction
Links for navigation; one primary action per viewport. No scroll-jacking.

## Inputs
Standard document input; all content reachable without hover.

## States
| State | Treatment |
| --- | --- |
| Loading imagery | Reserved aspect-ratio box on `#080808`, no shimmer |
| Image failed | Alt text visible, layout intact |
| Empty data | Narrative states what is missing and what to do |
| Partial data | Present what exists; mark gaps |
| Offline | Cached content with freshness note |

## Motion
At most one authored entrance for the anchor on first load (`motion.standard`), none on revisit or for every section. Shared-element transition from a gallery item to its detail.

## Accessibility
Heading order, landmarks, alt text that describes content, captions for media, contrast of text over images measured at the worst point (use a solid region behind text, not a gradient scrim over the subject).

## Localization
Headlines balanced (`text-wrap: balance`), tested at +40% length; layout reflows to one column.

## Performance
Responsive images with explicit dimensions, AVIF/WebP, lazy below the fold, preloaded display font subset.

## Fidelity
| Tier | Implementation |
| --- | --- |
| F0 | Single-column document, system fonts, images, links |
| F1 | Editorial grid with system or one verified font |
| F2 | Full type system, shared-element navigation where supported |
| F3 | Same with optional Liquid Obsidian control layer and anchor entrance |

## Platforms
Web primarily. Native editorial screens use the same anchor rules with platform navigation.

## Acceptance
- One clear anchor per viewport.
- No card grid used as default structure.
- Readable and complete with images disabled.
