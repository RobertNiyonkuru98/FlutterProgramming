# Robert — 5-Day Runbook
## MediMatch · Wednesday 18 Nov 21:40 → submit Sunday 22 Nov

**The whole project, in the order you do it, with what you hand over.**
You are the integrator and you carry three screens. Nothing here needs a meeting.

> Supersedes `Roberts-Unblocking-Runbook.md` (built for a 21-day runway that no
> longer exists).

---

## Where you actually are

| | |
|---|---|
| Days left | **5** (4 weekdays) |
| Deadline | Mon 23 Nov 23:59 |
| **You submit** | **Sun 22 Nov** — Monday is buffer, not working time |
| Built so far | scaffold, 21 folders, Cubit template, 8 tests, analyze clean, APK builds, phone attached |
| Still to build | auth, Firestore, CRUD, **6 of 8 screens**, report, video, tracker |

**Already banked** — do not rebuild: widget test, unit test, `flutter analyze` clean,
`dart format` clean, mobile build on the TECNO, SHA-1 extracted.

---

## TONIGHT — Wednesday 18 Nov (you have ~2 hours)

Do these in this order. The first one is 2 minutes and unblocks the rename
question permanently.

### 1. Fix the display name (2 min)

```bash
cd "/c/Users/Richter Richard NAHO/TonyRobert98/pharma_finder"
sed -i 's/android:label="pharma_finder"/android:label="MediMatch"/' \
  android/app/src/main/AndroidManifest.xml
grep android:label android/app/src/main/AndroidManifest.xml
```

That's the name reviewers see on the phone and in the video. **Do not touch
`applicationId`** — it would invalidate Igihozo's Firebase registration.

### 2. Confirm the app on the phone (10 min)

```bash
flutter run -d 105453738T143281
```

The MediMatch-labelled app must appear on the TECNO. `q` to quit.

### 3. Build the shared shell (60 min) ← the thing everyone hangs off

Four screens live inside this. Build it before any screen work, or four people
will each invent their own navigation and you'll spend Friday reconciling them.

`lib/core/router/app_shell.dart`:

```dart
import 'package:flutter/material.dart';
import '../../features/facilities/presentation/screens/facilities_screen.dart';

class AppShell extends StatefulWidget {
  const AppShell({super.key});
  @override
  State<AppShell> createState() => _AppShellState();
}

class _AppShellState extends State<AppShell> {
  int _index = 0;

  static const _tabs = [
    _Tab('Home', Icons.home_outlined, Icons.home),
    _Tab('Search', Icons.search, Icons.search),
    _Tab('SOS', Icons.emergency_outlined, Icons.emergency),
    _Tab('Profile', Icons.person_outline, Icons.person),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: IndexedStack(
        index: _index,
        children: const [
          FacilitiesScreen(),      // Home  — Deborah
          FacilitiesScreen(),      // Search — Deborah (swap when hers lands)
          FacilitiesScreen(),      // SOS   — Elie
          FacilitiesScreen(),      // Profile — Elie
        ],
      ),
      bottomNavigationBar: NavigationBar(
        selectedIndex: _index,
        onDestinationSelected: (i) => setState(() => _index = i),
        destinations: [
          for (final t in _tabs)
            NavigationDestination(
              icon: Icon(t.icon),
              selectedIcon: Icon(t.activeIcon),
              label: t.label,
            ),
        ],
      ),
    );
  }
}

class _Tab {
  final String label;
  final IconData icon;
  final IconData activeIcon;
  const _Tab(this.label, this.icon, this.activeIcon);
}
```

`setState` here is fine — it's local widget state for a tab index, not app state
management. The rubric's ban targets using `setState` **as your state management
approach**. Note that in the report so a reviewer doesn't misread it.

### 4. Commit and push

```bash
git add -A
git commit -m "feat(shell): add MediMatch display name and shared bottom-nav shell"
git push origin dev
git checkout main && git merge dev --ff-only && git push origin main && git checkout dev
```

### 5. Send these two messages

> **Igihozo** — Firebase project tonight please, or Thursday is gone. Package
> `rw.alu.pharma_finder`, SHA-1 `CC:38:90:76:13:78:7A:D5:17:97:4C:14:57:75:CE:DE:56:60:FE:64`.
> Both providers: Email/Password + Google. Heads-up: `google_sign_in` is **v7**,
> a breaking redesign — singleton, `initialize()` first. Read its migration guide.

> **Team** — Designs are in `Assignments/MediMatch/` (8 screens). App is
> **MediMatch**, not pharma_finder — display name fixed, package ID unchanged on
> purpose. Theme tokens are in `MediMatch-5-Day-Plan.md` §3 — use them, don't
> hardcode colours. Bottom-nav shell is pushed; pull `dev` before you build.

---

## THURSDAY 19 — your lane

You build three screens. All of them are lighter than Home/Search/SOS, which is
why they're yours — you also carry integration and the report.

| Order | Screen | File |
|---|---|---|
| 1 | **Welcome Onboarding** | `features/onboarding/presentation/screens/welcome_screen.dart` |
| 2 | **Select Insurance** | `features/insurance/presentation/screens/select_insurance_screen.dart` |
| 3 | **Location Permission** | `features/location/presentation/screens/location_permission_screen.dart` |

**Onboarding flow:** Welcome → Select Insurance → Location Permission → AppShell.
Each screen has "Skip" in the header per the designs. Insurance selection writes
`user_insurance` to Firestore — that's your **Create/Update** CRUD demo.

**Also Thursday:** review Igihozo's auth PR. Reject if `flutter analyze` is not
zero or if there's a hardcoded colour.

---

## FRIDAY 20 — integrate, then freeze

- [ ] Wire Select Insurance → Firestore (CRUD create/update)
- [ ] Wire favourites: create/delete on Home (Deborah's screen, your Cubit)
- [ ] Route the bottom nav to the real screens as Deborah's and Elie's land
- [ ] Review every PR — this is the day `setState`-as-state-management and
      `lib/`-root files sneak in
- [ ] **22:00: call the freeze in the group chat.** Anything unfinished →
      Known Limitations

**Freeze message:**

> Freeze is now. No new features, no new screens. From here: bugs, tests, docs,
> video. If something isn't working, say so tonight — not Sunday.

---

## SATURDAY 21 — report and video

### Report — the seven required sections

Filename **`Group#_Final_Project_Submission.pdf`**. Body **Times New Roman 12pt**,
headings **14pt**.

1. Project overview and implemented functionalities
2. Link to the accessible GitHub repository
3. Setup instructions for building and running
4. ERD and database architecture ← David
5. Firebase security rules and how they protect user data ← Igihozo
6. Testing performed and results ← Elie
7. Known Limitations and Future Work

**Known Limitations must include:** facility records are seeded demo data, not
live operational data; map is an illustrated card, not live navigation; and
whatever the freeze cut.

### Video — 10:00 to 15:00

- [ ] Each person records their own 2–3 min segment
- [ ] **No team introductions** — straight into the app
- [ ] Phone visible, device frame in shot
- [ ] CRUD as split screen: app left, Firestore console right
- [ ] Under 10 minutes is a failure — re-record

**Your segment:** architecture, Cubit rationale, ERD ↔ Firestore, then the
insurance-selection CRUD.

---

## SUNDAY 22 — submit

- [ ] PDF filename exact
- [ ] Contribution tracker complete
- [ ] Repo + video open in a **private window, logged out**
- [ ] Submitted Sunday evening

---

## Your handoffs and your waits

**You hand over → they start:** Firebase project (Igihozo builds auth) · theme
tokens (Deborah and Elie style consistently) · bottom-nav shell (all screens
mount) · Freestore wired (Deborah's real data).

**You wait on → your work stalls:**
- **Igihozo's Firebase project tonight** — no project means no auth Thursday,
  and no auth means the video can't show the required auth row
- **David's ERD by Thursday** — without it, your report's §4 is empty and the
  brief's "ERD before implementation" requirement is unprovable
- **David's seed data by Thursday** — without it, Home shows empty states in the
  demo video

Chase these on the day, not at the end.

---

## Final gate — is it actually done?

- [ ] App runs on the **TECNO**, shown in the video
- [ ] Display name reads **MediMatch**
- [ ] Both auth methods work and are filmed
- [ ] CRUD filmed with the Firestore console visible
- [ ] ERD committed with a date, matches the collections
- [ ] Rules committed to the repo; a denial screenshotted
- [ ] `flutter analyze` → **"No issues found!"**
- [ ] At least one widget and one unit test passing
- [ ] Report: 7 sections, TNR 12pt / 14pt, exact filename
- [ ] Video 10–15 min, all five appear, no introductions
- [ ] Contribution tracker completed and attached
- [ ] Repo and video verified accessible in a private window

---

## The three things that decide this

1. **Igihozo's Firebase project tonight.** Everything downstream waits on it.
2. **Friday 22:00 freeze, enforced.** Five days cannot absorb scope creep.
3. **Sunday submission.** Monday is buffer. In Part 1 the final hours is exactly
   where the competitor analysis was lost.
