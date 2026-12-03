# Project Info: Skill Swap Platform

## 1. Project Identity
- **Project Name:** Skill Swap Platform
- **One-Sentence Purpose (`Evidence`):** A web application where people exchange skills directly with one another—listing what they can teach and what they want to learn, discovering mutual matches, managing swap requests, and building trust through post-session ratings—without paying for classes.

---

## 2. Problem Statement & Root Cause
- **Problem (`Evidence`):** Many people want to learn practical skills (e.g., guitar, Excel, spoken English, photography, coding) but find professional classes expensive or inaccessible, while almost everyone has a skill they could teach.
- **Root Cause (`Evidence`):** Informal attempts via WhatsApp groups and social media fail because they lack structured search/filtering (skill, level, availability, location), a request state machine (`Pending`, `Accepted`, `Rejected`, `Cancelled`, `Completed`), accountability (ratings/reviews), and moderation/safety controls.

---

## 3. Primary Users, Stakeholders & Workflows
- **Visitor (`Evidence`):** Unauthenticated user; browses public skill listings and landing page.
- **User (`Evidence`):** Registered member; manages profile (`public`/`private`), lists offered & wanted skills with proficiency levels and availability, discovers partners (including mutual matches), sends/receives/manages swap requests, completes sessions, and leaves 1–5 star reviews.
- **Admin (`Evidence`):** Platform moderator; reviews abuse/content reports, warns or bans users, removes inappropriate listings, and views platform statistics (total users, active swaps, completed swaps, popular skills).
- **Core User Journey (`Evidence`):** *Profile (list offered & wanted skills) → Discover (search/filter & spot mutual matches) → Request (propose time & skill pair) → Accept → Complete → Rate.*

---

## 4. MVP Scope, Core Features & Exclusions
### Core MVP Features (`Evidence`)
1. **Auth & Profile:** Email/password signup & login (hashed passwords, client + server validation), bio, optional location, availability schedule, skills offered (with level + description), skills wanted (with desired level), and `public`/`private` profile toggle.
2. **Skill Discovery:** Search by skill name; filter by level, availability, and location; browse by category; highlight **mutual matches** (users who want what you offer and offer what you want).
3. **Swap Request Flow:** Send request (offered skill, wanted skill, proposed time, optional message); enforce state transitions (`Pending` → `Accepted` / `Rejected` / `Cancelled` → `Completed`); incoming/outgoing dashboard; prevent duplicate pending requests for the same user pair and skill pair; enforce business rules (no self-swaps, no offering/wanting same skill at same level, only receiver accepts/rejects, only sender cancels, completed swaps immutable).
4. **Ratings & Feedback:** 1–5 star rating + short review restricted to participants of a `Completed` swap (one review per participant per swap); display average rating and review count on profiles.
5. **Admin & Moderation:** Report user/content; admin dashboard to review reports, ban users (blocking login and hiding from search), remove listings, and view platform stats.
6. **Demo Readiness:** Seed data with ≥10 users and ≥15 skills; README with setup instructions and data model summary; 3–5 minute demo covering Visitor, User, and Admin roles.

### Explicit Exclusions (`Recommendation`)
- Paid transactions or virtual credit/time-coin accounting.
- Real-time video calling (sessions occur off-platform or via user-chosen tools).

---

## 5. Existing Alternatives & Differentiation
- **Informal Social Groups (WhatsApp, Facebook Groups, Craigslist Barter) (`Evidence`):** Free and zero-setup, but lack structured filtering, request status tracking, ratings, and moderation.
- **Time-Banking / Credit Platforms (Simbi, TimeRepublik) (`Evidence`):** Use virtual credits or time-coins for indirect swaps, adding accounting/UX overhead; Skill Swap Platform focuses on direct 1-to-1 skill swaps with mutual-match highlighting.
- **Language-Only Apps (HelloTalk, Tandem) (`Evidence`):** Restricted to language learning; Skill Swap Platform supports general practical skills across categories.
- **Paid Marketplaces (Skillshare, Preply) (`Evidence`):** Require subscriptions or hourly fees; Skill Swap Platform is cashless.

---

## 6. Technical Stack, Constraints & Knowledge Gaps
### Approved Stack (`User decision`)
- **Frontend & Data Format:** HTML, CSS, JavaScript, and JSON.
- **Backend / Persistence (`TBD`):** Need to confirm whether JSON is served/persisted via a lightweight Node.js/Express server (supporting server-side validation, `bcrypt` password hashing, and RBAC) or as a static/browser-only prototype (`localStorage` + seed JSON). *Note:* Problem statement non-functional requirements specify server-side validation and hashed passwords (`bcrypt`), so a lightweight Node.js + JSON file/lowdb backend is `Recommendation` if server-side requirements are strictly enforced.

### Constraints & Gaps (`Evidence`)
- **Performance:** Page responses under 2 seconds under normal load.
- **Security:** Input validation (client + server), password hashing (`bcrypt`), SQL/injection & XSS protection, RBAC enforcement, and hiding private/banned profiles from search.
- **Data Integrity:** Deleting a skill must not break existing swap history.

---

## 7. Data, Privacy, Licensing, Accessibility & Ethical Constraints
- **Privacy (`Evidence`):** Respect `public`/`private` profile visibility; protect email and password hashes; collect only necessary profile fields.
- **Safety & Moderation (`Evidence`):** Report workflow + Admin ban/removal to mitigate spam, harassment, and no-shows.
- **Accessibility (`Recommendation`):** Follow WCAG 2.1 Level AA basics (semantic HTML, keyboard navigation, contrast, clear status/empty states).
- **Fairness (`Evidence`):** Restrict reviews to one per participant per completed swap to reduce retaliatory/fake reviews.

---

## 8. Success Metrics & Hackathon Judging Rubric
### Judging Criteria (`Evidence` — from Problem Statement)
| Criteria | Weight |
|---|---|
| Problem fit and core flow works end to end | 30% |
| Role-based workflows (User and Admin) | 20% |
| Data model quality and validation | 20% |
| UI/UX clarity and responsiveness | 20% |
| Bonus features and polish | 10% |

### MVP Success Metrics (`Evidence`)
- End-to-end completion of *profile → discover → request → accept → complete → rate* across all 3 roles.
- ≥10 seeded users and ≥15 seeded skills ready for a 3–5 minute demo.

---

## 9. User Decisions vs. Remaining `TBD` Items
### User Decisions
- **Tech Stack (`User decision`):** HTML, CSS, JS, and JSON.

### Remaining `TBD` Items (For Prompt 1 / Planning)
1. **Backend Runtime (`TBD` — Owner: User):** Use a lightweight Node.js/Express server reading/writing JSON files (to satisfy server-side validation & `bcrypt` hashing) OR pure client-side HTML/CSS/JS + JSON/`localStorage`?
2. **Visual Direction & Aesthetic (`TBD` — Owner: User):** Desired UI style/feeling (e.g., clean modern SaaS, warm community-focused, playful/vibrant, or minimal).
3. **Bonus Features (`TBD` — Owner: User):** Whether to include any 10%-weight bonus features (e.g., Smart match suggestions, Reputation score, In-app chat, Badges, or Google Calendar sync).
4. **Team, Timeline & Deployment (`TBD` — Owner: User):** Hackathon time limit, team size, and target environment (local demo vs. hosted).

---

## 10. Sources
- Detailed research, market context, competitor analysis, and evidence table: [research.md](file:///d:/Code/Agentic%20Coding/hackathon%20pr/pr%202/research.md)
- Primary problem specification: User-provided *Skill Swap Platform* problem statement.
