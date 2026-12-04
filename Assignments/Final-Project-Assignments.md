# Final Project — Per-Person Assignments
## Robert · Deborah · Elie · David · Igihozo

**Replanned Mon 2 Nov 2026. Deadline Mon 23 Nov. 21 days. Nothing built yet.**
**Submit target: Fri 20 Nov.**

Read `Final-Project-Master-Plan.md` first — gates and dates are there.
Target scope is **7 screens**, not the whole Figma. That decision is deliberate.

---

## Day 1 — Tuesday 3 November

Most of the team can start **without waiting** for the repo. Only Robert's G0
blocks coding; everything else below runs in parallel.

| Person | Today |
|---|---|
| **Robert** | **G0:** check `df -h`, `flutter create`, `flutter run` on a real Android device, `flutter build apk --debug`. Create the GitHub repo, `main` + `dev` branches, invite all four. Post a screenshot of the app on the phone |
| **David** | **Draft the ERD — on paper or in draw.io. No code needed.** The brief requires the ERD to exist *before* implementation, so this starts now |
| **Igihozo** | Create the Firebase project, register the Android app, enable **Email/Password** and **Google** providers. SHA-1 comes once Robert's first build exists |
| **Deborah** | **Screen inventory** from the Part 1 Figma: the 7 target screens, their states (loading / empty / error / populated), and the shared theme tokens (colours, type scale, spacing) |
| **Elie** | Write the test plan: what each widget test and unit test will cover. Set up the `test/` folder structure once the repo exists |

---

## Week 1 — Tue 3 – Sun 8 Nov: gates

**Exit condition on Sunday:** a user can register, log in, log out (both methods)
and see one real Firestore-backed screen — on a phone.

### Robert
- [ ] **G0** (Tue 3): mobile build proven, repo created, branches, `CONTRIBUTING.md`
- [ ] Choose **Cubit** as the state management approach; write the one-line reason in the README
- [ ] **G1** (Thu 5–Fri 6): Clean Architecture folders — `lib/core/`, `lib/features/<feature>/{data,domain,presentation}/`
- [ ] Prove the pattern with **one** screen reading from a Cubit — this is the template everyone copies
- [ ] Review every PR; keep `main` green

### David
- [ ] **ERD complete by Thu 6** — entities, attributes, relationships, PKs, FKs. Commit to `/docs/erd.png` **with a date** (that timestamp proves it preceded implementation)
- [ ] Create Firestore collections matching the ERD (with Igihozo)
- [ ] Seed 8–10 realistic facilities so screens have real data
- [ ] Repository classes for reading facilities

Minimum entities:

| Entity | Key attributes | Relationships |
|---|---|---|
| `User` | uid (PK), email, displayName, authProvider, createdAt | 1—N `Report`, 1—N `Favourite` |
| `Facility` | facilityId (PK), name, type, location, openingHours, isEmergencyReady | 1—N `StockItem`, 1—N `Report` |
| `InsurancePlan` | planId (PK), name, provider | N—N `Facility` via `FacilityAcceptance` |
| `FacilityAcceptance` | facilityId (FK), planId (FK) | join table — answers "does this take my cover?" |
| `StockItem` | stockId (PK), facilityId (FK), medicationName, inStock, updatedAt | N—1 `Facility` |
| `Report` | reportId (PK), userId (FK), facilityId (FK), content, createdAt, updatedAt | N—1 `User`, N—1 `Facility` |
| `Favourite` | userId (FK), facilityId (FK) | join table |
| `EmergencyContact` | contactId (PK), label, number, category | — |

### Igihozo
- [ ] Firebase project + Android app registered
- [ ] **Add debug AND release SHA-1** — this is the single most common cause of Google Sign-In failing two days before submission
- [ ] Both auth providers enabled
- [ ] **Security rules written and committed** to `firebase/firestore.rules` — not only in the console:

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /facilities/{id} {
      allow read: if request.auth != null;
      allow write: if false;            // seeded via console only
    }
    match /facilities/{id}/{sub=**} {
      allow read: if request.auth != null;
      allow write: if false;
    }
    match /reports/{id} {
      allow read: if request.auth != null;
      allow create: if request.auth != null
                    && request.resource.data.userId == request.auth.uid;
      allow update, delete: if request.auth != null
                    && resource.data.userId == request.auth.uid;
    }
    match /users/{uid} {
      allow read, write: if request.auth != null && request.auth.uid == uid;
    }
  }
}
```

- [ ] **G3** (Sat 7–Sun 8): register, login, logout — email/password **and** Google, on a phone
- [ ] Test the denial path: sign in as user B, try to edit user A's report, confirm rejection. **Screenshot it** for the report

### Deborah
- [ ] Screen inventory committed
- [ ] **Shared theme file** `lib/core/theme/` — colours, text styles, spacing, radius, taken from Figma. One source of truth so five people produce a consistent app
- [ ] **Discovery** and **Facility detail** screens as stateless widgets with mock data
- [ ] Hand the theme to Elie so the emergency/report screens match

### Elie
- [ ] Test harness in place: **one passing widget test** and **one passing unit test**, written while the app is still trivial — retrofitting tests onto a finished app is how teams run out of time
- [ ] Add to `CONTRIBUTING.md`: tests pass and `flutter analyze` clean before merge
- [ ] **Emergency** and **Submit report** screens as stateless widgets with mock data

---

## Week 2 — Mon 9 – Sun 15 Nov: features

Everyone inside the locked scaffold. PRs into `dev`, reviewed by Robert.

| Person | Deliverables |
|---|---|
| **Robert** | Wire Firestore into every screen; own the Cubit state flows; review all PRs; start the report skeleton |
| **David** | **Full CRUD** on `Report` (create, read, update, delete) and on `Profile`; read layer for facilities and stock |
| **Igihozo** | Session persistence, auth error states (wrong password, cancelled Google flow), security rules hardened, denial screenshots captured |
| **Deborah** | Discovery: search, filter by accepted insurance, facility detail with hours + stock. Empty/loading/error states |
| **Elie** | Submit-report flow wired to David's CRUD; emergency screen with real numbers; tests for every new screen |

**⛔ FEATURE FREEZE — Friday 13 November.**
After this, fixes only. No new screens, no new features. Anything unfinished goes
into *Known Limitations*.

**Quality gate, Sat 14 – Sun 15:** `flutter analyze` = 0, `dart format`, full test
suite green, mobile build verified.

---

## Week 3 — Mon 16 – Fri 20 Nov: submission pack

| Date | Who | What |
|---|---|---|
| **Mon 16** | Robert | Report: overview, functionalities, setup instructions, GitHub link, Known Limitations. **Times New Roman 12pt body, 14pt headings** |
| **Mon 16** | David | ERD section + ERD↔Firestore correspondence table |
| **Mon 16** | Igihozo | Security rules section with the denial screenshots |
| **Mon 16** | Elie | Testing section with real `flutter test` / `flutter analyze` output |
| **Tue 17** | Robert | Assemble PDF; filename **`Group#_Final_Project_Submission.pdf`** |
| **Wed 18** | All | **Record demo video segments** (2–3 min each, ~12 min total). Robert edits |
| **Thu 19** | Robert | Contribution tracker completed; repo + video access tested in a private browser window |
| **Thu 19** | All | Rehearse the five live-demo questions |
| **Fri 20** | Robert | **SUBMIT** |

**Video segments** — no team introductions, straight into the app:
- **Igihozo** — register by email, log in, log out, sign in with Google; then the rules-denial demo
- **David** — create a report in the app, show it in the Firestore console, edit it, delete it. Split screen
- **Deborah** — discovery: search, filter by cover, open a facility, check stock
- **Elie** — emergency screen, then run `flutter test` and `flutter analyze` on camera
- **Robert** — architecture and state management, then the ERD ↔ Firestore walkthrough

---

## Ready-to-send messages

### To the group

> Guys — quick reality check on the final project. **Deadline is Mon 23 Nov. That's 21 days from today, and we have not written a single line of the app yet.** We're submitting Fri 20 Nov, so that we have a buffer.
>
> One decision up front: we are **not** implementing the whole Figma. We're building **7 screens** properly — auth, discovery, facility detail, emergency, submit-report, profile. The brief doesn't specify a screen count; that was Part 1's rubric. A tight working app beats ten half-wired screens, and we list the rest under Known Limitations.
>
> Week 1 isn't screens — it's removing blockers. Robert proves the mobile build works on a phone **tomorrow**, then we lock the folder structure and the ERD before anyone writes features. That's the mistake we made with the interviews: we left the thing that could fail for last, and it failed.
>
> Two things score **zero** if we get them wrong: it must run as a **mobile app** (web/Chrome = zero), and the **contribution tracker** must be submitted (missing = not graded at all).
>
> Daily 10-minute check-in at 21:00. Bring: what I finished, what's next, what's blocked.

### To David

> David — **ERD + Firestore + CRUD**. Start the ERD **today**, on paper if you like — the brief requires it to exist *before* we create any collection, and the report has to show it did. I've put a starting entity list in `Final-Project-Assignments.md` (User, Facility, InsurancePlan, FacilityAcceptance, StockItem, Report, Favourite, EmergencyContact). You know the domain — you did three of the interviews. ERD committed to `/docs/erd.png` by **Thu 6 Nov**. You'll demo CRUD in the video with the Firebase console next to the app.

### To Igihozo

> Igihozo — **Firebase + both auth methods + security rules**. Create the Firebase project and register the Android app **now**, and add the debug **and** release **SHA-1** fingerprints as soon as Robert's first build exists — that's what usually breaks Google Sign-In two days before submission. Both providers on, rules committed as a file in the repo, and screenshot a second account being **denied** — the report needs that evidence. Auth working end-to-end by **Sun 8 Nov**.

### To Deborah

> Deborah — **discovery + facility detail**, plus the shared theme. Start with the screen inventory and the theme file from the Part 1 Figma so the rest of us don't drift visually. First two screens with mock data by **Sun 8 Nov** — no Firestore yet, that's David's layer, wired in week 2. Feature freeze is **Fri 13 Nov**, so plan to be done by then.

### To Elie

> Elie — **emergency + submit-report screens, and you own the quality gate**: `flutter analyze` at zero and the test suite green. Set up the test harness **this week** while the app is still small — one widget test and one unit test passing by Sunday. Retrofitting tests onto a finished app is how people run out of time. You'll also run `flutter test` on camera for the video.

---

## Rules of engagement

1. **Never `flutter run -d chrome`.** Mobile only, always.
2. **No `setState()` for state management.** Reviewers will grep for it.
3. **No direct pushes to `main`.** `main` must always build.
4. **Descriptive commits** — `feat(auth): add Google sign-in`, not `update`.
5. **Every merge: `flutter analyze` clean, tests passing.**
6. **Blocked? Say it at the 21:00 check-in** — not the day before submission.
7. **Contribution tracker updated weekly**, not rebuilt from git logs at the end.
8. **Feature freeze Friday 13 November.** Unfinished work goes to Known Limitations, not into the build.
