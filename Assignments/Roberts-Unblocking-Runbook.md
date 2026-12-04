# Robert's Unblocking Runbook
## Tonight + tomorrow: get five people off zero

**Monday 2 November 2026, 20:13. Deadline 23 November. Submit 20 November.**

You are the gate. Four people cannot start until specific things exist, and each
of those things takes **minutes** — but only you can create them. Do them in this
order. Each step ends with a **handoff**: the exact message to send so that
person starts working the moment you're done.

> **The principle:** in Part 1 everything was blocked on interviews that nobody
> had scheduled. Do not repeat that. Every blocker here is a 10-minute task that
> only needs to be done **first**, not last.

---

## Step 0 — Triage (5 minutes)

Run these before anything else. Two of the four could stop the whole project.

```bash
df -h /c
flutter --version
flutter doctor -v
```

**Read the results:**

| Result | Meaning | Do this |
|---|---|---|
| C: free space **< 25 GB** | Android toolchain needs 20–40 GB | Delete `C:\Games` or Gradle caches (`~/.gradle/caches`), or build on a lab machine. **Say so in the group now** |
| `flutter doctor` shows **Android toolchain ✗** | No SDK / licences | `flutter doctor --android-licenses`, accept all |
| `flutter doctor` shows **no devices** | No phone, no emulator | Plug in an Android phone with USB debugging on — **preferred**. Emulator only as fallback |
| `flutter doctor` shows **Visual Studio ✗** | Irrelevant — that's Windows desktop | Ignore it. We are mobile-only |

**Handoff to the group:**

> Step 0 done. Disk: X GB free. Flutter: X.X.X. Android toolchain: ok / needs fixing. Device: physical phone / emulator. Starting the build now.

---

## Step 1 — Prove the mobile build (G0) · 20 minutes

**This is the single most important task in the whole project.** If the
toolchain is broken, it must break tonight.

```bash
cd "/c/Users/Richter Richard NAHO/TonyRobert98/FlutterProgramming"
flutter create --org rw.alu --project-name pharma_finder pharma_finder
cd pharma_finder

# no Android device attached? launch the emulator first:
flutter emulators                      # lists them
flutter emulators --launch Medium_Phone
flutter devices
flutter run -d <device-id-from-the-list>
```

> **`flutter devices` must list an Android device or emulator.** If it only
> offers Windows, Chrome or Edge, then running it now produces a desktop or web
> build — and **web/desktop scores zero.** Never run until an Android target
> appears in that list.

Let it come up on the **phone**, not Chrome. Confirm you can see the counter app
and tap the button.

```bash
flutter build apk --debug
```

**✅ G0 is proven when:** the app is on a physical phone (or mobile emulator),
and `build apk --debug` finishes with `Built build/app/outputs/.../app-debug.apk`.

### Then immediately extract the SHA-1 for Igihozo

This is the step that blocks him and is the classic reason Google Sign-In fails
two days before submission.

**Two traps, both of which produce a silent empty result:**

1. `keytool` is **not on PATH** on this machine — it ships with the JDK inside
   Android Studio, so use the full path.
2. The keystore path must be a **Windows** path. `$HOME` expands to
   `/c/Users/...` in git-bash, and the JDK **cannot read MSYS paths** — it errors
   with *"Keystore file does not exist"* to stderr, and `grep` then returns
   nothing, so it looks like the command did nothing.

Working command:

```bash
"/c/Program Files/Android/Android Studio/jbr/bin/keytool" -list -v \
  -keystore "C:/Users/Richter Richard NAHO/.android/debug.keystore" \
  -alias androiddebugkey -storepass android -keypass android | grep SHA1
```

If in doubt, convert the path properly: `cygpath -w "$HOME/.android/debug.keystore"`

### The same command in PowerShell

The bash form above **fails in PowerShell**: `/c/...` is an MSYS path it can't
resolve, `\` is not a line continuation there (PowerShell uses a backtick), and
there is no `grep`. Use this single line:

```powershell
& "C:\Program Files\Android\Android Studio\jbr\bin\keytool.exe" -list -v -keystore "$env:USERPROFILE\.android\debug.keystore" -alias androiddebugkey -storepass android -keypass android
```

Read the `SHA1:` line from the output. To filter:
`... | Select-String SHA1`

### The same command in WSL

Two traps. `$HOME` in WSL is the **Linux** home (`/home/robert`), not
`C:\Users\...` — so the keystore won't be found. Point at the Windows path via
`/mnt/c`. And keep it on **one line**: a backslash followed by a trailing space
breaks line continuation, and the next line executes as a separate command
(`-alias: command not found`).

```bash
keytool -list -v -keystore "/mnt/c/Users/Richter Richard NAHO/.android/debug.keystore" -alias androiddebugkey -storepass android -keypass android | grep SHA1
```

> **The debug SHA-1 is per machine.** Every teammate who builds on their own
> laptop gets a *different* SHA-1 from the same keystore location. If only
> Robert's is registered in Firebase, Google Sign-In works for Robert and fails
> for everyone else. Have each person run the command above and send their SHA-1
> to Igihozo, who registers all of them.

**Handoff to Igihozo — send with the SHA-1 pasted in:**

> **Unblocked.** Build runs on a phone. Debug SHA-1:
> `AB:CD:...` ← paste the real one
> Package name: `rw.alu.pharma_finder`
> Add that fingerprint to the Firebase Android app now, then both providers
> (Email/Password + Google). You don't need to wait for anything else from me.

**If the build fails:** stop and fix this before anything else. Do not start the
architecture while the build is broken — that is exactly the Part 1 mistake.

---

## Step 2 — Repo, branches, and the rules (15 minutes)

This unblocks **all four** — nobody can commit until the repo exists.

```bash
# inside pharma_finder/
git init
git branch -m main
git add .
git commit -m "chore: scaffold flutter app"

# with GitHub CLI (if authenticated):
gh repo create pharma-finder --private --source=. --remote=origin --push

# without gh: create the repo on github.com, then
git remote add origin https://github.com/<you>/pharma-finder.git
git push -u origin main

git checkout -b dev
git push -u origin dev
```

Then create `CONTRIBUTING.md` — the rules everyone will follow:

```markdown
# Contributing

## Branches
- `main` — what we submit. Protected. Always builds.
- `dev` — integration. All PRs merge here.
- `feat/<yourname>/<what>` — e.g. `feat/david/erd-firestore`

## Commits
Descriptive, prefixed:
`feat(auth): add Google sign-in`
`fix(facilities): handle empty stock list`
`docs(report): add ERD section`

Never: `update`, `changes`, `final`, `wip`.

## Before every PR
1. `flutter analyze` → must say **No issues found!**
2. `flutter test` → all green
3. `dart format .`

## Never
- Push directly to `main`
- Use `setState()` for state management
- Run `flutter run -d chrome` — web builds score zero
```

**Handoff to the group:**

> **Repo is live:** <link> (private — I've invited all of you, accept it)
> Clone it, then: `git checkout -b feat/<yourname>/<task>` and work there.
> `main` is protected, PRs go into `dev`. Rules are in `CONTRIBUTING.md`.
> **David** — you can start the ERD right now, it doesn't need code.
> **Deborah** — theme file goes in `lib/core/theme/`, that's yours.
> **Elie** — test folder is yours to set up.

**Invite everyone:** GitHub → Settings → Collaborators → add all four. If the
repo is private and they aren't invited, reviewers can't see it either — and
"repository accessible to reviewers" is an actual submission requirement.

---

## Step 3 — Lock the architecture (G1) · 45–60 minutes

This unblocks **Deborah, Elie and David** — they cannot write a screen or a
repository until the folders exist and one example shows the pattern.

### 3a. Choose state management — and write down why

**Use Cubit.** Reason to put in the README and the report:

> Cubit was chosen because it provides predictable, testable state with
> significantly less boilerplate than full BLoC, which matters for a five-person
> team working in parallel under a three-week deadline. Each feature owns a
> Cubit, so contributors never edit the same state file.

That sentence answers the reviewer question *"why is your state management
approach appropriate?"* — write it now while it's true.

Add the packages — let the tool resolve current versions rather than trusting a
pinned number from a blog post:

```bash
flutter pub add flutter_bloc equatable
flutter pub add firebase_core firebase_auth cloud_firestore google_sign_in
```

> Pinning versions manually is a common trap: a `^` constraint copied from a
> tutorial can force an older major version and silently break Firebase's
> current API. `flutter pub add` picks versions compatible with your Flutter SDK.

### 3b. Create the folder structure

```bash
mkdir -p lib/core/{theme,router,errors,utils}
mkdir -p lib/features/auth/{data,domain,presentation}
mkdir -p lib/features/facilities/{data,domain,presentation}
mkdir -p lib/features/emergency/{data,domain,presentation}
mkdir -p lib/features/reports/{data,domain,presentation}
mkdir -p lib/features/profile/{data,domain,presentation}
```

```
lib/
  main.dart
  core/
    theme/        ← Deborah owns
    router/
    errors/
    utils/
  features/
    auth/         ← Igihozo
      data/       ← Firebase calls
      domain/     ← entities + repository interfaces
      presentation/  ← screens + cubits
    facilities/   ← Deborah
    emergency/    ← Elie
    reports/      ← David + Elie
    profile/      ← David
```

**Nothing goes directly in `lib/` except `main.dart`** — the brief explicitly
requires this, and it's trivially checkable by a reviewer.

### 3c. Build ONE working screen as the template

This is the most valuable hour you will spend. Everyone copies this pattern, so
a flaw here becomes five flaws.

Minimum: a `FacilitiesCubit` with a hardcoded list, a screen that observes it,
and the three states (loading / loaded / error).

```dart
// lib/features/facilities/presentation/cubit/facilities_state.dart
abstract class FacilitiesState extends Equatable {
  const FacilitiesState();
  @override
  List<Object> get props => [];
}

class FacilitiesLoading extends FacilitiesState {}
class FacilitiesLoaded extends FacilitiesState {
  final List<String> facilities;
  const FacilitiesLoaded(this.facilities);
  @override
  List<Object> get props => [facilities];
}
class FacilitiesError extends FacilitiesState {
  final String message;
  const FacilitiesError(this.message);
  @override
  List<Object> get props => [message];
}
```

```dart
// lib/features/facilities/presentation/cubit/facilities_cubit.dart
class FacilitiesCubit extends Cubit<FacilitiesState> {
  FacilitiesCubit() : super(FacilitiesLoading());

  Future<void> load() async {
    emit(FacilitiesLoading());
    try {
      await Future.delayed(const Duration(milliseconds: 300));
      emit(const FacilitiesLoaded(['Kigali Pharmacy', 'Kibagabaga Hospital']));
    } catch (e) {
      emit(FacilitiesError(e.toString()));
    }
  }
}
```

Then the screen uses `BlocBuilder<FacilitiesCubit, FacilitiesState>` and renders
each state. That's the whole pattern: **screen → cubit → state → widget**.

**Handoff to the group:**

> **Architecture is locked. Pull `dev` before you start.**
> Pattern: `screen → Cubit → State → widget`. Copy `lib/features/facilities/`.
> No `setState()`. No files in `lib/` root except `main.dart`.
> **Deborah** — you own `lib/core/theme/` and `features/facilities/presentation/`. Put the Figma tokens in first, then build the discovery screen against my Cubit example.
> **Elie** — same pattern for `features/emergency/` and `features/reports/`.
> **David** — `features/facilities/data/` and `features/reports/data/` are yours; swap my hardcoded list for Firestore.

---

## Step 4 — Write the ERD into the repo (10 minutes, unblocks David's report claim)

You don't own the ERD, but the brief requires it **committed before**
implementation, and the timestamp is your evidence. Make sure David's lands in
`/docs/erd.png` and commit it yourself if needed:

```bash
mkdir -p docs
# save the ERD image from David into docs/erd.png
git add docs/erd.png
git commit -m "docs(erd): add entity relationship diagram before firestore implementation"
```

---

## Step 5 — The daily loop (from tomorrow, 10 minutes at 21:00)

You are the integrator. Every day:

1. **Review PRs.** Check: `flutter analyze` clean, no `setState`, no files in
   `lib/` root.
2. **Merge to `dev`**, keep `main` shippable.
3. **Update the contribution tracker** — weekly, never reconstructed at the end.
4. **Ask each person one question:** "what's blocked?"

---

## Order matters — recap

```
Step 0  triage          → 5 min    unblocks nobody, but may stop everything
Step 1  prove the build → 20 min   unblocks Igihozo (SHA-1)
Step 2  repo + branches → 15 min   unblocks ALL FOUR
Step 3  architecture    → 60 min   unblocks Deborah, Elie, David
Step 4  ERD committed   → 10 min   protects the report's ERD claim
```

**Total: under two hours.** After that, five people are working instead of one
waiting.

---

## When you're done tonight, this is true

- [ ] App runs on a phone
- [ ] `flutter build apk --debug` succeeds
- [ ] SHA-1 sent to Igihozo
- [ ] Repo exists, `dev` branch, four collaborators invited
- [ ] `CONTRIBUTING.md` committed
- [ ] Folder structure committed
- [ ] One screen working through a Cubit
- [ ] Everyone has been messaged with their unblocked task

Send me the `df -h` output and the `flutter doctor -v` summary and I'll tell you
whether the toolchain has a problem you can't see yet.

---

# Part 2 — Everything else you own
## Week 1 remainder · Week 2 · Week 3

Part 1 gets four people working tonight. This is the rest of your 21 days.
Nothing here is optional, and nothing here is someone else's job.

---

## Dependency map — what you hand over, and what you're waiting on

Both directions matter. Your critical path is not only your own work.

**You finish → they can start:**

| You complete | Unblocks | They then do |
|---|---|---|
| `flutter run` on a phone | **Igihozo** | register the SHA-1, then build auth |
| Repo + 4 invitations | **all four** | clone, branch, commit |
| Folder structure committed | **Deborah, Elie, David** | create files in the right place |
| Cubit template screen | **Deborah, Elie** | copy the pattern |
| Firestore wired into facilities | **Deborah** | screens show real data |
| `docs/erd.png` committed | **David** | build collections against it |

**You are waiting on → your work stalls without it:**

| Waiting on | For | What stalls |
|---|---|---|
| **David** | ERD | Firestore collections, your report's ERD section |
| **Igihozo** | SHA-1 + auth | profile screen, video segment order |
| **Deborah** | theme file | any visual review against Figma |
| **Elie** | test harness | the quality gate |

So if David's ERD slips, your report section slips. **Chase the ERD on Wed 5
November, not on 16 November.** Same for the SHA-1 — ask Igihozo on Wednesday
whether it's registered.

---

## Week 1, Wed 4 – Sun 8 Nov — hold the gates open

Daily, 21:00, ten minutes:
- [ ] Each person reports: finished / next / blocked
- [ ] Review every PR: `flutter analyze` clean, no `setState`, nothing in `lib/` root
- [ ] Merge into `dev`; keep `main` building

By **Sunday 8 November**, confirm all six:
- [ ] Auth works both ways, on a phone — Igihozo
- [ ] ERD committed to `/docs/erd.png` **with a date** — David
- [ ] Security rules committed + denial screenshot captured — Igihozo
- [ ] Theme file + two screens with mock data — Deborah
- [ ] One widget test and one unit test passing — Elie
- [ ] **The Minimum Viable Submission in Master Plan §9 is true**

If any of those is false on Sunday, it becomes Monday's first agenda item. It
does not become something you hope catches up.

---

## Week 2, Mon 9 – Fri 13 Nov — you are the integrator now

You stop building new things and start making other people's things work together.

- [ ] Wire David's Firestore repositories into Deborah's and Elie's screens — replace the mock data
- [ ] Own the Cubit state flows end to end; every screen's loading/empty/error path is yours
- [ ] Review every PR — this is the week `setState` and `lib/`-root files sneak in
- [ ] Start the report skeleton: all seven headings, placeholders for David/Igihozo/Elie
- [ ] **Fri 13 Nov: enforce the freeze.** Anything unfinished goes to Known Limitations. Say it in the group chat that morning so there's no surprise

---

## Week 3, Mon 16 – Fri 20 Nov — the submission pack

### Mon 16 – Tue 17: the report

Filename **exactly** `Group#_Final_Project_Submission.pdf`.
Body **Times New Roman 12pt**, headings **14pt**.

The brief's seven required sections — none optional:

1. Project overview and implemented functionalities
2. Link to the accessible GitHub repository
3. Setup instructions for building and running the application
4. ERD and a description of the implemented database architecture ← *David*
5. Explanation of Firebase security rules and how they protect user data ← *Igihozo*
6. Testing performed and results ← *Elie*
7. Known Limitations and Future Work

That order matches the brief. Do not invent sections or drop one.

### Wed 18: the demo video, 10–15 minutes

- [ ] Each person records their own 2–3 minute segment
- [ ] **No team introductions** — straight into the app
- [ ] The app is shown on a **phone**, device frame visible
- [ ] CRUD filmed as split screen: app on the left, Firestore console on the right
- [ ] You edit; runtime lands between **10:00 and 15:00**
- [ ] If the first cut is 9:30, re-record. The range is a requirement, not a guide

### Thu 19: access, tracker, rehearsal

- [ ] Contribution tracker completed and consistent with the git history
- [ ] Repo opens in a **private browser window, logged out** — that's what reviewers see
- [ ] Video link opens the same way
- [ ] All five rehearse their answer out loud

### Fri 20: submit

- [ ] PDF filename exact
- [ ] Tracker attached
- [ ] Repo and video links live
- [ ] Submitted — three days early

---

## The five questions you personally answer

| Question | Your answer |
|---|---|
| Why is your state management approach appropriate? | Cubit gives predictable, testable state with far less boilerplate than full BLoC, and one Cubit per feature means five people never edit the same state file |
| How does the ERD correspond to the implemented database? | David leads — but you must be able to point entity ↔ collection and field ↔ attribute without notes |
| How do the security rules protect data? | Igihozo leads |
| How does testing validate functionality? | Elie leads |
| How does GitHub history show collaboration? | `git shortlog -sne` shows five contributors, a feature branch per person, and commits spread across the whole period rather than one dump |

---

## Am I actually done? — your final gate

- [ ] App runs on a phone, never Chrome — and that's visible in the video
- [ ] Both auth methods work, and both are filmed
- [ ] CRUD filmed with the Firestore console in frame
- [ ] ERD committed with a date, and it matches the collections that exist
- [ ] Rules committed to the repo; a denial is screenshotted
- [ ] `flutter analyze` outputs **"No issues found!"**
- [ ] At least one widget test and one unit test passing
- [ ] Report has all seven sections, Times New Roman 12pt / 14pt headings, exact filename
- [ ] Video is 10–15 minutes, all five appear, no introductions
- [ ] Contribution tracker completed and attached
- [ ] Repo and video both opened in a private window and confirmed accessible

Nothing on that list is optional. Every line is a stated requirement.
