# feat(ui): SOS emergency screen, profile screen and four-tab application shell

## Summary

Adds the SOS/emergency screen and the profile screen, a shared four-tab
application shell, the MediMatch colour tokens, and tests for both screens.
This is the presentation half of the application; it builds on the
authentication, onboarding and Firebase work already merged into `dev`.

Closes the SOS and Profile items of the screen breakdown.

## Why

The brief requires a faithful implementation of the Figma prototype with
functional navigation and interactive widgets, and it grades SOS access as a
core user flow. This branch supplies the two emergency-facing screens — the
national emergency numbers with one-tap dialling, and the user's medical and
insurance profile — plus the navigation frame that holds all four tabs.

It also contributes two of the project's widget test suites, which the brief
requires alongside unit tests.

## What is included

| Area | Files |
|---|---|
| SOS / emergency screen | `lib/features/emergency/emergency_screen.dart` |
| Profile screen | `lib/features/profile/profile_screen.dart` |
| User model | `lib/services/user_profile.dart` |
| Application shell (4 tabs) | `lib/shell/main_shell.dart` |
| Design tokens | `lib/core/theme/app_colors.dart` |
| Widget tests | `test/main_shell_test.dart`, `test/profile_screen_test.dart` |

Commits: `feat(emergency)`, `feat(profile)`, `feat(shell)`, `feat(theme)`,
`feat(auth)` ×2, `chore(lint)`, `chore(deps)`, `test(shell)`, `test(profile)`.

## Screen ownership across the app

The four tabs are assembled from two sources. This matters during the rebase.

| Tab | Source | Notes |
|---|---|---|
| Home | `dev` | Facility list, driven by `FacilitiesCubit` |
| Search | `dev` | Text search and insurance filters, same `FacilitiesCubit` |
| SOS | **this branch** | Emergency numbers with `tel:` dialling |
| Profile | **this branch** | Account, insurance read from Firestore, logout |

The Home and Search implementations on `dev` are functional and must not be
replaced by the placeholder tabs used inside `MainShell` on this branch.

---

## Rebase notes — read before resolving

`dev` has moved substantially since this branch was cut. **Rebase onto `dev`
(or merge `dev` into this branch), then resolve the 9 conflicted files below.**

**Target branch is `dev`, not `main`.**

### 1. `lib/signup_screen.dart` — location conflict

`dev` moved the signup screen to `lib/screen/signup_screen.dart`. This branch
still carries it at `lib/signup_screen.dart`.

**Resolution:** keep the `lib/screen/` location, port this branch's changes onto
that file, and **delete the root `lib/signup_screen.dart`**. Leaving both
produces two competing signup screens.

### 2. `lib/main.dart` — keep the established flow

`dev` routes: onboarding → login → insurance selection → application shell.

**Resolution:** preserve that flow. Do not replace it with a direct jump from
login into `MainShell`. Wire the signed-in account into `MainShell(user: ...)`
at the point where `dev` currently hands off to the shell.

**Do not delete the `dotenv.load()` block.** `dev` bootstraps `flutter_dotenv`
before `Firebase.initializeApp()` and before `runApp()`. `login_screen` and
`signup_screen` read `GOOGLE_WEB_CLIENT_ID` from `dotenv.env`, and without that
load call Google Sign-In fails at runtime with:

```
NotInitializedError: DotEnv has not been initialized.
Call load() or loadFromString() before accessing env variables.
```

Keep the load call (and its `try`/`catch`, so a missing `.env` is not fatal).
This was a real defect once; do not reintroduce it during the merge.

### 3. `lib/shell/main_shell.dart` — Home and Search must come from `dev`

`MainShell` currently renders `_PlaceholderTab` for Home and Search.

**Resolution:** keep this branch's SOS and Profile screens, and substitute
`dev`'s working Home and Search screens into those two tab slots. Provide
`FacilitiesCubit` above the shell so both tabs share one instance and a filter
applied in one is still applied in the other.

### 4. `lib/screen/insurance_screen.dart`

On `dev` this file is a thin `export` that re-points to
`features/insurance/presentation/screens/insurance_screen.dart`.

**Resolution:** keep `dev`'s version. Do not overwrite it with a full screen
implementation, or the insurance flow will diverge from the feature module that
the router and tests depend on.

### 5. `pubspec.yaml`

Both sides added `url_launcher`.

**Resolution:** keep a single entry, then run `flutter pub get`.

### 6. `android/app/src/main/AndroidManifest.xml`

**Resolution:** take the union of both permission sets.

### 7. `lib/screen/login_screen.dart`, `lib/screen/onboarding_screen.dart`,
`test/auth_helpers_test.dart`, `test/widget_test.dart`

**Resolution:** take this branch's newer versions, then fix any
`curly_braces_in_flow_control_structures` warnings the analyzer reports. Both
sides carry real changes — do not discard either blindly.

---

## Verification

All three must pass before this is pushed:

```bash
flutter analyze              # must report: No issues found!
flutter test                 # all tests must pass
flutter build apk --debug    # must build
```

Current state on `dev` before this branch is merged: `flutter analyze` clean and
28 tests passing. The merged result should be strictly greater, since this branch
adds `main_shell_test.dart` and `profile_screen_test.dart`.

### Two files are required locally but are not in the repository

- `android/app/google-services.json` — from the Firebase console, Android app
  `rw.alu.pharma_finder`
- `.env` containing `GOOGLE_WEB_CLIENT_ID` — the Web OAuth client ID

Both are gitignored on purpose. Without the first, Gradle fails at
`processDebugGoogleServices` with "File google-services.json is missing" — that
is a missing local file, not a defect in this branch.

## Checklist

- [ ] Rebased onto `dev` (or `dev` merged in)
- [ ] `lib/signup_screen.dart` removed; changes ported to `lib/screen/signup_screen.dart`
- [ ] `main.dart` keeps onboarding → login → insurance → shell
- [ ] Home and Search tabs use `dev`'s screens, not `_PlaceholderTab`
- [ ] `FacilitiesCubit` provided above the shell
- [ ] `insurance_screen.dart` left as `dev`'s export shim
- [ ] One `url_launcher` entry in `pubspec.yaml`
- [ ] `flutter analyze` — No issues found
- [ ] `flutter test` — all passing
- [ ] `flutter build apk --debug` — builds
- [ ] PR targets `dev`, not `main`

## Known limitations carried by this branch

- The Home and Search tabs in `MainShell` are placeholders pending the merge
  above; they are not intended to ship in that form.
- The SOS dialler opens the platform dialer. On an emulator without telephony
  the call cannot be completed — this is a platform constraint, not a bug.
