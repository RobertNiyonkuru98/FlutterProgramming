# MediMatch — 5-Day Build Plan
## Replanned Wednesday 18 November 2026, 21:40
### Deadline: Monday 23 November 23:59 · Submit: **Sunday 22 November**

**This supersedes `Final-Project-Master-Plan.md` and `Final-Project-Assignments.md`.**
Those were built for a 21-day runway starting 2 November. That runway is gone —
16 days passed while the plan sat. The real position: **5 days, 4 weekdays.**

---

## 1. The correction you flagged

Two things were wrong, and only one of them matters now.

**The name.** The app is **MediMatch — "Healthcare Access Companion"** (Rwanda),
not `pharma_finder`. Where the name is baked in and what each fix costs:

| Layer | Current | Fix | Cost |
|---|---|---|---|
| Display name (what reviewers see on the phone) | `android:label="pharma_finder"` | `MediMatch` | **2 min** ✅ do it |
| Dart package | `name: pharma_finder` + 3 imports | `medimatch` | ~10 min ✅ optional |
| `applicationId` / `namespace` | `rw.alu.pharma_finder` | — | **❌ don't.** Breaks Igihozo's Firebase registration, needs a new `google-services.json` + re-added SHA-1. 1–2 h of risk for something no reviewer ever sees |

**The designs.** All 8 screens are in `Assignments/MediMatch/`. They're excellent —
specific, real Rwandan providers, real insurance schemes, real emergency numbers.
That detail is an asset for the report and the demo **provided the seeded data is
labelled as demo data** (see §7).

---

## 2. Screen inventory and ownership

Eight screens. Two per person, matched so nobody is both overloaded and blocked.

| # | Screen | Owner | Load | Build notes |
|---|---|---|---|---|
| 1 | **Welcome Onboarding** | **Robert** | Light | Static. Hero card, 3 feature rows, "Get Started", "Skip for now" |
| 2 | **SignIn & SignUp** | **Igihozo** | **Heavy** | One screen, Phone/Email tabs, `+250` phone field, **Google sign-in**, Guest Explorer. **This screen alone satisfies the two-auth-methods rubric row** |
| 3 | **Select Insurance** | **Robert** | Medium | 7 radio cards + search. Writes the user's plan → **CRUD create/update** |
| 4 | **Location Permission** | **Robert** | Light | Permission explainer + "Use My Current Location" / "Enter Manually" |
| 5 | **Home** | **Deborah** | **Heavy** | Policy card, search field, filter chips, map card, provider cards, SOS banner, bottom nav |
| 6 | **Search Directory** | **Deborah** | **Heavy** | Multi-select insurance, hours, radius, needs filters, result list |
| 7 | **Emergency / SOS** | **Elie** | **Heavy** | GPS readout, CALL 112, services directory (112 / 111 / 3512), First Responder ID, 3 trauma centres, first-aid cards |
| 8 | **Profile Passport** | **Elie** | Medium | Profile header, insurance card, radius slider, two toggles, settings list, logout |

**Shared shell (Robert):** `BottomNavigationBar` with Home / Search / SOS / Profile —
matching the designs exactly. Build this **first**, because four screens hang off it.

---

## 3. Design tokens — sampled from the actual PNGs

Give these to Deborah and Elie tonight so five people produce one app, not five.

| Token | Value | Used for |
|---|---|---|
| `primary` | `#016960` | buttons, active nav, progress bar, selected chips |
| `primaryDark` | `#00645B` | pressed states |
| `primaryTint` | `#D8F7F8` | mint card backgrounds, verified badges |
| `primaryTintAlt` | `#E3F7FA` | selected list rows |
| `lavender` | `#EFF0FD` | insurance icon tiles |
| `lavenderDeep` | `#E6E9FB` | secondary chips |
| `danger` | `#CE5150` | emergency text, SOS |
| `dangerTint` | `#FFDAD6` | emergency banner background |
| `surface` | `#FFFFFF` | cards |
| `background` | `#F7F7FB` | page background |
| `ink` | `#161325` | primary text |
| `muted` | `#6B7280` | secondary text |

Put them in `lib/core/theme/app_theme.dart` as constants plus a
`ThemeData(colorScheme: .fromSeed(seedColor: Color(0xFF016960)))`. **Everything**
reads from that file — no hardcoded colours in screens.

---

## 4. Data model (David — ERD first, then collections)

The brief requires the ERD to exist *before* implementation. Draft it tonight.

| Entity | Key attributes | Relationships |
|---|---|---|
| `users` | uid (PK), name, phone, email, bloodType, allergies, nextOfKinName, nextOfKinPhone, homeArea, searchRadiusKm, createdAt | 1—N `favourites`, 1—1 `user_insurance` |
| `insurance_plans` | planId (PK), name, provider, category | 1—N `user_insurance`, N—N `facilities` via acceptance |
| `user_insurance` | userId (FK), planId (FK), memberPolicyId, validThrough, isPrimary | — |
| `facilities` | facilityId (PK), name, type, area, address, lat, lng, opensAt, closesAt, languages[], phone, rating, isEmergency, traumaLevel, acceptedPlanIds[] | 1—N `favourites` |
| `favourites` | userId (FK), facilityId (FK), createdAt | join table |
| `emergency_contacts` | contactId (PK), label, number, category | seeded: 112, 111, 3512 |
| `first_aid_guides` | guideId (PK), title, priority, steps[] | seeded, read offline |

**Seed data** (David, Thursday): 14 facilities across Remera / Nyagatare / Kicukiro /
Kibagabaga, the 7 insurance plans from the Select Insurance screen, and the 3
emergency numbers. Seeded from the designs so the app looks like the Figma.

**CRUD demonstration mapped to real screens:**

| Operation | Screen | Who demos it in the video |
|---|---|---|
| **Create** | Select Insurance → save plan; Home → favourite a provider | Robert |
| **Read** | Home + Search → facility list from Firestore | Deborah |
| **Update** | Profile → edit name/radius; change insurance plan | Elie |
| **Delete** | Home → remove favourite | Deborah |

---

## 5. Day by day

### Tonight — Wednesday 18 Nov (≈2 hours left)

| Who | Do |
|---|---|
| **Igihozo** | Create the Firebase project. Register Android app with package `rw.alu.pharma_finder` and SHA-1 `CC:38:90:76:13:78:7A:D5:17:97:4C:14:57:75:CE:DE:56:60:FE:64`. Enable **Email/Password** and **Google** |
| **David** | **Draft the ERD** (§4). Commit to `/docs/erd.png` with today's date |
| **Deborah** | `lib/core/theme/app_theme.dart` from §3, then start **Home** — static first, mock data |
| **Elie** | Start **Emergency/SOS** — static layout, hardcoded numbers |
| **Robert** | Set `android:label="MediMatch"`; build the **shared bottom-nav shell**; push. Read `facilities_cubit.dart` |

> **Tonight is about unblocking, not finishing.** If Igihozo's Firebase project
> exists by midnight, auth can land tomorrow. If not, Thursday is lost.

### Thursday 19 — Auth and data

| Who | Do |
|---|---|
| **Igihozo** | **Auth end-to-end**: Phone/Email tabs, register, login, logout, **Google sign-in**. `google_sign_in` is **v7 — a breaking redesign** (singleton, `initialize()` first, auth ≠ authorization). Read the package migration guide, not a blog post |
| **David** | Collections + seed data + **security rules** committed to `firebase/firestore.rules`; denial path tested with a second account, screenshotted |
| **Deborah** | Home wired to David's facility repository — real Firestore data replaces mock |
| **Elie** | SOS complete: 112 dial, services directory, trauma centres list |
| **Robert** | Welcome + Select Insurance + Location screens |

**Thu exit:** a user can register and log in with **both** methods, and Home shows
real Firestore facilities on a phone.

### Friday 20 — Finish, then freeze

| Who | Do |
|---|---|
| **Deborah** | Search Directory with the four filter groups |
| **Elie** | Profile Passport + profile update (CRUD) |
| **Robert** | Wire Select Insurance → Firestore (CRUD create), favourites (create/delete), bottom-nav routing |
| **David** | CRUD complete + ERD↔Firestore reconciliation table for the report |
| **Igihozo** | Auth error states, session persistence, rules hardened |

**⛔ FEATURE FREEZE — Friday 22:00.** Anything unfinished goes to *Known
Limitations*. No new screens after this.

### Saturday 21 — Quality and documentation

| Who | Do |
|---|---|
| **Elie** | `flutter analyze` → **0 issues**, `dart format`, tests green (target: one widget + one unit test per person) |
| **Robert** | Report: overview, functionalities, setup instructions, GitHub link, Known Limitations. **Times New Roman 12pt body / 14pt headings** |
| **David** | ERD section + correspondence table |
| **Igihozo** | Security-rules section + denial screenshots |
| **All** | Record their own 2–3 minute video segment |

### Sunday 22 — Assemble and submit

| Time | Do |
|---|---|
| Morning | Report PDF — filename **`Group#_Final_Project_Submission.pdf`**. Video edited to **10:00–15:00** |
| Midday | Contribution tracker completed |
| Afternoon | Repo + video opened in a **private window, logged out** |
| **Evening** | **SUBMIT** |

### Monday 23 — buffer only. Do not plan work here.

---

## 6. What is already banked

Don't rebuild these — they're done and verified:

- Clean Architecture scaffold, 21 folders, committed and pushed
- Working Cubit template (`entity → state → cubit → screen`) with loading/empty/error
- **1 unit test file (5 cases) + 1 widget test file (2 cases) — the rubric minimum**
- `flutter analyze` → **No issues found!**
- `dart format` → clean
- Debug APK builds; physical TECNO device attached
- SHA-1 extracted and verified

That's four rubric rows (tests, analyze, format, mobile build) already satisfied.

---

## 7. Risks specific to MediMatch

| Risk | Why it bites here | Mitigation |
|---|---|---|
| **Trying for a real map** | The designs show an *illustrated* map, not a live one | **Do not add Google Maps / `google_maps_flutter`.** The Home "Interactive Care Map" and Location screen are styled illustrations. A gradient card with pins costs an hour; a real map SDK costs two days and an API key |
| **Location permissions** | `geolocator` + platform permission config can eat a day | Ship "Enter Location Manually" as the working path; wire real GPS only if Thursday finishes early |
| **Deriving distances** | "0.8 km", "14 min" appear everywhere | Store `distanceKm` on the seeded facility docs. Don't compute geodesics |
| **`google_sign_in` v7** | Breaking redesign vs every tutorial | Igihozo reads the package's own migration guide (already flagged) |
| **Seeded data read as real data** | The designs name real facilities and insurers | Label it in *Known Limitations*: "facility records are seeded demo data for prototype evaluation; they are not live operational data" |
| **The app states Rwandan law** | The Emergency screen says *"Rwandan law mandates emergency trauma triage is provided unconditionally prior to insurance processing"*, and Sign-In says *"Rwanda accepts emergency care irrespective of provider"* | **These are legal claims.** Either cite a source in the report's references, or soften to "emergency care is generally provided before billing is settled". An uncited legal claim is exactly the citation-mismatch risk that zeroes a section |
| **8 screens, 5 days** | Detail per screen is high | Two per person is the ceiling. If Friday slips, cut **first-aid guides** first (they're static content), then the map card |

---

## 8. Definition of done — every screen

1. Runs on the **TECNO**, not Chrome.
2. `flutter analyze` → 0 issues.
3. Loading **and** empty **and** error states exist.
4. Colours come from `app_theme.dart`.
5. A test where a test makes sense.
6. Committed on `feat/<name>/<thing>`, PR'd into `dev`, reviewed.
