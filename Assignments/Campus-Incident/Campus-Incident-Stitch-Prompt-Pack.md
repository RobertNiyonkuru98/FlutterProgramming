# Campus Incident Reporting — Stitch Prompt Pack
### 7 screens, copy-paste ready

<div class="meta">
<b>Tool:</b> Google Stitch (stitch.withgoogle.com) · <b>Device:</b> Mobile · <b>Output:</b> 7 screens → Figma → Flutter<br>
<b>Rule that saves you hours:</b> one screen per prompt, and repeat the style block each time. Stitch does not reliably carry style across separate generations.
</div>

---

## 1. Design system

| Token | Value | Used for |
|---|---|---|
| Primary | `#6C4CF1` | buttons, active nav, selected chips, FAB |
| Primary dark | `#4B2FD1` | pressed states, hero gradient end |
| Background | `#F8F7FC` | screen background |
| Surface | `#FFFFFF` | cards |
| Border | `#E9E6F5` | 1px card and input borders |
| Ink | `#161325` | primary text |
| Muted | `#7A7791` | secondary text |
| **Submitted** | `#F5A623` on `#FFF4E0` | status chip |
| **In Progress** | `#4C6FFF` on `#E8EEFF` | status chip |
| **Resolved** | `#12A150` on `#E6F6EC` | status chip |
| Facilities | `#6C4CF1` on `#EFEBFE` | category tile |
| Water | `#0EA5E9` on `#E0F2FE` | category tile |
| Electricity | `#F59E0B` on `#FEF3C7` | category tile |
| Safety | `#EF4444` on `#FEE2E2` | category tile |
| Sanitation | `#14B8A6` on `#CCFBF1` | category tile |
| Font | **Inter** | headings 20–24 semibold, body 14, captions 12 |
| Radii | hero 24 · cards 16 · chips 999 · inputs 14 | |
| Icons | rounded outlined Material Symbols | |

> **Design note for the report:** the five category colours are deliberately distinct from the three status colours, so "Electricity (amber category)" can never be confused with "Submitted (amber status)". That is a real UI/UX decision you can defend on camera.

---

## 2. PROMPT 0 — run first (generates Home, sets the language)

```
Design a mobile app UI for a university campus incident reporting app called "CampusCare".

PLATFORM: mobile app screen, 390 x 844, Material 3, 8pt spacing grid, 20px screen margins.

STYLE: friendly, modern, trustworthy. Soft lavender background #F8F7FC, white cards with 16px corner radius, 1px #E9E6F5 border, very soft shadow, 16px internal padding. Primary violet #6C4CF1, gradient to #4B2FD1. Text #161325, secondary text #7A7791. Font Inter: headings 22px semibold, body 14px, captions 12px.

SIGNATURE COMPONENTS:
- Status chip: fully rounded pill, soft tinted background, 6px dot before the label, 12px medium text.
  Submitted = amber text #F5A623 on #FFF4E0. In Progress = blue text #4C6FFF on #E8EEFF. Resolved = green text #12A150 on #E6F6EC.
- Category tile: rounded 16px square with a soft tinted background and a centred outlined icon, label underneath in 11px.
- Circular avatar with initials on a violet tinted background.
- Bottom navigation: 4 items - Home, Reports, a raised circular violet "+" Report button in the centre, Profile. The centre button is larger and lifted above the bar.

SCREEN: Home.
- Top row: two-line greeting "Hello, Amina" in 24px semibold with a small waving-hand emoji, and beneath it "Keep our campus safe." in 13px muted. On the right, a bell icon with a small red dot, and a circular user avatar.
- Hero card: a rounded 24px card with a violet-to-purple gradient, 16px padding, containing the headline "See an issue on campus?" in 20px bold white, the subtext "Report it and help improve our learning environment." in 12px white at 85% opacity, and a white pill button "Report an Issue" with a small violet plus icon and a chevron on the right. Include a subtle illustration of a campus building in the corner.
- Section header row: "Report Summary" in 16px semibold on the left, "See all" as a small violet text link on the right.
- A row of four small stat cards: My Reports 12 (violet), In Progress 5 (blue), Resolved 4 (green), Submitted 3 (amber). Each card has a tinted icon circle at the top, a large bold number, and a small label underneath.
- Section header row: "Recent Reports" with "See all".
- A vertical list of three report rows. Each row: a small 56x56 rounded thumbnail image on the left, the report title in 14px semibold, a muted location line with a small pin icon, a muted relative time "2 hours ago", and a status chip on the right with a chevron. Rows: "Water shortage" / Student Residence / 2 hours ago / Submitted. "Broken classroom projector" / Block B / 1 day ago / In Progress. "Overflowing bin" / Cafeteria / 3 days ago / Resolved.
- Bottom navigation as described, with Home active in violet.
```

---

## 3. PROMPT 1 — Report an Incident

```
Mobile app screen, same CampusCare style: background #F8F7FC, white cards 16px radius with 1px #E9E6F5 borders, primary violet #6C4CF1, Inter font, 20px margins.

SCREEN: Report an Incident.
- App bar: back chevron on the left, title "Report an Incident" in 18px semibold, no other actions.
- Section label "Select a category" in 13px semibold.
- A grid of five category tiles, 3 per row then 2, each 96px tall: rounded 16px tile with a soft tinted background and a centred outlined icon, and the label beneath. "Facilities" (violet), "Water" (blue), "Electricity" (amber), "Safety" (red), "Sanitation" (teal). The "Facilities" tile is selected: solid violet background, white icon and white label, with a small check badge in the corner.
- Field "Title" with a 13px semibold label above a rounded 14px outlined input, single line, hint "Briefly describe the issue...".
- Field "Description" with a label above a rounded 14px outlined multiline textarea, 4 lines, hint "Provide more details about the issue... e.g. what happened, when, impact, etc.".
- Field "Location" with a label above a rounded dropdown field showing a pin icon and "Block B - Room 204" and a chevron.
- Field "Add a photo (optional)" with a label above a dashed 1px rounded 16px upload area, 90px tall, light lavender fill, containing a centred outlined camera icon and the text "Tap to add photos" in 12px muted, plus a small "up to 3" caption.
- A second variant beneath: the same photo area after selection, showing two 64x64 rounded thumbnail images with small round red "x" remove buttons in their corners, and a third dashed "+" add tile.
- Sticky bottom: full-width violet button "Submit Report" with 14px radius.
```

---

## 4. PROMPT 2 — Incident Details (use Experimental mode)

```
Mobile app screen, same CampusCare style: background #F8F7FC, white cards 16px radius with 1px #E9E6F5 borders, primary violet #6C4CF1, Inter font, 20px margins.

SCREEN: Incident Details.
- App bar: back chevron left, title "Incident Details", a three-dot overflow menu right.
- A hero image at the top: a full-width rounded 20px photo of a rusty tap with no water, 180px tall, with a small violet category pill "Water" overlaid in the top-left corner.
- Below the image: the title "Water shortage" in 20px bold, and on the same line to the right a status chip "In Progress" (blue pill).
- A metadata card with rows separated by hairlines: a pin icon and "Student Residence", a calendar icon and "Submitted on Oct 15, 2026 at 12:24 AM", a person icon and "Reported by Amina Hassan".
- Card "Status Timeline": a horizontal three-step progress tracker. Three circles connected by a line - step 1 "Submitted" (completed, filled violet, with a check), step 2 "In Progress" (current, filled violet with a ring, label in violet semibold), step 3 "Resolved" (upcoming, grey outline). Under each step a small muted timestamp: "Oct 15, 12:24 AM", "Oct 15, 2:30 PM", and a dash for the pending one. The connecting line is violet up to the current step and grey after it.
- Card "Description" with an 14px body paragraph: "There has been no water supply in the student residence since this morning. This is affecting many students on the 2nd floor. Kindly check and fix the issue."
- Card "Attached Photo" with one rounded 12px image, 160px tall.
- A second variant of this screen showing the STAFF view: an extra card at the bottom titled "Update Status" with three selectable pill buttons - Submitted, In Progress (selected), Resolved - a rounded multiline input labelled "Staff note", and a full-width violet button "Update Report". Show this variant without the staff card, and one with it, so we can compare student versus staff.
```

---

## 5. PROMPT 3 — My Reports / Browse

```
Mobile app screen, same CampusCare style: background #F8F7FC, white cards 16px radius with 1px #E9E6F5 borders, primary violet #6C4CF1, Inter font, 20px margins.

SCREEN: My Reports.
- Top header block: a circular avatar on the left with initials "AH" on a violet tint, the name "Amina Hassan" in 18px semibold, beneath it "Computer Science - Kigali, Rwanda" in 12px muted, and on the right a small violet-tinted pill badge reading "Student" in 11px semibold. A settings gear icon sits at the far right.
- A white card with four evenly spaced columns separated by thin dividers: "12 Total Reports", "3 Submitted", "5 In Progress", "4 Resolved". Each column has a large bold number on top and a small muted label beneath; the numbers are tinted amber, blue and green respectively for the last three.
- A horizontally scrollable row of filter chips: "All" (selected, violet filled, white text), "Submitted" (amber tint), "In Progress" (blue tint), "Resolved" (green tint). Unselected chips have a white background and 1px border.
- A search field below the chips: rounded, white, 1px border, search icon on the left, hint "Search reports or locations...".
- A vertical list of four report cards. Each card: a 60x60 rounded thumbnail on the left, the title in 14px semibold, a muted location line with a pin icon, a muted date line with a calendar icon, a status chip on the right, and a chevron.
  Rows: "Water shortage" / Student Residence / Oct 15 / Submitted. "Broken classroom projector" / Block B / Oct 14 / In Progress. "Overflowing bin" / Cafeteria / Oct 12 / Resolved. "Flickering corridor lights" / Hostel C / Oct 11 / Resolved.
- Also show a second variant: the EMPTY STATE - a soft lavender circle with an outlined document icon, heading "No reports yet" in 16px semibold, muted subtext "Reports you submit will appear here.", and a violet filled button "Report an Issue".
- Bottom navigation with the Reports tab active, and the raised centre "+" button.
```

---

## 6. PROMPT 4 — Login / Register

```
Mobile app screen, same CampusCare style: background #F8F7FC, primary violet #6C4CF1, Inter font, 20px margins.

SCREEN: Login.
- A generous top area: a rounded 24px violet gradient square 72x72 containing a white shield-and-alert glyph, centred. Beneath it the app name "CampusCare" in 26px bold #161325, and the tagline "Report it. Track it. Fix it." in 13px muted.
- A white card with 20px radius, 20px padding, containing:
  - Heading "Welcome back" 20px semibold, subtext "Sign in to continue" 13px muted.
  - Field "Email" with a rounded 14px outlined input, envelope icon on the left, hint "you@campus.edu".
  - Field "Password" with a rounded 14px outlined input, lock icon on the left, an eye toggle on the right, hint dots.
  - Show a validation error variant on the password field: red 1px outline, red helper text "Password must be at least 8 characters" with a small red alert icon.
  - A right-aligned small violet text link "Forgot password?".
  - Full-width violet button "Sign In" with 14px radius and a subtle shadow.
  - A centred muted line "Don't have an account?  Register" with "Register" in violet semibold.
- A thin divider with the centred muted label "or".
- A white outlined button with a small Google "G" logo and the text "Continue with Google".
- Also show a SECOND variant screen: Register, with fields Full Name, Student ID, Email, Password, Confirm Password, a small checkbox "I agree to the campus reporting guidelines", and a violet "Create Account" button. Show the Confirm Password field in its error state with helper text "Passwords do not match".
```

---

## 7. PROMPT 5 — Profile

```
Mobile app screen, same CampusCare style: background #F8F7FC, white cards 16px radius with 1px #E9E6F5 borders, primary violet #6C4CF1, Inter font, 20px margins.

SCREEN: Profile.
- App bar: back chevron left, title "Profile", a small "Edit" violet text button on the right.
- Centred header: a large 92px circular avatar with the initials "AH" in white on a violet gradient, a small camera badge on its bottom-right corner, the name "Amina Hassan" in 20px bold beneath it, the email "amina@campus.edu" in 12px muted, and a violet-tinted pill badge reading "Student" with a small shield icon.
- A white card with three evenly spaced stat columns separated by vertical dividers: "12 Reports", "4 Resolved", "5 In Progress". Large bold number, small muted label.
- A settings list card with outlined icons on the left, a label, and a chevron on the right, separated by hairlines:
  "My Reports" (document icon), "Notification Settings" (bell icon), "Help & Support" (question icon), "Privacy Policy" (shield icon), "About CampusCare" (info icon).
- A second variant of this screen showing the STAFF profile: the role badge reads "Staff Member" in blue instead of violet, an extra row "Department - Facilities" appears under the name, and the settings list gains a row "Staff Queue" with a small blue count badge showing "8".
- At the very bottom, on its own: a sign-out row with a logout icon and the text "Sign Out" in red #EF4444, no chevron.
```

---

## 8. PROMPT 6 — Staff Queue (staff-only screen)

```
Mobile app screen, same CampusCare style: background #F8F7FC, white cards 16px radius with 1px #E9E6F5 borders, primary violet #6C4CF1, Inter font, 20px margins.

SCREEN: Staff Queue.
- App bar: a small blue "STAFF" pill badge on the left instead of a menu icon, title "Incident Queue" in 18px semibold, a filter icon with a count badge on the right.
- Summary strip of three rounded stat chips in a row: "8 Open" (amber tint), "3 Urgent" (red tint), "12 Resolved this week" (green tint).
- A row of filter chips: "All" (selected, violet), "Submitted", "In Progress", "Resolved", plus a separate "Urgent" chip in red tint.
- A list of four queue cards. Each card is a white 16px radius card with a 5px vertical accent bar down the LEFT edge coloured by status, containing:
  - top row: a small category pill on the left (e.g. "Water" in blue tint), and on the right a status chip
  - middle: the report title in 15px semibold
  - a muted row with a pin icon and the location, and a clock icon and "2 hours ago"
  - a muted row with a person icon "Reported by Amina Hassan"
  - a bottom row with two small buttons on the right: a violet outlined button "Update" and a grey text button "Assign"
  Rows: "Water shortage" / Student Residence / Submitted. "Broken classroom projector" / Block B / In Progress. "Flickering corridor lights" / Hostel C / In Progress. "Overflowing bin" / Cafeteria / Resolved.
- Bottom navigation with an extra active state on a "Queue" item, shown in violet.
- Add a small banner at the very top of the list, in a soft blue tint with a shield icon: "Staff access - you can update report statuses." to make the role distinction visually obvious.
```

---

## 9. Refinement prompts

```
Make the status chips pill-shaped with a 6px solid dot before the label, and keep the background a soft tint of the text colour.
```
```
The category tiles should be perfectly square with equal 12px gaps between them, not stretched.
```
```
Reduce all card shadows to a very subtle elevation and keep the 1px #E9E6F5 border.
```
```
Add an empty state to the reports list: soft lavender circle, outlined document icon, heading, muted subtext, violet action button.
```
```
Show the loading state for the reports list as three grey skeleton cards with rounded placeholder bars.
```
```
Make the bottom navigation centre "+" button a raised 56px circle that overlaps the bar by 12px, in violet with a white plus.
```
```
Increase contrast on the secondary text: keep #7A7791 but raise the caption size to 12px and the weight to medium.
```
```
Re-render the incident details screen with a very long description so I can see how the card handles overflowing text.
```

---

## 10. Getting it into Figma

1. In Stitch, open a generated screen → **Copy to Figma**.
2. Open the **Figma desktop app**, create `CampusCare UI`, and paste (`Ctrl+V`). It arrives as editable layers.
3. Arrange the two flows side by side, labelled: **Student** (Login → Home → Report → My Reports → Details → Profile) and **Staff** (Staff Queue → Details + Update Status).
4. Label each frame with its Flutter filename (e.g. `report_form_screen.dart`).
5. Export all frames as PNG at 2x for the report screenshots.
6. Paste the Figma link into the GitHub README.

**Do not let design block code.** Screens 1–4 of the build order (`report_form` etc.) need no visual sign-off. Generate the design in the background and build the vertical slice meanwhile.

---

## 11. Tokens → Flutter

```dart
// lib/core/app_colors.dart
class AppColors {
  static const Color primary      = Color(0xFF6C4CF1);
  static const Color primaryDark  = Color(0xFF4B2FD1);
  static const Color background   = Color(0xFFF8F7FC);
  static const Color surface      = Color(0xFFFFFFFF);
  static const Color border       = Color(0xFFE9E6F5);
  static const Color ink          = Color(0xFF161325);
  static const Color muted        = Color(0xFF7A7791);

  static const Color submittedFg  = Color(0xFFF5A623);
  static const Color submittedBg  = Color(0xFFFFF4E0);
  static const Color inProgressFg = Color(0xFF4C6FFF);
  static const Color inProgressBg = Color(0xFFE8EEFF);
  static const Color resolvedFg   = Color(0xFF12A150);
  static const Color resolvedBg   = Color(0xFFE6F6EC);
}
```

<div class="footer">
<b>CampusCare</b> · Stitch Prompt Pack · 02 November 2026
</div>
