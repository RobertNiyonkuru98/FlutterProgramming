# Final Project — Requirements Checklist
## Every checkable line in the brief. Tick weekly. Unticked rows are the grade.

Legend: ☐ not started · ◐ in progress · ☑ done · ✗ breached

---

## ⛔ Zero-or-not-graded (check these first, every week)

| | Requirement | Owner | Notes |
|---|---|---|---|
| ☐ | Application runs as a **mobile app** on a physical device **or** mobile emulator | Robert | **"Web, desktop, and Chrome builds will receive zero."** Never `-d chrome` |
| ☐ | **Group Contribution Tracker** copied and completed | Robert | **"Failure to submit the completed contribution tracker will result in the group assignment not being graded."** |
| ☐ | Repository is accessible to reviewers | Robert | Test in a private browser window, not logged in |
| ☐ | Demo video accessible to reviewers | Robert | Same test |
| ☐ | File named `Group#_Final_Project_Submission.pdf` | Robert | Exact pattern |

---

## A. Flutter UI and Architecture

| | Requirement | Owner | Verified by |
|---|---|---|---|
| ☐ | Figma prototype implemented in Flutter | Deborah + Elie | Screen-by-screen comparison against Part 1 Figma |
| ☐ | Visual consistency across screens | Deborah + Elie | Shared theme: colour, type scale, spacing tokens in one file |
| ☐ | Functional navigation between screens | Deborah | Every screen reachable; back navigation works |
| ☐ | Interactive widgets (inputs, filters, buttons, states) | All | Taps do something real, not just navigate |
| ☐ | Advanced state management — **BLoC, Cubit, Riverpod or similar** | Robert | One named library, applied consistently |
| ☐ | **`setState()` not used as the state management approach** | Robert | `grep -rn "setState(" lib/` before every merge |
| ☐ | **Clean Architecture** — separated layers (presentation, data, domain) | Robert | Folder structure visible in the repo |
| ☐ | **No application files sitting directly in `lib/`** | Robert | `lib/` contains folders only, plus `main.dart` |
| ☐ | Widgets focused and reusable; **stateless where appropriate** | All | No 500-line widget files |

---

## B. Database Design and Firebase Integration

| | Requirement | Owner | Verified by |
|---|---|---|---|
| ☐ | **ERD prepared *before* implementation** | David | Screenshot/PDF of the ERD with a date predating the Firestore collections |
| ☐ | ERD includes **entities, attributes, relationships** | David | Every entity the app actually uses |
| ☐ | ERD includes **primary keys and foreign keys** | David | Document IDs as PKs; reference fields as FKs |
| ☐ | Database implemented in **Cloud Firestore** (or RTDB) | David | Live console walkthrough |
| ☐ | **ERD accurately represents the implemented database** | David | Side-by-side: ERD entity ↔ Firestore collection, field ↔ attribute |
| ☐ | **CRUD functional and integrated with the UI** | David | Create/Read/Update/Delete each demonstrated through the app |
| ☐ | **≥2 authentication methods** (e.g. email/password **and** Google) | Igihozo | Both shown in the video |
| ☐ | **Registration, login and logout** implemented | Igihozo | All three, both methods |
| ☐ | **Firebase security rules** configured | Igihozo | Rules committed in the repo, not just set in the console |
| ☐ | Rules **protect user data and prevent unauthorised access** | Igihozo | Demonstrate a second account being denied — screenshots in the report |

---

## C. GitHub Collaboration

| | Requirement | Owner | Verified by |
|---|---|---|---|
| ☐ | **Every team member made meaningful contributions** | All | `git shortlog -sne` shows all five |
| ☐ | **Branches used for feature development** | All | `git branch -a` shows feature branches per person |
| ☐ | **Descriptive commit messages** | All | No "update" / "fix" / "final" |
| ☐ | **Commit regularly** — history shows progress over time | All | Commits spread across the whole period, not one dump |
| ☐ | Git history supports **individual** contribution claims | All | Cross-check against the contribution tracker |

---

## D. Testing and Code Quality

| | Requirement | Owner | Verified by |
|---|---|---|---|
| ☐ | **≥1 widget test** implemented and passing | Elie (gate) | `flutter test` output pasted into the report |
| ☐ | **≥1 unit test** implemented and passing | Elie (gate) | Same |
| ☐ | `dart format` run | Elie | `dart format --set-exit-if-changed .` exits 0 |
| ☐ | `flutter analyze` — **all warnings and issues resolved** | Elie | Output must read "No issues found!" |
| ☐ | Builds and runs on a physical device or mobile emulator | Robert | Re-verified on a clean machine before submission |

---

## Deliverable A — Final Project Report (PDF)

| | Requirement | Owner |
|---|---|---|
| ☐ | Project overview and implemented functionalities | Robert |
| ☐ | **Link to the accessible GitHub repository** | Robert |
| ☐ | **Setup instructions** for building and running the app | Robert |
| ☐ | **ERD** and description of the implemented database architecture | David |
| ☐ | Explanation of **Firebase security rules** and how they protect user data | Igihozo |
| ☐ | **Testing performed and results** | Elie |
| ☐ | **Known Limitations and Future Work** subsection | Robert |
| ☐ | Body text **Times New Roman 12pt** | Robert |
| ☐ | Headings **14pt** | Robert |
| ☐ | Filename **`Group#_Final_Project_Submission.pdf`** | Robert |

---

## Deliverable B — Demo Video (10–15 minutes)

| | Requirement | Owner |
|---|---|---|
| ☐ | Length **10–15 minutes** (not 9, not 16) | Robert |
| ☐ | Major features and navigation demonstrated | All |
| ☐ | **Both authentication methods** and their flows | Igihozo |
| ☐ | **CRUD through the app, with the corresponding changes visible in Firebase** | David — split screen: app on left, Firestore console on right |
| ☐ | App **running on a physical device or mobile emulator** — device frame visible | Robert |
| ☐ | **Every group member presents** an aspect | All |
| ☐ | **No team introductions** — straight into the app | Robert |

---

## Deliverable C — Group Contribution Tracker

| | Requirement | Owner |
|---|---|---|
| ☐ | Copy made of the provided tracker | Robert |
| ☐ | **Every member's contributions documented** | All |
| ☐ | Consistent with the git history (reviewers will compare) | Robert |
| ☐ | Submitted as part of the package | Robert |

---

## Live demonstration readiness

Reviewers will ask these five questions. Rehearse the answers.

| | Question | Who answers |
|---|---|---|
| ☐ | How does the ERD correspond to the implemented Firebase database? | David |
| ☐ | Why is your chosen state management approach appropriate? | Robert |
| ☐ | How do the security rules protect data? | Igihozo |
| ☐ | How does testing validate the application's functionality? | Elie |
| ☐ | How does the GitHub history demonstrate collaboration and individual contributions? | Robert |

---

## Weekly review

Every Friday, count the ☑. Anything ☐ or ✗ becomes Monday's first agenda item.
If a row is still ☐ in **week 3**, tell me — that row is a grade.
