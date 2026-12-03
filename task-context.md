# Task Context — Skill Swap Platform

## 1. Project Goal
Build the Skill Swap Platform web application so people exchange skills directly without paying for classes.

## 2. Users and Roles
- **Visitor:** Browse public skill listings and the landing page.
- **User:** Manage profile, list offered and wanted skills, discover mutual matches, manage swap requests, and leave reviews.
- **Admin:** Review reports, warn or ban users, remove inappropriate listings, and view platform stats.

## 3. MVP Scope and Boundaries
- **In Scope:** End-to-end flow (*profile -> discover -> request -> accept -> complete -> rate*) and mutual-match badges.
- **In Scope:** Search, filters, request state machine, admin moderation, seed data (10+ users, 15+ skills), and WCAG 2.2 AA.
- **Out of Scope:** Paid transactions, virtual credits, live video calling, and any library outside `knowledge.md`.

## 4. Tech Stack and Knowledge Limit
- **Allowed (`knowledge.md`):** HTML5, CSS3, JavaScript (ES6+), and JSON.
- **Frameworks, Packages, DB:** None. Client-side prototype state uses JSON seed data and browser `localStorage`.
- **Testing:** Manual browser checks at desktop and mobile widths, recorded in each task file.

## 5. Design Decisions and Reference Observations
- **Direction:** Studio Commons (`design.md` and `DesignSystem.md`) with `#FAF7F2` canvas, `#FFFFFF` cards, `#C2410C` CTA, and `#0F766E` match accent.
- **Typography and Icons:** Plus Jakarta Sans headings, Inter body text, and `2px` outline SVG icons.
- **Reference Video (`refrence.mp4`):** Light editorial canvas, oversized bold geometric sans-serif headings, and asymmetrical two-column layout.
- **Reference Palette and Controls:** Outlined arrow CTA buttons and muted terracotta, charcoal, and slate studio tones.
- **UI Globs:** `"*.html, *.css, *.js"`.

## 6. Hard Constraints (Default)
- Never delete files outside the two repos, push, merge, or change GitHub settings without approval.
- Never write secrets in files or chat.
- Use only sample data and free, licensed assets.
- Pages must respond in under 2 seconds under normal load.

## 7. Team and Workflow
- **Member:** `itsdguptaofficial` | Divyansh Gupta | Lead / Full-stack (full access in both repos).
- **ESL Mode:** Yes — keep all documentation extra plain and concise (STE-style).
- **Antigravity Model:** `Gemini 4 Hydrogen` with thinking level `Medium`.
- **Commit Format:** `<task title> by <Full Name>`.

## 8. Open Questions (`TBD`)
- Final custom brand logo (`TBD`, owner: `itsdguptaofficial`).
- Dark mode support (`TBD`, owner: `itsdguptaofficial`).
- Bonus features scope (`TBD`, owner: `itsdguptaofficial`).
