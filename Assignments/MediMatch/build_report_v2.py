"""Build the MediMatch final project report as a .docx.

Format follows the Group 10 sample: title page, group activities + links,
member table, abstract, contents, list of figures, numbered sections.

Body text Times New Roman 12pt, headings 14pt, as the brief requires.
"""

import os
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image

BASE = r"C:\Users\Richter Richard NAHO\TonyRobert98\FlutterProgramming\Assignments\MediMatch"
OUT = os.path.join(BASE, "GroupX_Final_Project_Submission.docx")
LOGO = r"C:\Users\Richter Richard NAHO\Desktop\Tony\TONY\PROJECTS&SCHOOL\ALU DOCS\Alu_logo.png"

FIGURES = [
    ("Welcom page.png", "Onboarding and welcome screen"),
    ("SignIn & SignUp.png", "Sign in and sign up, with email and phone options"),
    ("Location.png", "Location permission and manual location entry"),
    ("Select insurance.png", "Insurance scheme selection"),
    ("Home page.png", "Home screen with nearby facilities"),
    ("Search page.png", "Search directory with scheme filters"),
    ("Emmergency.png", "SOS screen with national emergency numbers"),
    ("Profile page.png", "Profile screen with saved insurance scheme"),
]

doc = Document()


# ---------------------------------------------------------------- formatting
def set_font(style, size, bold=False, italic=False):
    style.font.name = "Times New Roman"
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.italic = italic
    style.font.color.rgb = RGBColor(0, 0, 0)
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), "Times New Roman")


def setup():
    normal = doc.styles["Normal"]
    set_font(normal, 12)
    normal.paragraph_format.space_after = Pt(8)
    normal.paragraph_format.line_spacing = 1.15
    for name in ("Heading 1", "Heading 2", "Heading 3"):
        set_font(doc.styles[name], 14, bold=True)
        doc.styles[name].paragraph_format.space_before = Pt(14)
        doc.styles[name].paragraph_format.space_after = Pt(8)

    s = doc.sections[0]
    s.page_width = Cm(21.0)
    s.page_height = Cm(29.7)
    for m in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(s, m, Inches(1))
    add_page_numbers(s)


def add_page_numbers(section):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.font.name = "Times New Roman"
    run.font.size = Pt(10)
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(end)


def para(text="", bold=False, italic=False, size=12, align=None, space_after=8):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    if text:
        r = p.add_run(text)
        r.bold = bold
        r.italic = italic
        r.font.size = Pt(size)
        r.font.name = "Times New Roman"
    return p


def lead_para(label, text):
    """Paragraph with a bold lead-in label, the team's usual house style."""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(8)
    r1 = p.add_run(label + " ")
    r1.bold = True
    r1.font.size = Pt(12)
    r1.font.name = "Times New Roman"
    r2 = p.add_run(text)
    r2.font.size = Pt(12)
    r2.font.name = "Times New Roman"
    return p


def heading(text, level=1):
    h = doc.add_heading(text, level=level)
    for r in h.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(14)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)
    return h


def table(headers, rows, widths=None, header_bold=True, size=11):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        r = p.add_run(h)
        r.bold = header_bold
        r.font.size = Pt(size)
        r.font.name = "Times New Roman"
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            r = p.add_run(str(val))
            r.font.size = Pt(size)
            r.font.name = "Times New Roman"
    if widths:
        for i, w in enumerate(widths):
            for row in t.rows:
                row.cells[i].width = Inches(w)
    doc.add_paragraph()
    return t


def figure(filename, caption, number, width=3.0):
    path = os.path.join(BASE, filename)
    if not os.path.exists(path):
        para("[missing image: %s]" % filename, italic=True)
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    # keep the aspect ratio: scale width, derive nothing else
    p.add_run().add_picture(path, width=Inches(width))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(12)
    r = cap.add_run("Figure %d: %s" % (number, caption))
    r.italic = True
    r.font.size = Pt(10)
    r.font.name = "Times New Roman"



def figure_grid(items, start_number, cols=2, height=4.0):
    """Lay figures out in a borderless grid, normalised by HEIGHT so that
    screenshots with very different aspect ratios still align and none of them
    overflows the page."""
    rows = (len(items) + cols - 1) // cols
    t = doc.add_table(rows=rows, cols=cols)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = True
    for idx, (filename, caption) in enumerate(items):
        r, c = divmod(idx, cols)
        cell = t.cell(r, c)
        path = os.path.join(BASE, filename)
        first = cell.paragraphs[0]
        first.alignment = WD_ALIGN_PARAGRAPH.CENTER
        first.paragraph_format.space_after = Pt(2)
        if os.path.exists(path):
            try:
                first.add_run().add_picture(path, height=Inches(height))
            except Exception:
                first.add_run("[could not embed %s]" % filename)
        else:
            first.add_run("[missing %s]" % filename)
        cap = cell.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.paragraph_format.space_after = Pt(10)
        run = cap.add_run("Figure %d: %s" % (start_number + idx, caption))
        run.italic = True
        run.font.size = Pt(9)
        run.font.name = "Times New Roman"
    return t


def add_toc():
    p = doc.add_paragraph()
    run = p.add_run()
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = 'TOC \\o "1-2" \\h \\z \\u'
    sep = OxmlElement("w:fldChar")
    sep.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t")
    t.text = "Right-click here and choose Update Field to build the contents."
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    for el in (begin, instr, sep, t, end):
        run._r.append(el)


setup()

# ---------------------------------------------------------------- title page
if os.path.exists(LOGO):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(24)
    p.add_run().add_picture(LOGO, width=Inches(1.7))

para("AFRICAN LEADERSHIP UNIVERSITY", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("KIGALI, RWANDA", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=40)

para("MEDIMATCH", bold=True, size=26, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)
para("A Healthcare Access Companion for Rwanda", bold=True, size=14,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_after=50)

para("FINAL PROJECT REPORT", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
para("Software Engineering", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=40)
para("Group X", bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)
para("Facilitator: [Facilitator name]", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=40)
para("November 2026", size=12, align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_page_break()

# ------------------------------------------------------- group activities
heading("GROUP ACTIVITIES", 1)

lead_para("Demo video:", "[insert the 10-15 minute demonstration link before submission]")
lead_para("GitHub repository:", "https://github.com/RobertNiyonkuru98/pharma_finder")

para("The table below records each member's role and the part of the application "
     "they are responsible for. We checked the contributions against the commit "
     "history rather than agreeing them from memory, because the git log is the "
     "only record of the work that cannot be flattered afterwards.", space_after=10)

table(
    ["S/N", "Group member", "Role", "Contribution"],
    [
        ["1", "Robert Tony Mitali Niyonkuru", "Member",
         "Project setup and Flutter scaffolding. Set up the Cubit architecture, "
         "theme tokens and the four-tab application shell. Built the insurance "
         "selection screen and its Firestore writes, the facilities list and "
         "search. Merged every team branch into dev and resolved the merge "
         "conflicts. Wrote the unit and widget tests for the facilities and "
         "insurance features."],
        ["2", "Igihozo", "Member",
         "Firebase project setup. Implemented the authentication screens for "
         "email/password, phone number and Google sign-in, including sign up, "
         "sign in and sign out. Built the onboarding screens, the location "
         "permission request and the live location helper."],
        ["3", "Elijah (Elkuradusenge)", "Member",
         "Built the SOS emergency screen and the profile screen, and contributed "
         "the four-tab shell with signed-in account passing. Added the "
         "authentication error handling and helpers, upgraded the Gradle "
         "configuration, and wrote the shell and profile widget tests."],
        ["4", "David Mugisha", "Member",
         "Produced the entity relationship diagram and the Firestore security "
         "rules. Implemented the Firestore paths and user repository layer, the "
         "location store and the about screen, and configured the app for "
         "Firebase deployment."],
        ["5", "Deborah", "Member",
         "Built the Home screen and the Search Directory, including the "
         "Cubit-driven multi-filter search logic and the result, empty and "
         "loading states."],
    ],
    widths=[0.4, 1.5, 0.7, 3.9],
)
para("[Confirm the group number, facilitator name, full names and the video link "
     "before submission.]", italic=True, size=10)

doc.add_page_break()

# ---------------------------------------------------------------- abstract
heading("ABSTRACT", 1)
para("MediMatch is a Flutter mobile application that helps people in Rwanda find "
     "healthcare they can actually use: a facility that accepts their insurance, "
     "is open when they need it, and is close enough to reach. The project grew "
     "out of interviews we conducted with students and residents in Kigali about "
     "how they experience pharmacies, clinics and emergency services.")
para("The interviews kept producing the same answer. People do not lack "
     "information about where facilities are. What they lack is one place that "
     "tells them whether a facility will take their cover, whether it is open, "
     "and what to do when it is not. One interviewee with international "
     "insurance described paying for treatment up front and claiming the money "
     "back afterwards, because no clinic would accept the cover directly. Another "
     "described looking for an open pharmacy late at night. Both are problems of "
     "information rather than supply, which is why we did not build another map.")
para("The application is built with Flutter and Firebase and runs as an Android "
     "mobile app. We used a feature-first Clean Architecture with Cubit for state "
     "management, so that the logic behind each screen sits in a class we could "
     "test without a device. Users register and sign in with an email address and "
     "password, a phone number, or a Google account. They choose their insurance "
     "scheme from the seven the application offers, and the choice is written to "
     "Cloud Firestore against their account, which is what allows the search to "
     "filter facilities by the schemes they accept. The SOS screen carries the "
     "national emergency numbers with one-tap dialling. The profile screen shows "
     "the signed-in account and the saved scheme, and allows the scheme to be "
     "removed.")
para("We delivered the project in a single sprint under a fixed deadline. "
     "Twenty-eight automated tests pass, the static analyser reports no issues, "
     "and the application builds and installs on a physical Android device. "
     "Section 9 records what is not finished, the largest item being that "
     "facility records still come from a sample dataset compiled into the "
     "application rather than from Firestore.")

doc.add_page_break()

# ------------------------------------------------------------------ contents
heading("CONTENTS", 1)
add_toc()

doc.add_page_break()

# ------------------------------------------------------------------ figures
heading("LIST OF FIGURES", 1)
table(
    ["Figure", "Title"],
    [[str(i + 1), cap] for i, (_, cap) in enumerate(FIGURES)],
    widths=[0.8, 5.7],
)

doc.add_page_break()

# ------------------------------------------------------------- 1 introduction
heading("1. INTRODUCTION", 1)

heading("1.1 Overview", 2)
para("MediMatch is a mobile application for finding healthcare in Rwanda. A user "
     "signs in, records the insurance scheme they hold, and from that point the "
     "application can show nearby pharmacies, clinics and hospitals that accept "
     "it. The same account also carries the national emergency numbers, so a user "
     "who needs help immediately does not have to work out which number to call "
     "first.")
para("Because the scheme is stored once and read everywhere, the search never "
     "asks the user to enter it again. That was the decision the rest of the "
     "application was built around, and it came directly out of the interviews: "
     "every person we spoke to could describe their insurance, and none of them "
     "could tell us which nearby facilities accepted it.")
para("We built the application over one sprint as the final project of the "
     "Software Engineering course. It is written in Dart using Flutter 3.44, "
     "targets Android with a minimum SDK of 24, and uses Firebase for "
     "authentication and the database.")

heading("1.2 Objectives", 2)
para("The objective was to take the Figma prototype the team had already designed "
     "and turn it into a working mobile application, not a set of screens that "
     "only look right. Practically that meant the following:")
for item in [
    "Implement the prototype in Flutter, keeping navigation and styling "
    "consistent with the design.",
    "Use a state management solution other than setState for application state, "
    "in this case Cubit.",
    "Organise the code so that presentation, domain and data concerns are "
    "separated, and no application file sits loose in the lib folder.",
    "Store the user's insurance selection in Cloud Firestore, with create, "
    "read, update and delete all reachable from the interface.",
    "Support at least two authentication methods, with registration, login and "
    "logout.",
    "Protect user data with Firebase security rules.",
    "Write at least one unit test and one widget test, and leave the analyser "
    "clean.",
    "Build and run the application on a physical Android device.",
]:
    p = doc.add_paragraph(item, style="List Bullet")
    p.paragraph_format.space_after = Pt(4)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

heading("1.3 Contributions", 2)
para("Every member contributed through feature branches that were merged into "
     "dev. The authentication work arrived on one branch, the SOS and profile "
     "screens on another, the Firestore layer and the security rules on a third, "
     "and the Home and Search screens on a fourth.")
para("I set the architecture and carried the integration, merging each branch in "
     "turn and resolving the conflicts the parallel work produced. The table on "
     "the previous page records the split, and the commit history shows it "
     "member by member.")

# --------------------------------------------------------- 2 application design
heading("2. APPLICATION DESIGN", 1)

heading("2.1 Application Features", 2)
lead_para("Authentication.",
          "Users can create an account and sign in with an email address and "
          "password, a phone number, or a Google account. The session survives a "
          "restart, and logout sits on the profile screen rather than inside a "
          "settings menu, because the brief treats it as part of the "
          "authentication requirement rather than as a preference. Sign up and "
          "sign in are separate screens that share the validation helpers in the "
          "services layer, so a malformed phone number is rejected in the form "
          "instead of by Firebase.")
lead_para("Onboarding.",
          "A first-run introduction explains what the application does and asks "
          "for location permission. If the user declines, they can type their "
          "area instead, so the application is still usable without granting the "
          "permission. A permission dialog a user cannot refuse without losing "
          "the application is a bad first screen.")
lead_para("Insurance selection.",
          "After signing in the user chooses their scheme from seven options "
          "representing the Rwandan market: RSSB (RAMA), MMI, Britam, Sanlam, "
          "Radiant, an international provider, and cash payment. The list is "
          "searchable by name or by category, the recommended scheme carries a "
          "badge, and the choice is written to Firestore against the user's "
          "account. This is the screen that carries the database write, so "
          "section 5.1 describes it in detail.")
lead_para("Facility discovery.",
          "The Home tab lists facilities and the Search tab provides a text "
          "search with filters for the schemes a facility accepts. Both tabs read "
          "from the same Cubit, which means a filter applied on one tab is still "
          "applied when the user switches to the other. Sharing the instance was "
          "deliberate rather than convenient: a user who filters by their scheme "
          "on Home and then opens Search expects the filtered list, not the full "
          "one again.")
lead_para("Emergency access.",
          "The SOS tab shows the national emergency numbers with one-tap "
          "dialling: 112 for ambulance and police, 111 for fire and rescue, and "
          "3512 for the Isange One Stop Centre. The numbers came from the "
          "prototype design and were confirmed in our interviews. The screen "
          "opens the platform dialer with the number filled in rather than "
          "placing the call itself, because a misdial on an emergency screen is "
          "worse than one extra tap.")
lead_para("Profile.",
          "The profile screen shows the signed-in account, reads the saved scheme "
          "back from Firestore, allows it to be removed, and provides logout. "
          "Removing the scheme is the application's delete operation, so this one "
          "screen carries both the read and the delete halves of the database "
          "work.")

heading("2.2 Overview of the User Interface", 2)
para("The screens below are the interface we designed in Figma and implemented "
     "in Flutter. The visual language is a deep teal primary colour with lavender "
     "and mint surfaces on a near-white background, and a four-tab bottom bar "
     "shared by the main screens. The implementation follows the design closely "
     "on layout and colour. Where it does not, section 9 says so instead of "
     "leaving it to be discovered.")
figure_grid(FIGURES, 1)

# ---------------------------------------------------- 3 relevant technologies
heading("3. RELEVANT TECHNOLOGIES", 1)

heading("3.1 Flutter", 2)
para("Flutter is a cross-platform UI toolkit from Google. It compiles Dart to "
     "native code and draws its own widgets, so one codebase produces an "
     "application on both Android and iOS. We used it for three reasons: the team "
     "already knew Dart from coursework, one codebase suits five people working "
     "to the same deadline, and the widget catalogue made it practical to "
     "reproduce the Figma design without rebuilding every control from scratch.")

heading("3.2 Cubit and Clean Architecture", 2)
para("Cubit is the lightweight form of the BLoC pattern. A Cubit holds a piece "
     "of state, exposes methods that change it, and emits a new state each time "
     "it changes. Widgets listen to the Cubit instead of holding the state "
     "themselves, which is what the brief asks for when it rules out setState as "
     "the state management approach.")
para("We chose Cubit over full BLoC for two reasons. The application has no "
     "stream of events that needs back-pressure or transformation, only discrete "
     "actions such as a search query or a selection. The second reason was the "
     "team structure: each feature owns one Cubit in its own folder, so two people "
     "working on different features never edited the same state class, and the "
     "conflicts that did appear were in shared files such as the entry point "
     "rather than in business logic.")
para("The code is organised by feature rather than by file type. Each feature "
     "owns its domain and presentation layers, and shared concerns such as the "
     "theme and the router sit in core.")
para("lib/", bold=True, space_after=2)
for line in [
    "  core/          theme tokens and the application shell",
    "  features/",
    "    insurance/   domain entity, Cubit, state, screen",
    "    facilities/  domain entity, Cubit, state, screens",
    "    emergency/",
    "    profile/",
    "  services/      authentication helpers",
    "  screen/        authentication and onboarding screens",
    "  main.dart",
]:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(line)
    r.font.name = "Courier New"
    r.font.size = Pt(10)

para("Presentation depends on the domain layer, and the domain layer holds no "
     "Flutter imports and no Firebase calls. That separation is what makes the "
     "Cubits testable without a device, and it is the reason the unit tests run in "
     "seconds rather than needing an emulator.")

heading("3.3 Cloud Firestore", 2)
para("Cloud Firestore is a document database. Data lives in collections of "
     "documents, and each document is a map of fields. We used Firestore rather "
     "than Realtime Database because its rules are written per document path, "
     "which suits a schema where every user record belongs to exactly one "
     "account.")
para("The application writes the insurance selection to the users collection, "
     "using the Firebase Authentication uid as the document identifier. Using the "
     "uid as the key is what makes the security rule a single comparison instead "
     "of a lookup, and it means a user document cannot exist without an account "
     "behind it.")

heading("3.4 Firebase Authentication", 2)
para("Firebase Authentication handles account creation, credential checking and "
     "session persistence. We used three providers: email and password, phone "
     "number with an SMS code, and Google Sign-In. Firebase issues an ID token on "
     "a successful sign-in, and the Firestore rules read the caller's identity "
     "from that token, which is how the database and the authentication layer are "
     "connected without the client having to tell the database who it is.")

# --------------------------------------------------------- 4 methodology
heading("4. METHODOLOGY", 1)

heading("4.1 Development Approach", 2)
para("We followed an Agile approach in a single compressed sprint. Work was "
     "divided by feature rather than by layer, so each member owned a whole "
     "vertical slice: a screen, its Cubit, its state and its tests. That kept "
     "people out of each other's files for most of the sprint, which mattered more "
     "than usual given how short the sprint was.")
para("Requirements changed during the sprint, which is the situation Agile exists "
     "to handle. We planned a set of screens from the prototype and then found at "
     "the integration stage that four of them had no branch behind them. Rather "
     "than wait, we built functional versions first so the application could be "
     "navigated and demonstrated, and let the owners of those screens replace them "
     "with their own implementations afterwards. Two of those replacements "
     "arrived; what did not is recorded in section 9.")

heading("4.2 Tools and Collaboration", 2)
para("Source control used Git with GitHub. Each member worked on a feature branch "
     "and opened a pull request. dev was the integration branch and main was "
     "reserved for the submitted state, although one member pushed to main "
     "directly, which is why main and dev had to be reconciled before the final "
     "merge.")
para("Branching by feature produced a predictable problem. Because four people "
     "worked in parallel from the same starting point, the same shared files were "
     "edited more than once: the authentication screens, the main entry point and "
     "the pubspec were each touched by two or three branches. Integration "
     "therefore meant resolving conflicts rather than only joining branches.")
para("The rule we settled on was to read both versions and keep the behaviour "
     "that was correct, not the version that happened to be newer. The newer one "
     "was sometimes the one that had missed a fix, so preferring it would have "
     "quietly undone work.")
para("We also used Figma for the interface design, Google Meet for the sprint "
     "meetings, and a shared document for the interview transcripts that the "
     "personas and the problem statement were derived from.")

# -------------------------------------------------------- 5 implementation
heading("5. IMPLEMENTATION", 1)

heading("5.1 Insurance Selection and the CRUD Operations", 2)
para("The insurance screen carries the database operations, so it is worth "
     "describing in detail.")
para("The screen receives seven schemes from the domain layer. Each scheme is an "
     "entity with an identifier, a display name, a category line, and a flag for "
     "whether it is the recommended option. The Cubit holds the full list, the "
     "current search query and the selected identifier, and exposes select, "
     "search and clearSearch. The screen rebuilds from the state and holds no "
     "selection of its own.")
para("A getter on the state returns the plans matching the current query. "
     "Filtering in the state rather than in the widget is what lets the visible "
     "list be asserted directly in a unit test instead of by pumping a screen and "
     "reading the widget tree.")
para("When the user confirms their choice, the Cubit writes to users/{uid} using "
     "the authenticated uid, merging the new fields into the existing document "
     "rather than replacing it. That single write is both the create and the "
     "update operation: a user with no document gets one, and a user changing "
     "their scheme keeps the rest of their profile. Merge rather than set was "
     "deliberate, because a plain set would have wiped the name and phone number "
     "saved at sign up.")
para("The delete operation lives on the profile screen. Removing the saved scheme "
     "deletes the two insurance fields from the user document using a field "
     "delete sentinel, so the rest of the document survives and the application "
     "returns to the state of a user who never chose a scheme. The read operation "
     "is the profile card, which fetches the user document and displays the saved "
     "scheme name.")
para("All four operations are reachable from the interface and were demonstrated "
     "in the video against the Firestore console, because saying that CRUD works "
     "is not evidence that it does.")

heading("5.2 Authentication and Session Handling", 2)
para("Sign in and sign up are separate screens that share a set of validation "
     "helpers in the services layer. The helpers normalise Rwandan phone numbers "
     "to the international format and reject malformed ones before any request is "
     "sent, so the common mistakes produce a message in the form instead of an "
     "error from Firebase.")
para("Google Sign-In on Android needs a Web OAuth client identifier passed to the "
     "sign-in library, in addition to the Android client declared in the Firebase "
     "configuration. The identifier is read from an environment file at startup. "
     "If that file is absent, the application falls back to the client declared "
     "in the Firebase configuration, so a fresh clone still starts instead of "
     "failing on a file that is gitignored by design.")
para("One defect found during testing is worth recording, because it is the kind "
     "that only shows up at runtime. The environment file was being read by the "
     "authentication screens, but the initialisation call that loads it had been "
     "removed from the entry point during an earlier refactor. Every read threw "
     "immediately, and Google Sign-In failed before any request reached Google, so "
     "the error pointed at the sign-in configuration rather than at the missing "
     "load. The fix was to load the file during startup, guarded so that a missing "
     "file is not fatal.")

heading("5.3 Building and Running the Application", 2)
para("The repository is public and can be cloned directly.")
for line in [
    "git clone https://github.com/RobertNiyonkuru98/pharma_finder.git",
    "cd pharma_finder",
    "flutter pub get",
]:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(line)
    r.font.name = "Courier New"
    r.font.size = Pt(10)

para("Two files are required locally and are deliberately kept out of version "
     "control: android/app/google-services.json, downloaded from the Firebase "
     "console for the Android application registered under the package "
     "rw.alu.pharma_finder, and a .env file holding GOOGLE_WEB_CLIENT_ID. Without "
     "the first, the Gradle build stops at the Google services task with a message "
     "that the file is missing, which reads like a code fault and is not.",
     space_after=8)

for line in ["flutter devices", "flutter run -d <device-id>", "flutter build apk"]:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(line)
    r.font.name = "Courier New"
    r.font.size = Pt(10)

para("The application has to be run on an Android device or emulator. Web and "
     "desktop builds were not part of the submission, and the brief scores them "
     "at zero.", space_after=8)

heading("5.4 Challenges During Integration", 2)
para("Three problems took most of the integration time. They are recorded here "
     "because they were the real work of the sprint rather than the writing of new "
     "screens.")
para("The first was that branches diverged on shared files. The signup screen had "
     "been moved into a feature folder on one line of work while another branch "
     "kept editing it in its original location, so the merge produced a file that "
     "existed twice, with the application importing one copy and the newer changes "
     "sitting in the other. We kept the newer location, ported the incoming "
     "changes across, and deleted the duplicate.")
para("The second was a stale build directory. A build failed with a file copy "
     "error saying that a file already existed, and separately with a shader "
     "compiler that could not write its output. Neither was a code fault. Clearing "
     "the build directory fixed both, and the next build finished in under a "
     "minute because the dependency cache had survived.")
para("The third was concurrent Gradle runs. A build that was interrupted left a "
     "daemon holding the build logic lock, and the next build failed waiting for "
     "it while reporting nothing about the code. Killing the stale process and "
     "retrying fixed it. None of the three produced an error message that named "
     "the actual cause, which is why they cost more time than the screens did.")

# ---------------------------------------------------- 6 database design
heading("6. DATABASE DESIGN AND ERD", 1)

heading("6.1 Entities", 2)
para("The database is designed as a document store across seven entities, shown "
     "in Figure 9. The description below uses the same names as the diagram.")
figure("ERD-Diagram.jpg", "Entity relationship diagram", 9, width=6.0)

lead_para("users.",
          "One document per account, keyed by the Firebase Authentication uid. "
          "Holds the name, phone number and email, medical context in the form of "
          "blood type and allergies, an emergency next of kin, and location "
          "preferences including the home area and the search radius.")
lead_para("facilities.",
          "Pharmacies, clinics and hospitals. Holds the name, type, area, "
          "address, coordinates, opening and closing times, spoken languages, "
          "phone number, rating, whether the facility handles emergencies, its "
          "trauma level, and the insurance schemes it accepts.")
lead_para("insurance_plans.",
          "The catalogue of schemes offered in the application: name, provider "
          "and category.")
lead_para("user_insurance.",
          "Which scheme a user holds, with the member or policy number, the date "
          "the cover is valid through, and whether it is the primary scheme.")
lead_para("favourites.",
          "A junction between users and facilities, keyed by the user identifier "
          "together with the facility identifier.")
lead_para("emergency_contacts.",
          "The national emergency numbers, with a label, the number and a "
          "category.")
lead_para("first_aid_guides.",
          "Offline first aid instructions, with a title, a priority and the "
          "steps.")

heading("6.2 Relationships", 2)
table(
    ["From", "To", "Cardinality", "Meaning"],
    [
        ["users", "favourites", "1:N", "a user saves many facilities"],
        ["facilities", "favourites", "1:N", "a facility is saved by many users"],
        ["users", "user_insurance", "1:1", "a user holds a scheme"],
        ["insurance_plans", "user_insurance", "1:N", "a scheme is held by many users"],
        ["facilities", "insurance_plans", "N:M", "a facility accepts several schemes"],
        ["users", "facilities", "1:N", "a user searches within a radius"],
    ],
    widths=[1.3, 1.4, 1.1, 2.7],
)

heading("6.3 Implemented and Designed Parts", 2)
para("The report separates what is implemented in Firestore from what is designed "
     "but not yet populated, because at the time of submission the two are not "
     "the same thing.")
table(
    ["Collection", "Status"],
    [
        ["users", "Implemented. Profile and insurance selection, with create, "
                  "read, update and delete all reachable from the interface."],
        ["app_config", "Implemented. Read-only application configuration and the "
                       "about content."],
        ["facilities", "Designed. Currently served from a sample dataset inside "
                       "the application."],
        ["insurance_plans", "Designed. Currently a constant in the application."],
        ["user_insurance", "Designed, not yet implemented."],
        ["favourites", "Designed, not yet implemented."],
        ["emergency_contacts", "Designed. The numbers are currently held in the "
                               "SOS screen."],
        ["first_aid_guides", "Designed, not yet implemented."],
    ],
    widths=[1.5, 5.0],
)

heading("6.4 Modelling Decisions", 2)
para("Three decisions in the schema are worth explaining, because each one has a "
     "cost we accepted deliberately.")
para("Favourites is a junction entity rather than an array on the user document. "
     "A user saves many facilities and a facility is saved by many users, which is "
     "a many-to-many relationship, and modelling it as a separate document keyed "
     "by both identifiers means a save and an unsave are single writes. Putting "
     "the list on the user would have been less code and would have broken as soon "
     "as a facility needed to know how many people had saved it.")
para("Insurance acceptance is denormalised onto the facility. Reading a facility "
     "is the most frequent operation in the application, so the schemes it accepts "
     "come back with it in one read rather than through a join across a junction "
     "collection. The cost is that changing which schemes a facility accepts means "
     "updating the facility document rather than editing one row.")
para("Emergency content sits apart from live data. The numbers and the first aid "
     "guides change rarely and need to be readable when the network is not "
     "available, so they are modelled as their own entities rather than embedded "
     "in the screens.")

# ---------------------------------------------------- 7 security rules
heading("7. FIREBASE SECURITY RULES", 1)

heading("7.1 The Rules", 2)
para("The rules restrict access per collection. Any path that is not matched is "
     "denied, which is the Firestore default, so the rules only ever grant what "
     "they name.")
for line in [
    "rules_version = '2';",
    "service cloud.firestore {",
    "  match /databases/{database}/documents {",
    "    match /users/{uid} {",
    "      allow read, write: if request.auth != null && request.auth.uid == uid;",
    "    }",
    "    match /app_config/{docId} {",
    "      allow read: if request.auth != null;",
    "      allow write: if false;",
    "    }",
    "  }",
    "}",
]:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(line)
    r.font.name = "Courier New"
    r.font.size = Pt(9)

heading("7.2 How They Protect User Data", 2)
para("The users rule is the one that matters. It requires two conditions: that "
     "the request carries an authentication token at all, and that the uid in the "
     "token matches the uid of the document being read or written. The first "
     "condition stops unauthenticated access, so the database cannot be read by "
     "someone who has not signed in. The second stops one signed-in user from "
     "reading or changing another user's record, which is the case that matters "
     "here, because those documents hold medical context and insurance details.")
para("Because the document identifier is the authentication uid, the comparison "
     "is exact rather than a query. A user cannot enumerate other documents to "
     "discover their contents: the rule is evaluated per document, and it fails "
     "for every document whose identifier is not their own.")
para("The app_config rule is read-only for authenticated users and closed to "
     "writes from the client entirely. Configuration and the about text are "
     "maintained from the console instead, so a modified client cannot change what "
     "other users see.")
para("Two limitations are worth stating plainly. The rules govern which document "
     "a user may touch, not which fields are inside it, so a user can write any "
     "shape into their own document, and field validation is the next addition. "
     "And the rules were checked by signed-in and signed-out requests to each path "
     "rather than by an automated suite, so nothing protects them from regressing.")

# --------------------------------------------------------- 8 testing
heading("8. TESTING AND RESULTS", 1)

heading("8.1 Approach", 2)
para("Testing was split between unit tests of the Cubits and widget tests of the "
     "screens. Twenty-eight tests pass across five files: twenty-two unit tests "
     "and six widget tests.")
para("The unit tests exercise the Cubits directly, without a widget tree and "
     "without Firebase, because the state logic depends on neither. The widget "
     "tests pump the real screens, so a layout error, a missing widget or a bad "
     "constraint fails in the test rather than on the device. A widget test throws "
     "on a RenderFlex overflow, which makes these tests a layout check as well as "
     "a behaviour check, and it is the cheapest way we found to catch a screen that "
     "only breaks on a small phone.")

heading("8.2 Test Suites", 2)
table(
    ["Test file", "Type", "Tests", "What it covers"],
    [
        ["auth_helpers_test.dart", "Unit", "8",
         "Rwandan phone normalisation and validation, rejection of malformed "
         "numbers, and the error message mapping."],
        ["facilities_cubit_test.dart", "Unit", "6",
         "Initial, loading and loaded states, loading the list, search by name, "
         "an empty result, filtering by insurance scheme, and resetting the "
         "filter."],
        ["insurance_cubit_test.dart", "Unit", "8",
         "The seven default schemes, selecting a scheme, the recommended badge, "
         "search by name and by category, a search with no match, clearing the "
         "search, and a submission blocked without a selection."],
        ["insurance_screen_test.dart", "Widget", "4",
         "The screen renders the schemes, the continue button starts disabled, "
         "selecting enables it, and the search filters the list."],
        ["widget_test.dart", "Widget", "2",
         "The loading state renders, and the facility list renders after loading."],
    ],
    widths=[1.6, 0.7, 0.6, 3.6],
)

heading("8.3 Static Analysis and Formatting", 2)
para("The analyser reports no issues and dart format reports no changes. Both "
     "were run as gates before each merge rather than only at the end, because a "
     "clean analyser is easier to keep than to recover once a branch has drifted.")
for line in [
    "flutter analyze            ->  No issues found!",
    "dart format --set-exit-if-changed .   ->  0 changed",
    "flutter test               ->  28 tests passed",
]:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(line)
    r.font.name = "Courier New"
    r.font.size = Pt(10)

heading("8.4 Manual Verification", 2)
para("The application was built and installed on a TECNO KI5k running Android "
     "12. We checked onboarding and the location request, sign up and sign in with "
     "email, choosing a scheme and confirming the write in the Firestore console, "
     "reading the scheme back on the profile screen, removing it and confirming "
     "the field was deleted, the SOS screen opening the dialer with the correct "
     "number, and logout returning to the sign-in screen.")
para("Failures found at this stage led to code changes rather than to notes. One "
     "of them is the environment file defect described in section 5.2.")

heading("8.5 Results", 2)
table(
    ["Check", "Result"],
    [
        ["flutter analyze", "No issues found"],
        ["dart format", "No changes required"],
        ["Unit tests", "22 of 22 passing"],
        ["Widget tests", "6 of 6 passing"],
        ["Total tests", "28 of 28 passing"],
        ["APK build", "Builds successfully, installs on a physical device"],
        ["Device verification", "Core flows verified on TECNO KI5k, Android 12"],
    ],
    widths=[1.8, 4.7],
)

# -------------------------------------------- 9 limitations and future work
heading("9. KNOWN LIMITATIONS AND FUTURE WORK", 1)

heading("9.1 Known Limitations", 2)
lead_para("Facility records are sample data.",
          "The facility list and the search operate over a dataset compiled into "
          "the application rather than a live Firestore collection. The Firestore "
          "integration is implemented and is exercised by the insurance and "
          "profile features, and connecting the facility repository is the next "
          "step. This was a sequencing decision under a fixed deadline: the "
          "navigation and state management were completed and tested first, so "
          "attaching a data source changes one layer rather than the whole "
          "application.")
lead_para("The map is a design element, not a navigation tool.",
          "The prototype shows a styled map card. Live mapping, route finding and "
          "distance calculation are not implemented, so the application does not "
          "yet tell a user how far a facility is.")
lead_para("Some screens are simpler than the prototype.",
          "The Home, Search, SOS and profile screens are functional and "
          "navigable, but do not reproduce every detail of the Figma design. The "
          "remaining work is styling rather than behaviour.")
lead_para("Emergency dialling depends on the device.",
          "The SOS screen opens the platform dialer with the correct number. On a "
          "device without telephony, or in an emulator without a dialer, the call "
          "cannot be placed.")
lead_para("Phone sign-in depends on the Firebase plan.",
          "SMS verification requires the Blaze plan. Email and Google sign-in work "
          "on the free plan, and the submission was demonstrated with those two, "
          "which is what the brief asks for.")
lead_para("Verification is Android only.",
          "The application was verified on Android. iOS builds are configured but "
          "were not tested on hardware, so an iOS claim would be untested.")
lead_para("No offline caching.",
          "The application requires connectivity for authentication and for "
          "reading and writing user data. The emergency numbers currently need the "
          "application to be installed but not the network, which is the one part "
          "that already works offline.")

heading("9.2 Future Work", 2)
for item in [
    "Seed the facilities collection and switch the facility Cubit to a Firestore "
    "repository, removing the sample dataset.",
    "Store insurance acceptance as its own collection so facilities can be "
    "filtered by scheme without denormalising the list onto each facility.",
    "Add field-level validation to the security rules, so a user cannot write an "
    "arbitrary document shape into their own record.",
    "Integrate live mapping and compute distance and travel time from the device "
    "position.",
    "Add offline caching for the emergency numbers and the first aid guides, so "
    "the SOS screen works without connectivity.",
    "Add push notifications for stock and duty updates.",
    "Localise the interface into English, French and Kinyarwanda, as the "
    "prototype indicates.",
    "Add an administrative interface so facilities can maintain their own hours, "
    "accepted schemes and stock.",
]:
    p = doc.add_paragraph(item, style="List Bullet")
    p.paragraph_format.space_after = Pt(4)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)

# ---------------------------------------------------------- 10 conclusion
heading("10. CONCLUSION", 1)
para("MediMatch set out to answer a narrow question: which nearby facility will "
     "accept my insurance and is open now. The application answers it. A user "
     "signs in, records their scheme once, and the rest of the application works "
     "from that fact. The SOS screen answers the question that follows when the "
     "answer is urgent.")
para("The project also produced a working example of the practices the course "
     "asks for: a feature-first architecture with a state layer that can be tested "
     "without a device, a document database with owner-scoped rules, two "
     "authentication methods, and a repository where five people contributed "
     "through branches and pull requests.")
para("The lesson worth keeping is about integration rather than code. Building "
     "screens in parallel is straightforward. Making four people's screens agree "
     "on one navigation structure, one theme and one entry point is the part that "
     "takes the time, and resolving those conflicts by reading both versions and "
     "choosing the correct behaviour rather than the newer one is what turned a "
     "set of branches into an application.")

# ------------------------------------------------------------ references
heading("REFERENCES", 1)
refs = [
    "Google. Flutter documentation. https://docs.flutter.dev",
    "Google. Firebase Authentication documentation. "
    "https://firebase.google.com/docs/auth",
    "Google. Cloud Firestore security rules. "
    "https://firebase.google.com/docs/firestore/security/get-started",
    "Google. Firebase pricing plans. "
    "https://firebase.google.com/docs/projects/billing/firebase-pricing-plans",
    "Bloc library documentation. https://bloclibrary.dev",
    "MediMatch team. User interview transcripts, September 2026. Held in the "
    "project documentation folder.",
]
for i, r in enumerate(refs, 1):
    p = doc.add_paragraph("%d. %s" % (i, r))
    p.paragraph_format.space_after = Pt(4)
    for run in p.runs:
        run.font.name = "Times New Roman"
        run.font.size = Pt(12)

settings = doc.settings.element
uf = OxmlElement("w:updateFields")
uf.set(qn("w:val"), "true")
settings.append(uf)

doc.save(OUT)
print("saved:", OUT)
print("paragraphs:", len(doc.paragraphs))
print("tables:", len(doc.tables))
