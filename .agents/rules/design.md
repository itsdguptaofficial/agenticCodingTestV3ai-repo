---
trigger: glob
globs: "*.html, *.css, *.js"
description: "Design tokens and UI rules for the UI files."
---

# Design Specification (`design.md`) â€” Skill Swap Platform

> **Audience:** AI coding agents implementing the HTML, CSS, JavaScript, and JSON MVP.  
> **Reference Status:** No reference images or `DesSys.txt` were supplied in the workspace. Visual direction below is a **Recommendation** pending owner approval (`TBD`).

---

## 1. Project & Audience Summary
- **Product:** Skill Swap Platform â€” a web app where users list skills they can teach and skills they want to learn, discover mutual matches, manage swap requests (`Pending`, `Accepted`, `Rejected`, `Cancelled`, `Completed`), rate partners, and moderate content.
- **Audience:** Everyday learners and hobbyists (students, professionals, creatives) seeking cashless 1-on-1 skill exchange, plus `Admin` moderators.
- **Technical Constraint:** Plain HTML, CSS, JavaScript, and JSON.

---

## 2. Visual Direction: "Studio Commons" (Recommended)
- **Concept:** Warm Editorial Craft & Community Exchange. Feels like a well-organized neighborhood workshop and skill directoryâ€”human, trustworthy, and structuredâ€”avoiding cold corporate SaaS or generic dark-mode templates.
- **Signature Elements:**
  - Warm parchment canvas (`#FAF7F2`) with crisp white elevated cards (`#FFFFFF`) and subtle warm borders (`#E7E0D6`).
  - **Terracotta (`#C2410C`)** for primary actions (warmth, craft, human energy).
  - **Deep Teal (`#0F766E`)** exclusively for **Mutual Match** indicators and reciprocal swap highlights (signals two-way balance and trust).

---

## 3. Design Tokens (CSS Custom Properties)

### Color Tokens (WCAG AA Verified Roles)
```css
:root {
  /* Surfaces */
  --bg-page: #FAF7F2;          /* Warm parchment page background */
  --bg-surface: #FFFFFF;       /* Card, modal, and header surface */
  --bg-subtle: #F3EFE8;        /* Secondary panels, table headers, input fills */

  /* Text */
  --text-primary: #1C1917;     /* Main headings & body (15.8:1 on #FAF7F2) */
  --text-muted: #57534E;       /* Captions, metadata, placeholders (6.4:1 on #FFFFFF) */
  --text-inverse: #FFFFFF;     /* Text on primary/accent buttons */

  /* Borders */
  --border-default: #E7E0D6;   /* Card & input borders */
  --border-strong: #C7BEB2;    /* Hover borders & dividers */

  /* Actions & Accents */
  --action-primary: #C2410C;       /* Primary CTA buttons (5.1:1 with #FFFFFF) */
  --action-primary-hover: #9A3412; /* Primary button hover/pressed */
  --accent-match: #0F766E;         /* Mutual match badge & highlight (5.4:1 with #FFFFFF) */
  --accent-match-bg: #CCFBF1;      /* Soft tint for mutual match pill background */

  /* Semantic Status */
  --status-success: #15803D;   /* Accepted / Completed */
  --status-success-bg: #DCFCE7;
  --status-warning: #B45309;   /* Pending */
  --status-warning-bg: #FEF3C7;
  --status-error: #B91C1C;     /* Rejected / Cancelled / Banned / Validation error */
  --status-error-bg: #FEE2E2;
}
```

### Typography & 5-Step Type Scale
- **Heading Font:** `'Plus Jakarta Sans', system-ui, -apple-system, sans-serif`
- **Body Font:** `'Inter', system-ui, -apple-system, sans-serif`

| Token | Size | Line Height | Weight | Usage |
|---|---|---|---|---|
| `--type-display` | `2.25rem` (36px) | `1.15` | `700` | Landing hero headline |
| `--type-h1` | `1.75rem` (28px) | `1.2` | `700` | Page titles (Discover, My Swaps, Admin) |
| `--type-h2` | `1.25rem` (20px) | `1.3` | `600` | Section headers, modal titles, card group titles |
| `--type-body` | `1rem` (16px) | `1.5` | `400` | Body copy, descriptions, form controls |
| `--type-caption` | `0.8125rem` (13px) | `1.4` | `500` | Skill tags, status pills, timestamps, helper text |

### Spacing & Radii
- **Spacing scale:** `4px` base (`--space-1: 4px`, `--space-2: 8px`, `--space-3: 12px`, `--space-4: 16px`, `--space-6: 24px`, `--space-8: 32px`, `--space-12: 48px`).
- **Radii:** `--radius-sm: 6px` (tags/inputs), `--radius-md: 10px` (buttons), `--radius-lg: 14px` (cards/modals), `--radius-pill: 9999px` (status & match badges).

---

## 4. Brand Mark (`TBD` â€” Temporary Text Treatment)
- **Temporary Mark:** Inline SVG two-way swap icon (`â‡„` geometric arrows, `2px` stroke) paired with bold `SkillSwap` wordmark in `Plus Jakarta Sans` (`--text-primary` on light, `--text-inverse` on dark).
- **Clear Space & Min Size:** Minimum `12px` clear space around lockup; minimum height `28px` in header. Final custom logo is `TBD`.

---

## 5. Components & Interaction States

### Buttons (Min touch target `44px Ã— 44px` or `40px` height with `44px` hit area on mobile)
- **Primary Button (`.btn-primary`):** Fill `--action-primary`, text `--text-inverse`, radius `--radius-md`.
  - *Hover:* `--action-primary-hover`.
  - *Focus:* `2px solid --text-primary` with `2px` offset (`:focus-visible`).
  - *Pressed (`:active`):* `transform: scale(0.98)`.
  - *Disabled:* `opacity: 0.5`, `cursor: not-allowed`.
  - *Loading:* Show inline CSS spinner + `"Sending..."` text, `aria-busy="true"`, disable clicks.
- **Secondary Button (`.btn-secondary`):** Fill `--bg-surface`, border `1px solid --border-strong`, text `--text-primary`.
  - *Hover:* Fill `--bg-subtle`.
  - *Focus / Pressed / Disabled:* Same focus ring, scale, and disabled opacity rules as primary.

### Core Reusable Components
1. **Skill Discovery Card:** White `--bg-surface` card, `1px solid --border-default`, `16px`â€“`20px` padding. Displays:
   - Avatar (`48Ã—48px` circular) + Name + Location + Average Rating (`â˜… 4.8 (12)`).
   - **Mutual Match Badge** (`--accent-match-bg` / `--accent-match` text) pinned top-right when user offers what viewer wants AND wants what viewer offers.
   - **Teaches** chips (with level) and **Wants** chips (with desired level).
   - Single primary CTA: `"Request Swap"`.
2. **Swap Request Card / Row:** Shows partner, `Teaches â†” Learns` pair, proposed time, status pill (`Pending`, `Accepted`, `Rejected`, `Cancelled`, `Completed`), and role-appropriate action buttons (Accept/Reject for receiver; Cancel for sender; Mark Complete / Leave Review when applicable).
3. **Admin Moderation Table / Cards:** Filterable reports queue (`Open` / `Resolved`), target user/listing preview, and explicit `Warn`, `Ban User`, and `Remove Listing` actions with confirmation modal.

---

## 6. Icons & Imagery Rules
- **Icons:** Single consistent style â€” crisp outline SVG icons (`2px` stroke, `stroke-linecap="round"`, `stroke-linejoin="round"`, e.g., Lucide-style inline SVGs). **Never use emoji as UI icons.**
- **Imagery:** Authentic, natural-light avatars (1:1 circular crop) and optional category/empty-state line illustrations in `--text-muted` / `--action-primary`.

---

## 7. Layout & Responsive Rules
- **Container:** `max-width: 1200px`, centered, horizontal padding `16px` (mobile) / `24px` (desktop).
- **Navigation:** Sticky top bar (`64px` height) with brand lockup, role-aware links (`Discover`, `My Swaps`, `Profile`, and `Admin` when role is Admin), and auth action. Collapses into a clean mobile menu below `768px`.
- **Discovery Grid:** `3 columns` (`>=1024px`), `2 columns` (`640pxâ€“1023px`), `1 column` (`<640px`).
- **Empty & Error States:** Every list/search view must render a clear empty state with a reset/action buttonâ€”never a blank white box.

---

## 8. Accessibility & Motion
- **Contrast:** Minimum `4.5:1` for body text, `3:1` for large text and UI borders/icons.
- **Keyboard:** Full Tab navigation, visible `:focus-visible` outline (`2px solid #1C1917`, `outline-offset: 2px`), Escape key closes modals.
- **Forms:** Every input has a visible `<label for="...">`, inline validation messages (`role="alert"`), and clear error styling (`--status-error`).
- **Motion:** Keep transitions `150msâ€“200ms ease-out`. Wrap all animations/transitions in `@media (prefers-reduced-motion: reduce) { *, *::before, *::after { transition: none !important; animation: none !important; } }`.

---

## 9. Applicable Laws of UX
- **Hick's Law:** Limit Discovery filters to 4 primary controls (Search, Category, Level, Mutual Match toggle) and Swap Request form to 4 fields to speed up decisions.
- **Miller's Law:** Cap each Skill Card to 4 scannable data chunks (Identity/Rating, Teaches, Wants, Action) so users compare partners effortlessly.
- **Jakob's Law:** Use familiar marketplace filter layouts, status tabs (`Pending`, `Accepted`, `Completed`), and 1â€“5 star ratings.
- **Doherty Threshold:** Keep UI feedback `<400ms` using `150ms` transitions and immediate loading/confirmation states on every button action.
- **Aesthetic-Usability Effect:** Warm, cohesive typography and color hierarchy build trust before two strangers schedule a 1-on-1 session.

---

## 10. Explicit Prohibitions
- **No** emoji as interface icons (no ðŸ”, âš™ï¸, ðŸš«, â­ in buttons/navâ€”use inline SVGs).
- **No** generic neon-purple/cyan AI gradients or glassmorphism overlays.
- **No** browser-native `alert()` or `confirm()` dialogsâ€”use accessible in-page modals and toast notifications.
- **No** horizontal-scrolling wide tables on mobileâ€”stack admin/request rows into cards below `768px`.

---

## 11. `TBD` Items (Owner Decisions Needed)
1. **Visual Direction Sign-off (`TBD`):** Confirm approval of the **"Studio Commons"** warm terracotta + deep teal palette.
2. **Final Brand Logo (`TBD`):** Supply custom SVG logo or approve the temporary `â‡„ SkillSwap` lockup.
3. **Dark Mode (`TBD`):** Confirm whether MVP is light-mode only (recommended for hackathon speed).
4. **Bonus Feature UI (`TBD`):** Confirm if Smart Match Suggestions, In-App Chat, or Badges require UI components.
