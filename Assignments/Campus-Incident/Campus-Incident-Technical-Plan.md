# Campus Incident Reporting — Technical Plan
### Individual Assignment 2 · Robert Tony MITALI Niyonkuru

<div class="meta">
<b>Stack:</b> Flutter + Firebase Auth + Cloud Firestore + Firebase Storage · <b>State:</b> Cubit (flutter_bloc)<br>
<b>Target:</b> 7 screens · Android/iOS emulator or device only — <b>a browser-only run is not graded</b><br>
<b>Deliverables:</b> GitHub repo + 7–10 min demo video + technical report PDF (APA/IEEE). File naming <code>StudentName_Assignment2</code>.<br>
<b>Planning started:</b> Monday 02 November 2026, 21:30
</div>

---

## 1. What is actually being graded

The app is necessary but not sufficient. Four things each carry marks, and three of them are pass/fail gates.

| Deliverable | Gate? | Marks hinge on |
|---|---|---|
| **Firebase Auth + Firestore + Storage** | **Hard gate** — mandatory | All three services genuinely in use, not stubbed |
| **State management** | **Hard gate** | `setState()` alone is explicitly insufficient → Cubit |
| **Access control** | **Hard gate** | Only staff can update status or reach staff screens — enforced, not just hidden |
| **Runs on emulator/device** | **Hard gate** | Browser-only = not graded |
| **GitHub repo** | Pass/fail | Missing = not graded |
| **Demo video 7–10 min** | Pass/fail | Auth, submit, browse + filter, staff status update |
| **Technical report PDF** | Pass/fail | Google Doc link instead of PDF = **not graded** |

**The report must cover, explicitly:** application architecture · Firebase data structure · state management approach · user roles and access control · UI/UX decisions · testing strategy · challenges encountered · lessons learned. Plus architecture diagrams, workflow screenshots, and justifications of major technical decisions.

---

## 2. Scope — 7 screens

| # | Screen | Who | Why it earns marks |
|---|---|---|---|
| 1 | **Login / Register** | All | Auth integration, form validation, error handling |
| 2 | **Home / Dashboard** | Student | Hero CTA, summary counts, recent reports — UI/UX decisions |
| 3 | **Report an Incident** | Student | Category grid, validation, **photo upload to Storage** |
| 4 | **Browse / My Reports** | Student | Search, status filter chips, list rendering |
| 5 | **Incident Details** | All | **Status timeline**, photo, metadata |
| 6 | **Staff Queue** | **Staff only** | The access-control proof: only staff see or use it |
| 7 | **Profile** | All | Role badge, account info, sign out |

A staff account also reaches a **status update sheet** from screen 5 or 6 — that is the workflow the video must show.

---

## 3. Architecture — three layers, one direction

```
lib/
  core/                      theme, constants, validators, formatters
  models/                    Report, AppUser, enums, StatusEvent
  services/                  auth_service, report_service, storage_service
  cubits/                    auth_cubit, report_cubit, staff_cubit
  screens/                   the 7 screens
  widgets/                   reusable: status_chip, category_tile, report_card, empty_state
```

**The one rule:** the UI never calls Firebase directly. Screens emit events to a Cubit; the Cubit calls a service; the service is the only code that touches `FirebaseFirestore`, `FirebaseAuth` or `FirebaseStorage`.

That is the whole architecture answer, and it is what makes the app testable, explainable, and demonstrable — you can point at a Cubit and say "this is where business logic lives, and here is its unit test."

---

## 4. Firebase data structure

Two top-level collections. No joins, because Firestore has none — that constraint drives the design.

```
users/{uid}
  ├─ uid            string      = auth uid (document id)
  ├─ name           string      "Amina Hassan"
  ├─ email          string
  ├─ role           string      "student" | "staff"      ← the access-control source of truth
  ├─ department     string?     "Facilities"  (staff only)
  ├─ studentId      string?
  └─ createdAt      timestamp

reports/{reportId}
  ├─ title          string
  ├─ description    string
  ├─ category       string      "facilities" | "water" | "electricity" | "safety" | "sanitation"
  ├─ location       map         { label, building, room }
  ├─ photoUrls      array<string>   Storage download URLs (0..3)
  ├─ status         string      "submitted" | "inProgress" | "resolved"
  ├─ priority       string?     "low" | "medium" | "high"   (staff set)
  ├─ submittedBy    map         { uid, name }              ← denormalised
  ├─ createdAt      timestamp   FieldValue.serverTimestamp()
  ├─ updatedAt      timestamp
  ├─ resolvedAt     timestamp?
  ├─ staffNotes     string?
  └─ timeline       array<map>  [{ status, at, byUid, byName, note }]
```

### Three decisions worth defending in the report

**Why `submittedBy` is a map, not just a uid.** Firestore has no JOIN. If `reports` held only `submittedByUid`, every list row would need a second read per report to show "Reported by Amina". Denormalising the name into the report makes the list screen one query. The trade-off — a renamed user does not update past reports — is acceptable because name changes are rare and staff-only. *Say this out loud in the report; it is exactly the kind of justified trade-off that earns marks.*

**Why `timeline` is an array of maps, not a subcollection.** It is read only as part of the report detail, always in full, and never queried independently. An array is one document read instead of N. Subcollections are for data you paginate or query separately; this is not that.

**Why `photoUrls` is an array.** The brief says photographs (plural). Uploading first and storing URLs keeps the Firestore document small — Firestore documents are capped at 1 MiB, and base64 images would hit that wall immediately.

### Composite indexes to create
Firestore will throw a link in the console error the first time each query runs. Create them deliberately:
- `reports`: `status` ASC, `createdAt` DESC
- `reports`: `category` ASC, `createdAt` DESC
- `reports`: `submittedBy.uid` ASC, `createdAt` DESC

---

## 5. Security rules — this is the access-control mark

**Hiding a button in Flutter is not access control.** Anyone can call the Firestore API directly with the app's credentials. The rules below are enforced *server-side*, which is the only enforcement that counts. Put this file in the repo at `firebase/firestore.rules`, not only in the console — it is graded evidence.

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {

    function signedIn() {
      return request.auth != null;
    }

    // Reads the caller's role from THEIR OWN user document.
    // A student cannot fake this: the role lives in the database, not in the app.
    function myRole() {
      return get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role;
    }

    function isStaff() {
      return signedIn() && myRole() == 'staff';
    }

    match /users/{uid} {
      allow read: if signedIn();

      // A new account may ONLY create itself as a student.
      allow create: if signedIn()
                    && request.auth.uid == uid
                    && request.resource.data.role == 'student';

      // Nobody can promote themselves: the role must be unchanged.
      allow update: if signedIn()
                    && request.auth.uid == uid
                    && request.resource.data.role == resource.data.role;

      allow delete: if false;
    }

    match /reports/{reportId} {
      allow read: if signedIn();

      // You may only file a report as yourself, and only in the initial state.
      allow create: if signedIn()
                    && request.resource.data.submittedBy.uid == request.auth.uid
                    && request.resource.data.status == 'submitted';

      // Staff may update anything. A student may edit their own report's text,
      // but must not move the status or reassign authorship.
      allow update: if isStaff()
                    || (signedIn()
                        && resource.data.submittedBy.uid == request.auth.uid
                        && request.resource.data.status == resource.data.status
                        && request.resource.data.submittedBy.uid == resource.data.submittedBy.uid);

      allow delete: if false;
    }
  }
}
```

**Three things this rule set proves — have them ready for the demo:**

1. `role` is read from the database, so a tampered client cannot claim to be staff.
2. `create` hard-codes `role == 'student'`, so sign-up cannot mint a staff account.
3. `update` pins the role to its existing value, so no user can escalate themselves later.

**The live proof for the video — and a trap to avoid:** the Firebase console's data editor runs with admin privileges and **bypasses security rules**, so editing a report's `status` there will succeed even for a student. That proves nothing.

Use the **Firestore → Rules → Rules Playground** instead. It simulates a real client request with a chosen auth uid and reports `allowed` / `denied`:

1. Location: `reports/<a real report id>`, operation **update**.
2. Authenticated as the **student** uid, send `{"status": "resolved"}` → **denied**.
3. Same request as the **staff** uid → **allowed**.

That is a ten-second, unambiguous demonstration that the rule — not the UI — is doing the enforcement. Screen-record it.

### Why a `users` document instead of custom claims
Custom claims (`admin.auth().setCustomUserClaims`) need the Admin SDK — a Cloud Function or a trusted server. That is a backend this assignment does not ask for. The `users` document is checkable from rules with one `get()`.

**The honest trade-off to state in the report:** `get()` counts as a document read and is billed, and rules are evaluated per request. Custom claims avoid that read, but require a server to mint them. For a 500-report campus app the extra read is irrelevant; the operational simplicity is worth more. *That paragraph is a strong "justification of a major technical decision".*

---

## 6. Storage — SUPERSEDED (photographs now go to Cloudinary)

> **Update, 06 November.** Firebase Storage requires the paid **Blaze** plan for
> new projects, and the instructor has permitted an equivalent cloud storage
> service. Incident photographs are therefore hosted on **Cloudinary**, using an
> **unsigned upload preset** (designed for client-side uploads, so no API secret
> ships in the app). The architecture is unchanged: upload → receive a public
> HTTPS URL → store it in `photoUrls`. Because storage was already behind
> `StorageService`, the swap touched one class plus one config file.
> `firebase/storage.rules` is retained in the repo to document the original
> design. See §8 (challenges) for the write-up.
>
> _The original Firebase Storage design follows, for reference._

### Original design (not deployed)

```javascript
rules_version = '2';
service firebase.storage {
  match /b/{bucket}/o {
    match /reports/{uid}/{fileName} {
      allow read: if request.auth != null;

      // Only you can write into your own folder, only images, max 5 MB.
      allow write: if request.auth != null
                   && request.auth.uid == uid
                   && request.resource.size < 5 * 1024 * 1024
                   && request.resource.contentType.matches('image/.*');
    }
  }
}
```

Upload path: `reports/{uid}/{millis}.jpg` — so a user can only ever overwrite their own images.

On the client, compress before upload rather than after: `ImagePicker().pickImage(source: ..., imageQuality: 70, maxWidth: 1280)`. A 4 MB phone photo becomes ~300 KB, the upload finishes inside the demo, and the Storage bill stays at zero.

**Validate twice, in two places:** the client checks the file is an image and under 5 MB to give a friendly message; the rules check the same thing because the client cannot be trusted. Say both sentences in the report — it shows you understand defence in depth.

---

## 7. State management — Cubit

**Recommendation: Cubit (`flutter_bloc`).**

Why, specifically for you:

- The assignment explicitly lists Cubit as acceptable, and `setState()` alone is called out as insufficient.
- Your Final Project (deadline Mon 23 Nov) already commits to Cubit. **Learning it once serves both assignments** — that is the single strongest reason.
- Cubit separates state from UI in a way you can point at on camera: `emit(ReportLoaded(reports))`, and the widget rebuilds via `BlocBuilder`.

**Structure:** three cubits, not one.

| Cubit | State | Responsibility |
|---|---|---|
| `AuthCubit` | `AuthInitial / AuthLoading / Authenticated(AppUser) / Unauthenticated / AuthError` | sign in, register, sign out, **load the user's role** |
| `ReportCubit` | `ReportsLoading / ReportsLoaded(list, filter) / ReportsError` | stream reports, search, filter |
| `StaffCubit` | `StaffIdle / StaffSaving / StaffUpdated / StaffError` | change status, write timeline entry |

`AuthCubit` owning the role is the key design point: the app must know whether to show the staff queue, and it must load that from the `users` document immediately after auth — never from anything the user can type.

> If the deadline turns out to be within days rather than weeks, say so and we switch to **Provider/ChangeNotifier**, which you have already shipped once and which is also explicitly allowed. The architecture above does not change — only the `cubits/` folder becomes `providers/`.

---

## 8. Roles and how a staff account exists

Sign-up always produces `role: 'student'` (enforced by rules). A staff account is made once, manually:

1. Register normally in the app with the staff email.
2. In **Firestore → `users` → that uid**, change `role` from `student` to `staff` and add `department`.

Document that step in the README. It is legitimate — the assignment asks for roles and access control, not an admin console — and it is honest. Do **not** build a "become staff" button; that would be a backdoor and would contradict your own rules.

For the demo video, have **two accounts ready before you record**: `amina@campus.edu` (student) and `staff@campus.edu` (staff). Do not create accounts on camera.

---

## 9. Status lifecycle

```
submitted ──► inProgress ──► resolved
    │              │
    └──────────────┴──► (staff may also send back to inProgress)
```

Rules to implement in a pure function so it can be unit-tested:

- Only staff may change status — enforced in rules **and** in the Cubit.
- Every change appends to `timeline`: `{status, at, byUid, byName, note}`.
- Moving to `resolved` sets `resolvedAt` server-side.
- A resolved report cannot silently reopen — staff must pass through `inProgress`. This is a one-line guard and a nice detail to mention.

---

## 10. Testing strategy

The report needs a testing section, so test the parts that are actually testable without a device:

| Layer | Test type | What it proves |
|---|---|---|
| `core/validators.dart` | **Unit** | Title ≥ 6 chars, description ≥ 15, category required, location required. No Firebase needed — pure functions |
| `models/report.dart` | **Unit** | `toMap`/`fromMap` round-trip, timestamp handling |
| `logic/status_machine.dart` | **Unit** | Legal and illegal transitions (`resolved → submitted` rejected) |
| Login form | **Widget** | Submitting empty shows validation errors |
| Report form | **Widget** | Cannot submit without a category |
| Firestore rules | **Emulator** (optional, high value) | A student write to `status` is rejected |

`flutter test` must be green before submission — screenshot it for the report. Rules tests via `firebase emulators:start` are the differentiator if you have a spare evening, but the app is not blocked on them.

---

## 11. Build order — the solo method

The group method (parallelise by screen, one file per owner) does not apply to one person. The bottleneck changes: you cannot parallelise, so **sequence by risk, not by screen**. Firebase and the rules are the only things that can silently cost days.

**Build one vertical slice end-to-end before any polish:**

```
register → role loads → submit report with photo → appears in list → staff logs in → changes status → timeline updates
```

If that path works, everything else is screens. If it does not, no amount of UI helps.

| Stage | What | Gate |
|---|---|---|
| **0** | Firebase project + Android app + `flutterfire configure` + Auth/Email enabled + Firestore + **Storage on Blaze** | App boots and prints a uid |
| **1** | `users` doc written on register; `AuthCubit` exposes role | Role shown on Profile |
| **2** | Report form + Storage upload + Firestore write | A report with a photo exists in the console |
| **3** | List + filter + details + timeline | Student journey complete |
| **4** | Staff queue + status update + rules deployed | **Rules reject a student status write** ← the money gate |
| **5** | Home dashboard, Profile, polish, empty/error states | — |
| **6** | Tests, report, video | — |

---

## 12. Report outline — mapped to the brief

Write it in the brief's order; markers look for the headings.

1. **Introduction** — the campus problem, one paragraph, cited.
2. **Application architecture** — the three layers, the one-direction rule, *Figure 1: architecture diagram*.
3. **Firebase data structure** — schema, *Figure 2: collection diagram*, the denormalisation and array-vs-subcollection trade-offs.
4. **State management approach** — Cubit, the three cubits, why not Provider/BLoC, why not `setState`.
5. **User roles and access control** — the rules file, the three proofs, client-hiding-vs-server-enforcement, custom-claims trade-off.
6. **UI/UX decisions** — category-first capture (one tap to the right form), status colour coding, optimistic vs pessimistic update, empty states.
7. **Testing strategy** — the table in §10, `flutter test` screenshot.
8. **Challenges encountered** — *write these down as they happen.* Candidates: Storage requiring Blaze, composite indexes, the role race on first login, photo compression.
9. **Lessons learned** — two or three specific ones, not platitudes.
10. **References** — IEEE style, including Flutter, Firebase, and `flutter_bloc` docs.

Every claim about *why* is worth more than a claim about *what*. That is what separates a description from a technical report.

---

## 13. Blockers to clear tonight

| # | Blocker | Why it matters | Action |
|---|---|---|---|
| 1 | ~~Firebase Storage needs the Blaze plan~~ | **RESOLVED 06 Nov:** instructor permitted an alternative host. Photographs now go to **Cloudinary** via an unsigned upload preset; the swap is confined to `StorageService` + `cloud_config.dart`. No billing required anywhere in this build | Done — document the substitution in §8 of the report |
| 2 | No Firebase CLI, no FlutterFire CLI | You cannot run `flutterfire configure` | `npm i -g firebase-tools` then `dart pub global activate flutterfire_cli` |
| 3 | `classTasks/test_connection/lib/main.dart` is broken | `MaterialApp` is given a `child:` parameter, which it does not have. The project does not compile | Do **not** copy that file. Copy only its `pubspec` dependency versions and the `Firebase.initializeApp(options:)` + `StreamBuilder<User?>` pattern |
| 4 | Two accounts needed for the video | Creating accounts on camera wastes minutes and risks failure | Register both before recording; promote the staff one in the console |

<div class="footer">
<b>Campus Incident Reporting</b> · Technical Plan · 02 November 2026
</div>
