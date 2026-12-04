# CampusCare — Build Workout (live status)
### Updated Saturday 07 November, 13:15. Deadline Saturday 07 November, 23:59.

<div class="meta">
<b>Time remaining:</b>&nbsp; ~10h 45m.<br>
<b>Your folder:</b>&nbsp; <code>C:\Users\Richter Richard NAHO\TonyRobert98\CampusCare\campus_incident</code><br>
<b>Done so far:</b>&nbsp; Firebase connected · Firestore database created · <b>security rules deployed and live</b> · Cloudinary configured · palette applied · <code>flutter analyze</code> clean · 22/22 tests
</div>

---

## ⚠️ Where you are, right now

| Phase | State |
|---|---|
| **0** · Firebase project + Auth + Firestore + rules | ✅ **done** — rules compiled and released to `cloud.firestore` |
| **1** · Cloudinary preset | ✅ configured |
| **2** · Vertical slice | **← you are here** |
| **3** · Demo video | not started |
| **4** · Technical report | not started |
| **5** · Submit | not started |

**One verification pass stands between you and a working app.** Do it in this order:

1. **Sign out and sign in again** with the account you already created. Its profile write failed the first time because the database did not exist yet; `AuthService._loadProfile` self-heals and re-creates the profile on the next sign-in.
2. Firestore → `users` → a document with `role: "student"` should now exist. **Do not create a second account.**
3. Submit a report **with a photo** → `photoUrls` should hold a `cloudinary.com` URL.
4. Register the staff account → Firestore → set `role: "staff"` and `department` → **sign out, sign in** (the role is read at sign-in).
5. Staff Queue → move the report to **In Progress** → timeline should now hold 2 entries.
6. **Rules Playground** → student uid + `{"status":"resolved"}` → **Denied**; staff uid → **Allowed**. Record it.

When 1–6 pass, stop reading and go to Phase 3. **The video cannot wait; the report can.**

---

## Changed since the first version of this doc

| Change | Detail |
|---|---|
| **Storage is Cloudinary, not Firebase** | Firebase Storage needs the paid Blaze plan. Instructor permitted an alternative; swapped behind `StorageService` — one class + one config file. |
| **No billing needed anywhere** | Auth, Firestore and Cloudinary are all free tier. |
| **Palette replaced** | The original violet tracked your sample screens too closely. Now **Petrol & Terracotta** (`#2A5C6B` / `#C75B39`), deliberately outside the red/amber/green status scale so brand never reads as status. |
| **`firebase.json` rules path fixed** | It pointed at `firestore.rules` in the project root; the file lives at `firebase/firestore.rules`. Fixed, deployed, verified. |
| **Stray `flutter_build/` removed** | Was making `flutter analyze` lint a generated file. Excludes added so it cannot recur. |

### If something is still on fire

The account question, answered: **Authentication → Users** holds the login account; **Firestore → `users`** holds the profile document. If the profile is missing, do not re-register — sign in again and the app writes it.

---

## The order matters: video BEFORE report

The previous plan had the report on Friday morning and the video after. That was wrong for this situation, and here is why:

- The **video** needs a working app, a functioning emulator, and energy. If anything fails, it is the hardest thing to recover at 11pm.
- The **report** is text. It can be written while exhausted, in a quiet hour, with no dependencies on the app at all.
- Missing video = **not graded**. A rushed report = a few lost marks. Those are not equal risks.

So: prove the app → **record the video while it is fresh** → then write the report.

---

## ⏱️ Saturday, hour by hour

| Time | Phase | Goal |
|---|---|---|
| 13:15–14:00 | **2** | The six-step verification pass above |
| 14:00–14:30 | **2b** | Screenshots — all ten, in one pass |
| 14:30–16:30 | **3** | **Record the 7–10 min video** |
| 16:30–17:15 | break | Eat properly. You write better after. |
| 17:15–20:30 | **4** | Technical report |
| 20:30–21:15 | **4b** | PDF export, naming, links |
| 21:15–21:45 | **5** | Final checklist + submit |
| 21:45–23:59 | buffer | Genuine emergencies only |

Submitting at 21:45 leaves two hours of safety net. Do not aim for 23:59.

---

# PHASE 0 — Firebase (60 min)

### 0.1 Create the project
console.firebase.google.com → **Add project** → name `campuscare` → **turn Google Analytics off** (faster, not needed).

Write down the project ID (e.g. `campuscare-4f2a1`).

### 0.2 Register the Android app
**Add app → Android**
- Package name: `com.campuscare.campus_incident` ← must match exactly
- Nickname: `CampusCare`
- SHA-1: **skip**. Email/password does not need it. Do **not** add Google Sign-In today.

### 0.3 Enable Email/Password
**Build → Authentication → Get started → Sign-in method → Email/Password → Enable → Save.**

### 0.4 Create Firestore
**Build → Firestore Database → Create database**
- Location: nearest (e.g. `eur3`). Permanent, but irrelevant to grading.
- Mode: **production mode** (you deploy real rules next).

**Do NOT open Storage.** You are not using it.

### 0.5 Install CLIs and configure
```bash
npm install -g firebase-tools
firebase login
dart pub global activate flutterfire_cli
```

```bash
cd "/c/Users/Richter Richard NAHO/TonyRobert98/CampusCare/campus_incident"
flutterfire configure --project=<your-project-id>
```
Select **Android only** when asked.

**Verify — this must print `0`:**
```bash
grep -c REPLACE_WITH_FLUTTERFIRE_CONFIGURE lib/firebase_options.dart
```
Anything else means the file was not replaced.

### 0.6 Deploy the rules
```bash
firebase deploy --project <your-project-id> --only firestore:rules
```
Expect `✔ Deploy complete!`.

> `firebase/storage.rules` is still in the repo on purpose — it documents the design if Storage were available. It is no longer referenced by `firebase.json`, so do not try to deploy it.

### 0.7 ⛔ GATE A
```bash
flutter emulators --launch <your_emulator_id>
flutter run
```
**Pass:** the CampusCare **login screen** on the emulator — not the "not configured" screen.

---

# PHASE 1 — Cloudinary (20 min)

### 1.1 Account
Sign up at **cloudinary.com** (free). No card.

### 1.2 Create an UNSIGNED upload preset
**Settings (gear) → Upload → Upload presets → Add upload preset**

- **Signing Mode: Unsigned** ← the single most important setting. Signed presets will return HTTP 401 from the app.
- Preset name: `campuscare_unsigned`
- Folder: `campuscare`
- (Optional) Incoming transformation: limit to `w_1280,c_limit` and format jpg
- Save

### 1.3 Paste the two values
Open `lib/core/cloud_config.dart` and replace:

```dart
static const String cloudName = 'REPLACE_WITH_CLOUD_NAME';     // dashboard home page
static const String uploadPreset = 'REPLACE_WITH_UNSIGNED_PRESET';  // campuscare_unsigned
```

`cloudName` is on the Cloudinary dashboard home, e.g. `dxyz1234`.

### 1.4 ⛔ GATE B
```bash
flutter run
```
Go to **Report an Issue → Add → Choose from gallery → Submit**. If the submit succeeds and a photo appears on the report, Cloudinary is working.

If it says *"Photo storage is not configured"*, the constants were not replaced. If it says *HTTP 401*, the preset is Signed, not Unsigned.

---

# PHASE 2 — Prove it, and capture everything (55 min)

Do this in one pass, **and take the screenshots as you go** — you will need them for the report and you do not want to set all this up twice.

### 2.1 Student account
Register: `Amina Hassan`, `BSCS-2026-014`, `amina@campus.edu`, `Campus12345`.

**First** deliberately submit with a mismatched password to see the validation error — screenshot it (you need that image), then fix and register.

### 2.2 Submit a report
Category **Water** · Title `Water shortage in Block B` · Description `There has been no water supply on the second floor since this morning. Students cannot wash or refill bottles.` · Location `Block B - Room 204` · one photo from the gallery.

Verify in Firestore → `reports`: `status: "submitted"`, `category: "water"`, `photoUrls` holds a **cloudinary.com** URL, `timeline` has 1 entry.

### 2.3 Staff account
Sign out → register `Daniel Okoro`, `staff@campus.edu`, `Campus12345`.
In Firestore → `users` → that uid: `role = "staff"`, `department = "Facilities"`.
**Sign out and back in** (the role is read at sign-in).

### 2.4 Staff update
Staff Queue → open the report → **Update Status → In Progress** → note `Facilities team dispatched. Plumber on site.` → Update Report.

Verify the chip is blue, `timeline` has **2** entries, `staffNotes` is set.

### 2.5 ⛔ GATE C — the access-control proof
**Do not use the Firestore data editor.** It runs with admin privileges and **bypasses rules**, so a student edit there would succeed and prove nothing.

Use **Firestore → Rules → Rules Playground**:

1. Location `reports/<real report id>`, operation **update**
2. Authenticated, UID = **Amina's uid**, payload `{"status": "resolved"}` → **Denied** ✔
3. UID = **staff uid** → **Allowed** ✔

**Screen-record this now** — it is 30 seconds of your video, and the most convincing thing in it.

### 2.6 Screenshot list (capture in this same session)

1. Login screen
2. Register with the password-mismatch error
3. Report form: category selected, photo attached
4. Home dashboard with stat cards
5. My Reports with a status filter active
6. Incident details with the 2-entry timeline
7. Staff queue
8. Rules Playground showing **Denied**
9. Firestore `reports` document (your schema)
10. Terminal: `flutter test` → "All tests passed!"

---

# PHASE 3 — Record the video (90 min). Do this before the report.

7–10 minutes. **Have both accounts and the In Progress report ready before you hit record.** Never create accounts on camera.

| Time | Show | Say |
|---|---|---|
| 0:00–0:40 | Login screen | The problem, what CampusCare does |
| 0:40–1:40 | `lib/` tree in your IDE | Three layers, one-direction rule, Cubit not `setState` |
| 1:40–2:40 | Register, show a validation error first | Firebase Auth, validation, friendly errors |
| 2:40–3:50 | Submit report with photo | Category-first form, compression, **Cloudinary upload** |
| 3:50–4:50 | My Reports: search + filter | One query, client-side filtering |
| 4:50–5:30 | Details + timeline | The audit trail |
| 5:30–6:30 | Sign in as staff → Queue → update status | The role workflow |
| 6:30–7:20 | **Rules Playground denied/allowed** | Rules, not the UI, enforce this |
| 7:20–8:20 | Firestore console | The data structure |
| 8:20–9:10 | `flutter test` output | What the 22 tests cover |
| 9:10–10:00 | Camera (or a freeze frame) | Challenges + lessons |

Record the **emulator window**. Test your mic on a 10-second clip before the real take. Upload to YouTube as **unlisted** (or Drive with link-sharing ON) and confirm the link opens in a private browser window.

---

# PHASE 4 — Technical report (3 h)

Nine sections, in this order. Page budget ~6–8 pages plus figures.

| § | Section | Budget | Content |
|---|---|---|---|
| 1 | Introduction | ½ p | The campus reporting problem; 2–3 IEEE citations |
| 2 | Application architecture | 1 p | Three layers, one-direction rule; **Figure 1: architecture diagram** |
| 3 | Firebase data structure | 1 p | `users` + `reports`, denormalised `submittedBy`, array vs subcollection; **Figure 2: schema** |
| 4 | State management | ¾ p | Three cubits, sealed states, why not `setState`, why not Provider |
| 5 | User roles & access control | 1 p | The rules, the three proofs, **console bypasses rules**, custom-claims trade-off; **Figure 3: rules excerpt** |
| 6 | UI/UX decisions | ¾ p | Category-first capture, RAG status colours, empty/loading/error states |
| 7 | Testing strategy | ¾ p | The three test files and what each covers; `flutter test` screenshot |
| 8 | Challenges encountered | ¾ p | **Storage/Blaze → Cloudinary** (see below), plugin-registrant analyze noise, role-on-first-login |
| 9 | Lessons learned | ½ p | Two specific things |
| — | References | — | IEEE, alphabetical |

### The storage substitution — write it up properly, it's worth marks

Do not hide it. Frame it as an engineering decision:

> Firebase Storage now requires the paid Blaze plan for new projects, which was not available for this coursework. With the instructor's approval, incident photographs are hosted on Cloudinary instead. The application architecture is unchanged: the report form uploads an image, receives a public HTTPS URL, and stores that URL in the `photoUrls` array of the Firestore document. Because storage was placed behind a `StorageService` abstraction from the start, the substitution required changes to exactly one class and one configuration file; no screen, Cubit, model or Firestore query was touched. Uploads use a Cloudinary **unsigned upload preset**, which is designed for client-side use and therefore keeps the API secret out of the application binary. The original `firebase/storage.rules` is retained in the repository to document the intended rules had Storage been enabled.

That paragraph is a stronger answer than "we used Firebase Storage" would have been, because it shows you understand abstraction boundaries and provider trade-offs.

---

# PHASE 5 — Submit (30 min)

- [ ] `flutter analyze` clean → screenshot
- [ ] `flutter test` green → screenshot
- [ ] Report exported to **PDF** — a Google Docs link is **explicitly not graded**
- [ ] Filename `RobertNiyonkuru_Assignment2.pdf`
- [ ] Video link set to unlisted/anyone-with-link, tested in a private window
- [ ] GitHub repo **public**, link inside the PDF
- [ ] `firebase/firestore.rules` visible in the repo
- [ ] Submitted by **18:00**, not 23:58

Push first:
```bash
cd "/c/Users/Richter Richard NAHO/TonyRobert98/CampusCare/campus_incident"
git add -A
git commit -m "feat(storage): replace Firebase Storage with Cloudinary behind StorageService"
git commit --allow-empty -m "chore: verify analyze, tests and Android build"
gh repo create campus-incident --public --source=. --remote=origin --push
```

---

## If you run out of time — the priority ladder

Submit in this order of importance. Each line is worth more than everything below it.

1. **A working app that runs on the emulator** (without it, nothing else counts)
2. **A demo video** (missing = not graded)
3. **A PDF report** (missing = not graded)
4. A public GitHub repo with the code
5. The Rules Playground proof
6. Screenshots in the report
7. Polished UI

**Cut without hesitation:** Figma polish, notification/about rows, Google Sign-In, dark mode, animations.

---

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `NOT_FOUND: The database (default) does not exist` | Firestore database never created — a Firebase project is not the same thing as a database | Console → Build → Firestore Database → Create database → production mode |
| `NETWORK_ERROR`: `Error reading rules file firestore.rules` | `firebase.json` rules path is relative to the project root, but the file is in `firebase/` | `"rules": "firebase/firestore.rules"` (note: `flutterfire configure` rewrites `firebase.json` — re-check this after running it) |
| Account exists but no `users` document | The profile write happened before the database existed | sign out and sign in again — `_loadProfile` self-heals. Do not register a second account |
| "Firebase is not configured yet" | placeholders still in `firebase_options.dart` | re-run `flutterfire configure` (§0.5) |
| `permission-denied` on any read | rules not deployed, or not signed in | `firebase deploy --only firestore:rules` |
| "Photo storage is not configured" | `cloud_config.dart` constants untouched | paste cloud name + preset (§1.3) |
| Upload returns **HTTP 401** | preset is **Signed**, not Unsigned | edit the preset in Cloudinary → Signing Mode: Unsigned |
| Upload returns **HTTP 400** | preset name typo, or preset deleted | re-copy the exact preset name |
| Upload hangs / times out | emulator has no internet | cold-boot the emulator; confirm it opens a web page |
| Image shows a broken icon after upload | `photoUrls` empty | check Firestore doc; re-submit |
| Staff queue says "Staff access only" | `role` not `"staff"`, or not re-signed-in | set role, sign out, sign in |
| `flutter analyze` shows issues in `dart_plugin_registrant.dart` | a stray generated folder | we now exclude `flutter_build/**`, `build/**`, `.dart_tool/**` — if it returns, delete any top-level `flutter_build/` |
| Console edit of `status` succeeded as a student | expected — console bypasses rules | use the Rules Playground (§2.5) |

<div class="footer">
<b>CampusCare</b> · Build Workout · live · updated 07 November 2026, 13:15
</div>
