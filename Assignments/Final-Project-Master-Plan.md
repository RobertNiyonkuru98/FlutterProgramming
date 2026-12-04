# Final Project — Mobile App Build (Flutter + Firebase)
## Master Plan · Team of 5 · Robert · Deborah · Elie · David · Igihozo

**Replanned Monday 2 November 2026, 20:13.**
**Deadline: Monday 23 November 2026.**
**Runway: 21 days. Nothing has been built yet.**

The earlier 8-week version of this plan assumed a start in late September. That
is gone. This is the real plan.

---

## 1. The honest position

| | |
|---|---|
| Days to deadline | **21** |
| Working days | **15** (3 weekends included) |
| Team | 5 students, all carrying other end-of-semester assignments |
| Code written so far | **none** — no Flutter project, no Firebase project |

This is achievable. It is **not** achievable if we try to implement every screen
from the Part 1 Figma.

### The single most important decision: scope

Read the Part 2 brief carefully — it says *"Implement your Figma prototype in
Flutter, maintaining visual consistency"*. **It does not specify a screen count.**
The "10+ screens" requirement belonged to Part 1's rubric, not this one.

So we implement **the primary flow end-to-end and properly**, and we are honest
in the report's *Known Limitations* about what we did not build. A tight, working,
tested, well-documented app scores better than ten half-wired screens.

**Target scope — 7 screens, all real:**

1. **Register** — email/password + Google
2. **Login** — email/password + Google
3. **Discovery** — list of facilities, search, filter by accepted insurance
4. **Facility detail** — opening hours, accepted plans, stock status
5. **Emergency** — emergency numbers, nearest open facilities
6. **Submit report** — create / edit / delete a stock or availability report (CRUD)
7. **Profile** — view and edit your own details (CRUD), logout

**Explicitly out of scope** (state it in Known Limitations): admin back-office,
push notifications, offline caching, maps/navigation, in-app payments, chat.

If we finish early, we add screens. We do **not** start with a wider scope and
hope to cut later — that is how Part 1 lost its competitor analysis.

---

## 2. What went wrong in Part 1, and the rule that fixes it

| What happened | Consequence |
|---|---|
| Interviews scheduled **last** | Everything downstream gated on them; they landed in the final hours |
| Competitor analysis never started | 3 points gone outright |
| Work concentrated on one person | A solo fallback had to be written for the final day |

**Root cause: sequencing.** The riskiest, most environment-dependent task was
left until the end.

**The rule for Part 2:**

> The thing most likely to fail, and most dependent on the environment or other
> people, gets done **first** — before anything that depends on it, and before
> anything comfortable.

Here that is **getting a Flutter app running on a real phone**. Not the Figma
screens, not the BLoC structure — the "does the Android toolchain work on this
laptop" question. If it's broken, it must break on **day 2**, not day 18.

---

## 3. The two ways this scores zero

| Trap | What the brief says | Countermeasure |
|---|---|---|
| **Running it as a web build** | "Web, desktop, and Chrome builds will receive zero." | Never `flutter run -d chrome`. Gate G0 proves a **mobile** build on day 2 |
| **No contribution tracker** | "Failure to submit the completed contribution tracker will result in the group assignment not being graded." | Owned by Robert, filled **as we go**, submitted Thu 19 Nov |

---

## 4. Gates and dates

Nobody starts work behind a closed gate. Dates are real.

```
G0  MOBILE BUILD PROVEN      TUE 3 - WED 4 NOV      Robert      BLOCKING
    flutter create; runs on a real Android device or emulator;
    repo + branches created; Firebase project created with SHA-1.
    Nothing else starts until a hello-world app is on a phone screen.

G1  ARCHITECTURE LOCKED      THU 5 - FRI 6 NOV      Robert + David
    ERD drafted. Clean-Architecture folders. Cubit chosen and proven
    on ONE screen. Branch naming agreed. Everyone reads CONTRIBUTING.md.

G2  FIREBASE LIVE            THU 5 - SAT 7 NOV      Igihozo + David
    Firestore collections match the ERD; security rules committed;
    denial path tested with a second account; sample data seeded.

G3  AUTH END-TO-END          SAT 7 - SUN 8 NOV      Igihozo     BLOCKING
    Register, login, logout. Email/password AND Google. On a phone.

=== WEEK 1 EXIT (Sun 8 Nov): a user can register, log in, log out, and see
    one real Firestore-backed screen on a phone. ===

G4  FEATURE COMPLETE         FRI 13 NOV             All         FREEZE
    All 7 target screens implemented. CRUD working through the UI.
    After this: fixes only. No new features, no new screens.

G5  QUALITY GATE             SAT 14 - SUN 15 NOV    Elie
    flutter analyze = 0 issues. dart format run. All tests pass.
    Mobile build green on a clean run.

G6  SUBMISSION PACK          MON 16 - THU 19 NOV    Robert      BLOCKING
    Report PDF, demo video, contribution tracker, repo access verified.

SUBMIT                        FRI 20 NOV            (3 days of buffer)
DEADLINE                      MON 23 NOV
```

**Why the buffer matters:** the demo video will need re-recording. Something
always breaks in editing. Week 3 has to absorb that, and the only way is to
submit on the Friday.

---

## 5. Roles

Each person owns a vertical slice they can finish and defend on camera.

| Person | Owns | Presents in video |
|---|---|---|
| **Robert** | Architecture, Cubit/state management, integration, code review, **report**, **demo video**, **contribution tracker** | Architecture + state management + ERD↔Firestore walkthrough |
| **David** | **ERD**, Firestore data layer, **CRUD** on reports and profile | ERD ↔ Firestore, CRUD with live console |
| **Igihozo** | **Firebase setup**, **both auth methods**, **security rules** | Both auth flows + rules denial demo |
| **Deborah** | **Discovery + facility detail** screens; shared theme tokens | Discovery: search, filter by cover, facility detail |
| **Elie** | **Emergency + submit-report** screens; **quality gate** (tests, analyze, format) | Emergency flow + `flutter test` / `flutter analyze` on camera |

**Rule:** each person writes the tests for their own layer. Elie owns the *gate*,
not all the tests. The brief requires at least one widget and one unit test — we
aim for one of each **per person**, because the report has a "testing performed
and results" section that a single token test will not fill.

---

## 6. Risk register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| **Android toolchain / disk space on Robert's laptop** | **High** — C: ~30 GB free; Flutter + Android SDK + Gradle + emulator image can take 20–40 GB | Blocks everything | Check `df -h` on **day 1**. Strongly prefer a **physical Android phone** over the emulator: faster, less disk, and the brief wants mobile anyway. `flutter clean` between builds |
| Scope creep — trying to build all Figma screens | **High** — it's the natural instinct | Nothing finishes | The 7-screen target above; freeze Fri 13 Nov; anything extra goes to Known Limitations |
| Google Sign-In fails on Android | High — the classic missing SHA-1 | Blocks G3 | Register debug **and** release SHA-1 in Firebase on day 2, before auth work begins |
| Five devs, one repo, divergent structure | High | Days of merge pain | G1 locks folders before anyone codes; Robert reviews every PR |
| `setState()` creeps in | Medium — it's the reflex | Explicit rubric breach | Review checklist item; `grep -rn "setState(" lib/` before every merge |
| Firestore rules left open | Medium | Rubric explicitly assesses this | Igihozo owns rules; test a denied request with a second account |
| Someone goes quiet | Medium — happened in Part 1 | Tracker fails → not graded | Monday stand-up, visible weekly deliverable. Escalate in week 2, not week 4 |
| Other assignments collide in week 3 | High | Report/video rushed | Technical work is **front-loaded** into weeks 1–2. Week 3 is docs, which can be done at night |

---

## 7. Cadence

- **Daily, 10 minutes, 21:00:** what I finished, what's next, what's blocked.
  Twenty-one days does not allow weekly-only syncs.
- **Every merge:** PR into `dev`, reviewed by Robert, descriptive message.
  Commit daily — the git history is graded evidence of individual contribution.
- **No direct pushes to `main`.** `main` is what we submit; it must always run.
- **The contribution tracker is updated weekly**, not reconstructed at the end
  from git logs.

---

## 8. Definition of done — for every task

1. Runs on a **mobile device or emulator**, never Chrome.
2. `flutter analyze` reports **zero** issues.
3. `dart format` run.
4. Test written where a test makes sense.
5. Committed on a feature branch, merged into `dev` via a reviewed PR.
6. Ticked on `Final-Project-REQUIREMENTS-CHECKLIST.md`.

---

## 9. The safety net

If everything goes wrong, what is the smallest thing we can still submit on
23 November and pass?

**Minimum viable submission (must be true by Sun 8 Nov, then never regress):**
- App runs on a phone
- Both auth methods work
- One Firestore-backed screen with real data
- One create and one delete operation working
- One widget test + one unit test passing
- `flutter analyze` clean
- Report with ERD, security rules, testing, setup instructions
- Contribution tracker
- Demo video ≥10 minutes

If that list is true, we cannot be failed for incompleteness — only marked down
for scope. Everything above it is upside.

---

## Companion documents

- **`Final-Project-REQUIREMENTS-CHECKLIST.md`** — every checkable requirement,
  as a gate table. Tick it weekly; unticked rows are the grade.
- **`Final-Project-Assignments.md`** — per-person tasks by date, with
  ready-to-send messages.
