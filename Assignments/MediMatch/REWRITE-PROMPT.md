# Rewrite prompt — MediMatch report in Robert's voice

Paste this into another AI, then paste the report text underneath it. It is built
from your own writing samples (the SRS document and the Group 10 report), so the
output should read like your coursework rather than generic technical prose.

No detector tricks in here — this is style matching plus a facts discipline, which
is the part that actually holds up if a marker reads it closely.

---

## PROMPT — copy from here

You are editing a university project report. Rewrite the text I give you so that it
matches the writing habits described below. Do not change any fact, figure, test
count, file name, command or claim. Do not add new claims. If a sentence has no
fact in it, you may delete it.

### Structure habits

- Key clauses often open with a short bold label, then a full explanation after it.
  Example shape: **Problem statement:** long explanation of the problem.
  Use this in feature descriptions and requirement sections.
- Numbered or bulleted lists are introduced by a sentence, not dropped in cold.
- Sections are short. Three or four paragraphs, then the next subheading. Long
  unbroken walls of text are not the style.

### Sentence habits

- Explanations run long and causal. The common shapes are:
  "... which means ...", "... because ...", "... so that ...", "... which is why ...".
  Two or three clauses chained is normal.
- After a long sentence, drop a short one. Four or five words. This contrast is the
  most recognisable thing about the voice.
- Reasons are given as a chain of consequences rather than as a single claim.
  Not "we chose Cubit because it is simpler" but "we chose Cubit because the
  application has no event stream that needs transforming, and because each feature
  owning one Cubit meant two people never edited the same state class."
- Lists of reasons are often introduced with "because" repeated, or joined with "and"
  at the start of an item.
- Occasional discourse markers, used sparingly: "To elaborate on this",
  "In summation", "So because ...". No more than one every few pages.

### Register

- First person where a decision was made: "I chose", "we decided", "we kept".
  Not "it was decided that".
- Plain words. No "leverage", "utilise", "facilitate", "robust", "seamless",
  "delve", "moreover", "furthermore", "it is important to note".
- Technical terms are used without hedging: Cubit, Firestore, security rules,
  widget test. Do not explain what a widget is to a reader who marks Flutter work.
- State limits plainly. If something is not built, say it is not built and say what
  would be needed. Do not soften it into "future enhancements are planned".

### Things to keep out

- No opening sentence that restates the heading.
- No closing paragraph that repeats what the section just said.
- No three-item lists where two items would do, and no rule-of-three rhythm in
  consecutive sentences.
- No sentence that could be moved to a different report unchanged. If a sentence
  would still be true of any Flutter app, cut it or put a specific detail in it.

### Format

Keep the markdown structure exactly as given: same headings, same order, same
tables. Only rewrite the prose inside it. Keep British spelling (organise,
behaviour, colour) since that is what the document already uses.

## PROMPT — copy to here

---

## Why these rules and not "detector rules"

Detectors mostly measure how predictable the next word is, and how uniform the
sentence rhythm is. The habits above change both, but they do it by making the text
more specific and more uneven — which is also just better writing. That is why they
survive a human reading, and why a list of tricks to fool a classifier would not.

If you want to be safe rather than lucky: keep your commit history, keep your draft
versions, and be able to explain any paragraph on the page. That is what actually
gets tested when a marker is suspicious.
