# Final Project Report — DRAFT
## MediMatch: A Healthcare Access Companion for Rwanda

> **How to use this:** retype/paraphrase it in your own voice, as you normally do.
> Every number and claim below is checked against the actual repository. Where
> something does not exist yet, it is marked **[PENDING]** — do not fill those
> with plausible text; wait for David and Igihozo.
>
> **Formatting (required by the brief):** body Times New Roman 12 pt, headings
> 14 pt. File name **`Group#_Final_Project_Submission.pdf`**.

---

# 1. Project Overview and Implemented Functionalities

MediMatch is a Flutter mobile application that helps people in Rwanda find
healthcare they can actually use: a facility that accepts their insurance, is
open when they need it, and is close enough to reach. The project began as user
research into how students and residents experience healthcare, pharmacy and
emergency services in Kigali. That research produced a consistent finding —
people do not lack information about *where* facilities are; they lack a single
place that tells them whether a facility will take their cover, whether it is
open, and what to do when it is not.

The application is built with Flutter and Firebase, runs as an Android mobile
app, and follows a feature-first Clean Architecture with Cubit state management.

## 1.1 Implemented functionality

**Authentication.** Users can register and sign in using two independent
methods: email and password, or a phone number, and additionally by Google
Sign-In. Registration, sign-in and sign-out are all implemented, and the
signed-in session persists across restarts. This satisfies the requirement for
at least two authentication methods and for registration, login and logout.

**Onboarding.** A first-run onboarding sequence introduces the product and
explains the location permission, with a manual location entry available for
users who decline the permission.

**Insurance selection.** After authentication the user chooses their health
insurance scheme from seven options representing the Rwandan market: RSSB
(RAMA), MMI, Britam, Sanlam, Radiant, other international providers, and cash
payment. The list is searchable, the recommended scheme is labelled, and the
selection is persisted to Cloud Firestore against the user's account.

**Facility discovery.** A Home tab lists nearby facilities and a Search tab
provides text search together with filtering by accepted insurance scheme.
Both tabs share a single state object, so a filter applied in one is still
applied in the other.

**Emergency access.** An SOS tab presents Rwanda's national emergency numbers —
112 for ambulance and police, 111 for fire and rescue, and 3512 for the Isange
One Stop Centre — with one-tap dialling.

**Profile management.** The Profile tab displays the signed-in identity, reads
the user's saved insurance scheme back from Firestore, allows that scheme to be
removed, and provides logout.

## 1.2 Architecture

The codebase is organised by feature rather than by file type. Each feature owns
its own layers:

```
lib/
  core/
    theme/        design tokens and ThemeData
    router/       the four-tab application shell
  features/
    insurance/
      domain/         entities (InsurancePlan)
      presentation/   Cubit, state, screen
    facilities/
      domain/         entities (Facility)
      presentation/   Cubit, state, screens
    emergency/
    profile/
  main.dart
```

Presentation depends on domain; domain has no knowledge of Flutter or Firebase.
No application file sits directly in `lib/` other than `main.dart`.

State management uses **Cubit** from the `flutter_bloc` package. Each feature
owns one Cubit, so contributors work on separate state classes and do not
conflict, and every state transition can be tested without pumping a widget.
`setState` is used only for two purely local concerns — the selected index of
the bottom navigation bar, and form loading flags — and never as the
application's state-management approach.

The authentication screens were implemented earliest in the project and currently
live under `lib/screen/`; they are functional and in the process of being migrated
into the feature-first structure used by every later feature.

---

# 2. GitHub Repository

The complete source is available at:

```
https://github.com/RobertNiyonkuru98/pharma_finder
```

**[PENDING — before submission]** Confirm a reviewer can open this link in a
private browser window while logged out. If the repository is private, either
make it public or add the reviewer accounts; a repository that cannot be opened
is a submission failure, not a deduction.

The development history shows work on feature branches (`igihozo`, `dev`) merged
through pull requests, with descriptive commit messages recording each change.

---

# 3. Setup Instructions

## 3.1 Prerequisites

- Flutter SDK (Dart 3.7 or later)
- Android Studio, or the Android SDK plus platform tools
- A physical Android device with USB debugging enabled, or an Android emulator
- A Firebase project with an Android app registered

## 3.2 Steps

```bash
# 1. Clone the repository
git clone https://github.com/RobertNiyonkuru98/pharma_finder.git
cd pharma_finder

# 2. Fetch dependencies
flutter pub get

# 3. Supply the Firebase Android configuration
#    Place google-services.json in android/app/
#    (This file is deliberately excluded from version control.)

# 4. Confirm a mobile device is attached - the app must run as a mobile app
flutter devices

# 5. Run
flutter run -d <device-id>

# 6. Build a release artefact
flutter build apk
```

## 3.3 Quality checks

```bash
flutter analyze                      # must report no issues
dart format --set-exit-if-changed .  # must report 0 changed
flutter test                         # must report all tests passing
```

---

# 4. Entity-Relationship Diagram and Database Architecture

![ERD](doc/pharma_finder.jpg)

The database is designed as a document store in Cloud Firestore, across seven
entities. The diagram above is the authoritative version; what follows explains
the design decisions behind it and states honestly which parts are implemented.

## 4.1 Entities

**users** — one document per account, keyed by the Firebase Authentication uid.
It holds identity (name, phone, email), medical context (bloodType, allergies),
an emergency next of kin (nextOfKinName, nextOfKinPhone), and location
preferences (homeArea, searchRadiusKm).

**facilities** — pharmacies, clinics and hospitals. Name, type, area, address,
coordinates (lat, lng), opening and closing times, spoken languages, phone,
rating, whether it is an emergency facility, its trauma level, and
`acceptedPlansId`, the insurance schemes it accepts.

**insurance_plans** — the scheme catalogue: name, provider, category.

**user_insurance** — which scheme a user holds: memberPolicyId, validThrough,
isPrimary.

**favourites** — a junction between users and facilities keyed by userId plus
facilityId.

**emergency_contacts** — the national emergency numbers: label, number, category.

**first_aid_guides** — offline first-aid instructions: title, priority, steps.

## 4.2 Relationships

| From | To | Cardinality | Meaning |
|---|---|---|---|
| users | favourites | 1:N | a user saves many facilities |
| facilities | favourites | 1:N | a facility is saved by many users |
| users | user_insurance | 1:1 | a user holds a scheme |
| insurance_plans | user_insurance | 1:N | a scheme is held by many users |
| facilities | insurance_plans | N:M | a facility accepts several schemes (acceptedPlansId[]) |
| users | facilities | 1:N | a user searches within a radius of facilities |

## 4.3 Why the schema is shaped this way

**Documents are keyed by the Auth uid.** Using the uid as the `users` document
ID means a security rule can verify ownership with a single comparison instead of
a query, and it makes the user document impossible to orphan.

**Favourites is a junction entity, not an array.** A user can save many
facilities and a facility can be saved by many users — a many-to-many
relationship. Modelling it as `userId + facilityId` documents means a save and an
unsave are single document writes, and neither side has to be updated when the
other changes.

**Insurance acceptance is denormalised deliberately.** `acceptedPlansId` on the
facility holds the schemes it takes. Reading a facility is the app's most
frequent operation, so the accepted schemes are returned with it in one read
rather than requiring a join across a junction collection. The trade-off is that
changing a scheme's acceptance requires updating the facility document.

**Emergency content is separated from live data.** `emergency_contacts` and
`first_aid_guides` change rarely and must be readable when offline, so they are
kept apart from the volatile collections.

## 4.4 Implemented versus designed

| Collection | Status |
|---|---|
| `users` | **implemented** — profile and insurance selection, with create, read, update and delete exercised from the UI |
| `facilities` | designed, currently served from a local sample dataset in the app |
| `insurance_plans` | designed, currently a constant in the app |
| `user_insurance` | designed, not yet implemented |
| `favourites` | designed, not yet implemented |
| `emergency_contacts` | designed, currently hardcoded in the SOS screen |
| `first_aid_guides` | designed, not yet implemented |

## 4.5 Three modelling points to settle before submission

1. **`acceptedPlansId` is drawn as a primary key but is an `array`.** An array
   cannot be a key. Describe it as a denormalised reference list, or promote it
   to a `facility_acceptance` junction collection. The diagram should say which.
2. **`user_insurance` is drawn as 1:1 but keyed by `userId + planId`.** A
   composite key permits several rows per user — a 1:N relationship. Either keep
   the composite key and relabel the relationship, or keep 1:1 and key the
   document by `userId` alone. The current drawing is internally inconsistent,
   and a reviewer comparing the diagram against the rules will notice.
3. **`openAt` / `closeAt` are strings.** That cannot express "closed Sundays" or
   split shifts, which the search filters imply. Either document the limitation
   in Known Limitations or store structured hours.

# 5. Firebase Security Rules and Data Protection

**[PENDING — Igihozo / David]**

**As of this draft, no `firestore.rules` file exists in the repository.** Do not
submit this section describing rules that are not deployed; a reviewer can open
the console and check.

When the rules exist, this section should explain, in prose:

1. That Firestore denies all access by default, and access is granted per
   collection rather than globally.
2. That `users/{uid}` documents are readable and writable only by the
   authenticated owner, enforced with `request.auth.uid == uid`, so one user
   cannot read or alter another's profile or insurance choice.
3. That `facilities` and `insurance_plans` are read-only to signed-in users and
   writable only from the console or an admin context, so client code cannot
   invent or delete a facility.
4. That data shape is validated on write — for example that a new document
   carries the expected required fields and that `updatedAt` is set by the
   server, not the client.
5. That the rules were tested by signing in as a second account and confirming
   an unauthorised write is rejected, with a screenshot as evidence.

---

# 6. Testing Performed and Results

Testing combined unit tests of business logic with widget tests of the interface.
The suite contains **20 tests — 14 unit and 6 widget — and all pass.**

| Test file | Type | Count | What it covers |
|---|---|---|---|
| `test/facilities_cubit_test.dart` | Unit | 6 | Initial/loading/loaded states, load, search by name, empty result, insurance filter, filter reset |
| `test/insurance_cubit_test.dart` | Unit | 8 | Default scheme set, selection enabling submission, recommended badge, search by name and by category, no-match result, search reset, submission blocked without a selection |
| `test/insurance_screen_test.dart` | Widget | 4 | Screen renders all schemes, Continue starts disabled, selecting enables it, search filters the list, empty state renders |
| `test/widget_test.dart` | Widget | 2 | Loading spinner then facility list, out-of-stock indicator renders |

Results:

```
flutter analyze                      -> No issues found!
dart format --set-exit-if-changed .  -> 0 changed
flutter test                         -> 20 tests, all passed
```

Two notes worth stating in the report, because they demonstrate engineering
judgement rather than just tool output:

- The widget tests deliberately pump the **screen with its Cubit injected**
  rather than the whole application. The application root initialises Firebase
  and requests location permissions, both of which require platform channels and
  would make the tests depend on a device. Testing the screen in isolation keeps
  the suite deterministic.
- The widget tests are also the project's layout check: a `RenderFlex` overflow
  throws inside a widget test, so these tests catch visual defects that would
  otherwise appear only on a physical device during a demonstration.

Manual verification on hardware: the application was built and run on an Android
device (TECNO KI5k, Android 12 / API 31).

---

# 7. Known Limitations and Future Work

## 7.1 Known limitations

**Facility data is currently local sample data.** The facility list and search
operate over a dataset compiled into the application, not a live Firestore
collection. The Firestore integration itself is implemented and is exercised by
the insurance and profile features; the facility repository is the next
integration step. This is a deliberate sequencing decision under a fixed
deadline: the navigation, state management and UI were completed and tested
first, so that connecting the data source is a change in one layer rather than a
change across the app.

**The map is illustrative, not navigational.** The prototype shows a styled map
card; live mapping and turn-by-turn directions are not implemented, and no
mapping SDK is integrated.

**Security rules must be confirmed as deployed.** See section 5. The data model
assumes owner-scoped access; the rules file and the demonstration of a rejected
write are outstanding items.

**Emergency dialling depends on the device.** The SOS tab opens the platform
dialer with the correct number. On a device without telephony, or in an
emulator without a dialer, the call cannot be placed.

**Four screens are functionally complete but visually simplified.** Home,
Search, SOS and Profile work and are navigable, but do not yet reproduce the
visual detail of the Figma prototype — the policy card, the illustrated care
map, the trauma-centre list and the profile controls. The remaining work here is
styling, not behaviour.

**Single-platform verification.** The application was verified on Android. iOS
builds are configured but were not tested on hardware.

**No offline caching or push notifications.** The application requires
connectivity for authentication and for reading and writing user data.

## 7.2 Future work

- Implement the Firestore facility repository and seed it with verified facility
  records, replacing the local sample dataset.
- Publish and enforce the security rules described in section 5, with a test for
  each collection's denial path.
- Integrate live mapping and compute distance and travel time from the device's
  position rather than storing it.
- Build a verified insurance-acceptance database per facility, which is the
  single most requested piece of information in the user research.
- Add push notifications for duty rosters and stock updates, and offline caching
  of emergency numbers and first-aid guidance so the SOS tab works without
  connectivity.
- Localise the interface into English, French and Kinyarwanda, as indicated in
  the prototype.
- Add an administrative interface for facilities to maintain their own hours,
  accepted schemes and stock.

---

# Before you submit — checklist

- [ ] Every **[PENDING]** replaced with real content, or the claim removed
- [ ] ERD image embedded and each entity mapped to its Firestore collection
- [ ] `firestore.rules` committed and described
- [ ] Repository link opens in a private window, logged out
- [ ] Video link opens the same way
- [ ] Body Times New Roman 12 pt, headings 14 pt
- [ ] File named `Group#_Final_Project_Submission.pdf`
- [ ] Contribution tracker completed and attached
- [ ] Numbers in section 6 still true (`flutter test` count, `flutter analyze`)
