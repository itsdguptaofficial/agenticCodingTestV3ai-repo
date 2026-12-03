# Design System — Skill Swap Platform

> **Purpose:** A plain-language guide to the visual language, user experience principles, and component standards for the **Skill Swap Platform** MVP.  
> **Note:** Because no reference images were supplied, this document proposes an original visual direction (**Studio Commons**) for owner review.

---

## 1. Visual Direction: "Studio Commons"
Skill swapping is personal and community-driven—more like a welcoming neighborhood workshop than a corporate software tool. **"Studio Commons"** pairs a warm, paper-like background with crisp white cards, **Terracotta** for primary actions, and **Deep Teal** to spotlight **Mutual Matches** (people who want what you teach and teach what you want).

- **Why it fits:** Warm neutrals feel approachable and trustworthy for 1-on-1 learning, while high-contrast typography and color-coded status pills keep scheduling and moderation effortless.

---

## 2. Brand Mark (`TBD` — Temporary Treatment)
- **Temporary Lockup:** A clean two-arrow swap symbol (`⇄`) paired with the **SkillSwap** wordmark.
- **Clear Space & Minimum Size:** Keep at least `12px` of breathing room around the logo and never shrink it below `28px` tall in navigation bars.
- **Backgrounds:** Dark charcoal text on light backgrounds; crisp white text if placed on dark surfaces. A final custom logo is marked `TBD`.

---

## 3. Typography & 5-Step Type Scale
We pair two modern, highly legible sans-serif fonts:
- **Headings:** **Plus Jakarta Sans** (fallback: `system-ui, sans-serif`) — friendly, geometric warmth for titles.
- **Body & UI:** **Inter** (fallback: `system-ui, sans-serif`) — built for crisp readability at small sizes, in forms, and in status badges.

| Step Name | Size | Where It Applies |
|---|---|---|
| **Display** | `36px` (`2.25rem`) | Landing page hero headline |
| **H1** | `28px` (`1.75rem`) | Main page titles (Discover, My Swaps, Admin Dashboard) |
| **H2** | `20px` (`1.25rem`) | Section headings, modal titles, and card group headers |
| **Body** | `16px` (`1rem`) | Descriptions, bios, form labels, and input text |
| **Caption** | `13px` (`0.8125rem`) | Skill tags, status badges, timestamps, and helper text |

---

## 4. Semantic Color Palette
Every color has a specific job and meets **WCAG AA** readability contrast standards:

| Semantic Role | Hex | Purpose & Reasoning |
|---|---|---|
| **Page Background** | `#FAF7F2` | Warm parchment tone; softer and more inviting than stark white. |
| **Card Surface** | `#FFFFFF` | Crisp white cards lift content cleanly off the page background. |
| **Subtle Surface** | `#F3EFE8` | Soft neutral for filter bars, table headers, and secondary panels. |
| **Primary Text** | `#1C1917` | Deep charcoal ink for high-contrast, comfortable reading. |
| **Muted Text** | `#57534E` | Warm gray for timestamps, locations, and secondary labels. |
| **Border** | `#E7E0D6` | Gentle divider lines that organize cards without visual clutter. |
| **Primary Action** | `#C2410C` | Terracotta orange for main buttons ("Request Swap", "Sign Up"). |
| **Mutual Match Accent** | `#0F766E` | Deep teal badge highlighting two-way skill matches. |
| **Success** | `#15803D` | Green status pills for `Accepted` and `Completed` swaps. |
| **Warning** | `#B45309` | Amber status pills for `Pending` requests. |
| **Error / Danger** | `#B91C1C` | Red for `Rejected`/`Cancelled` states, form errors, and `Ban` actions. |

---

## 5. Buttons & Interactive States
- **Primary Button (Terracotta):** Used for the single main action on a screen or card (e.g., *Request Swap*, *Accept*).
- **Secondary Button (Outlined White):** Used for supporting actions (e.g., *Cancel*, *View Profile*, *Filter Reset*).
- **All 6 States Defined:**
  - *Default:* Clear fill or border with high-contrast label.
  - *Hover:* Darkens primary fill (`#9A3412`) or tints secondary background (`#F3EFE8`).
  - *Keyboard Focus:* Crisp `2px` dark outline around the button so keyboard users never lose their place.
  - *Pressed:* Slight `98%` scale press for tactile feedback.
  - *Disabled:* Faded to `50%` opacity with a non-clickable cursor.
  - *Loading:* Displays a small spinner and clear label (e.g., *"Sending..."*) while saving.

---

## 6. Icons, Imagery & Layout
- **Icons:** Clean, single-weight outline icons (`2px` stroke). Emoji are never used as interface buttons or navigation icons.
- **Imagery:** Natural-light profile photos cropped into `48×48px` circles, paired with simple line illustrations for empty states.
- **Layout & Responsiveness:** Content sits inside a centered `1200px` container with a `64px` sticky top navigation bar. The skill discovery grid adapts from **3 columns on desktop**, to **2 columns on tablet**, to **1 column on mobile**.

---

## 7. Accessibility & Interaction Standards
- **Keyboard & Focus:** Every button, filter, modal, and form field is reachable via `Tab`, with `Escape` closing open modals.
- **Touch Targets:** Buttons and interactive controls meet a `44×44px` minimum comfortable tap size on mobile.
- **Clear Feedback:** Forms use visible labels and inline error messages; empty search results show helpful reset actions instead of blank space.
- **Reduced Motion:** Transitions stay brief (`150ms–200ms`) and turn off automatically when a user enables *Reduce Motion* in their OS settings.

---

## 8. Laws of UX Applied
| Principle | Visible Design Decision |
|---|---|
| **Hick's Law** | Discovery filters are kept to 4 clear controls and swap requests to 4 fields so users decide quickly without overwhelm. |
| **Miller's Law** | Each skill card groups information into 4 clean chunks: *Who*, *Teaches*, *Wants*, and *Action*. |
| **Jakob's Law** | Uses familiar marketplace conventions—top search bar, status tabs (`Pending`, `Accepted`, `Completed`), and 1–5 star ratings. |
| **Doherty Threshold** | Fast `150ms` UI transitions and immediate loading indicators keep interactions feeling instantaneous (`<400ms`). |
| **Aesthetic-Usability Effect** | A cohesive, warm visual polish builds immediate trust between strangers arranging 1-on-1 sessions. |

---

## 9. Compact Token Reference
| Token | Value | Role |
|---|---|---|
| `--bg-page` | `#FAF7F2` | Page background |
| `--bg-surface` | `#FFFFFF` | Card & modal background |
| `--text-primary` | `#1C1917` | Main text |
| `--action-primary` | `#C2410C` | Primary CTA |
| `--accent-match` | `#0F766E` | Mutual Match highlight |
| `--type-display` / `--type-body` | `36px` / `16px` | Display headline / Body text |
| `--space-4` / `--radius-lg` | `16px` / `14px` | Standard padding / Card corners |

---

## 10. Unresolved Decisions (`TBD`)
1. **Visual Direction Sign-off (`TBD`):** Approve **"Studio Commons"** (warm terracotta + deep teal) or request an alternative palette.
2. **Logo (`TBD`):** Provide a custom logo file or approve the temporary `⇄ SkillSwap` wordmark.
3. **Dark Mode (`TBD`):** Confirm light-mode-only for the hackathon MVP.
4. **Bonus UI (`TBD`):** Confirm if Smart Match Suggestions, In-App Chat, or Badges are included in scope.
