# Architecture Overview

## Two-Repository Separation
- The AI repo manages governance, documentation, tasks, and validation scripts.
- The Output repo (`./output`) contains only client-side code and media in `assets/`.

## Client-Side Application Design
- **Markup (`*.html`):** Semantic HTML5 pages and landmarks for Visitor, User, and Admin views.
- **Styling (`*.css`):** CSS custom properties from `design.md` with responsive grid and reduced-motion rules.
- **Logic (`*.js`):** Vanilla ES6+ modules for discovery filtering, mutual-match detection, swap state transitions, reviews, and moderation.
- **Data (`*.json` + `localStorage`):** Initial seed JSON loaded into browser storage for prototype persistence.
