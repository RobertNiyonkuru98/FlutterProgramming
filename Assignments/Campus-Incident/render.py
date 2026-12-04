#!/usr/bin/env python
"""Render every markdown doc in this folder to self-contained, print-ready HTML.

    python render.py            # render
    python render.py --check    # render, then verify the output contract

The doc list is discovered from disk, so there is no DOCS list to drift out of
sync. --check exits 0 only if every .md produced a fresh, deterministic .html.
"""
import glob
import hashlib
import os
import sys
import time

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))

CSS = """
:root{
  --ink:#0E1A1F; --muted:#6B7C84; --line:#DDE6E9; --soft:#F5F7F8;
  --brand:#2A5C6B; --brand-soft:#E4EEF1; --accent:#C75B39; --accent-soft:#FBE9E2;
  --green:#0F7A3D; --green-soft:#E4F5EA; --red:#B3392E; --red-soft:#FBE8E5;
}
*{box-sizing:border-box}
body{
  font-family:"Segoe UI",-apple-system,BlinkMacSystemFont,Inter,Roboto,Helvetica,Arial,sans-serif;
  color:var(--ink); line-height:1.66; max-width:940px; margin:0 auto;
  padding:56px 44px 100px; background:#fff; font-size:15.5px;
  -webkit-print-color-adjust:exact; print-color-adjust:exact;
}
h1{font-size:2.1em; line-height:1.18; margin:0 0 .1em; letter-spacing:-.025em; color:var(--brand)}
h1+h2{border:0; margin-top:.35em; color:var(--muted); font-weight:600; font-size:1.02em; padding:0}
h1+h2+h3{border:0;margin-top:.7em}
h2{font-size:1.38em; margin:2.4em 0 .7em; padding-top:.6em;
   border-top:2px solid var(--line); letter-spacing:-.012em; color:var(--brand)}
h3{font-size:1.1em; margin:1.9em 0 .5em; color:#16323A}
h3:first-of-type{margin-top:1.1em}
p{margin:.72em 0}
a{color:var(--brand); word-break:break-word}
strong{color:#0d0b17}
hr{border:0;border-top:1px solid var(--line);margin:2.3em 0}
hr+h2{border-top:0; margin-top:1.3em}
ul,ol{margin:.6em 0 .9em; padding-left:1.35em}
li{margin:.32em 0}
table{border-collapse:collapse; width:100%; margin:1.15em 0 1.6em; font-size:.91em}
th,td{border:1px solid var(--line); padding:9px 11px; text-align:left; vertical-align:top}
th{background:var(--soft); font-weight:650; font-size:.94em; color:#16323A}
tbody tr:nth-child(even){background:#fbfaff}
blockquote{margin:1.4em 0; padding:14px 20px; border-left:4px solid var(--brand);
  background:var(--brand-soft); border-radius:0 8px 8px 0}
blockquote p{margin:.35em 0}
code{background:#E9F0F2; padding:2px 6px; border-radius:4px; font-size:.87em;
  font-family:"Cascadia Mono",Consolas,"SF Mono",Menlo,monospace; color:#16323A}
pre{background:#12252B; border:0; border-left:4px solid var(--accent); border-radius:8px;
  padding:16px 18px; overflow-x:auto; margin:1.1em 0}
pre code{background:none; padding:0; font-size:.845em; line-height:1.6; color:#E7EFF2}
.meta{background:var(--brand-soft); border:1px solid #CFDDE2; border-left:4px solid var(--brand);
  border-radius:0 8px 8px 0; padding:14px 18px; margin:1.4em 0 1.8em; font-size:.93em; color:#16323A}
.footer{margin-top:3em; padding-top:1em; border-top:1px solid var(--line);
  color:var(--muted); font-size:.85em; text-align:center}
@page{size:A4; margin:15mm 13mm}
@media print{
  body{padding:0; max-width:none; font-size:10.2pt; line-height:1.48}
  h2{page-break-after:avoid} h3{page-break-after:avoid}
  table,blockquote,pre{page-break-inside:avoid}
  pre{background:#f6f4fe; border-left:4px solid var(--accent)}
  pre code{color:#1b1740}
  a{color:var(--ink); text-decoration:none}
}
"""

TPL = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>{css}</style>
</head><body>
{body}
</body></html>"""


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def render_all():
    """Render every .md in this folder. Returns (docs, failures)."""
    docs = sorted(glob.glob(os.path.join(HERE, "*.md")))
    failures = []
    for path in docs:
        name = os.path.basename(path)
        with open(path, encoding="utf-8") as f:
            text = f.read()
        md = markdown.Markdown(extensions=[
            "tables", "fenced_code", "sane_lists", "attr_list", "md_in_html", "nl2br",
        ])
        body = md.convert(text)
        body = body.replace("[ ]", "\u2610").replace("[x]", "\u2611")
        title = text.splitlines()[0].lstrip("# ").strip()[:90]
        out = os.path.join(HERE, os.path.splitext(name)[0] + ".html")
        try:
            with open(out, "w", encoding="utf-8") as f:
                f.write(TPL.format(title=title, css=CSS, body=body))
        except OSError as exc:
            failures.append((name, str(exc)))
            print("FAILED:", name, exc)
            continue
        print("wrote:", os.path.basename(out), os.path.getsize(out), "bytes")
    return docs, failures


def check(docs, failures):
    fails = list(failures)
    outs = [os.path.splitext(os.path.basename(d))[0] + ".html" for d in docs]

    def ok(name, cond, detail=""):
        print(("PASS  " if cond else "FAIL  ") + name + (f"   :: {detail}" if detail else ""))
        if not cond:
            fails.append(name)

    ok("at least one doc found", bool(docs), len(docs))
    ok("one html per md", all(
        os.path.exists(os.path.join(HERE, o)) for o in outs), outs)
    ok("no stray html", sorted(f for f in os.listdir(HERE) if f.endswith(".html")) == sorted(outs))

    # determinism: render again and compare hashes
    before = {o: sha(os.path.join(HERE, o)) for o in outs if os.path.exists(os.path.join(HERE, o))}
    render_all()
    after = {o: sha(os.path.join(HERE, o)) for o in outs if os.path.exists(os.path.join(HERE, o))}
    ok("output deterministic", before == after)

    # freshness: every output must be newer than the newest input
    newest_md = max(os.path.getmtime(d) for d in docs)
    ok("outputs newer than their sources",
       all(os.path.getmtime(os.path.join(HERE, o)) >= newest_md for o in outs))

    for o in outs:
        txt = open(os.path.join(HERE, o), encoding="utf-8").read()
        ok(f"{o}: document shell intact", "</html>" in txt and "font-family" in txt)
        ok(f"{o}: tables rendered", "<table>" in txt)
        ok(f"{o}: embedded html not escaped", '<div class="meta">' in txt and "&lt;div" not in txt)

    print()
    print("RESULT:", "ALL PASS" if not fails else f"{len(fails)} FAILED -> {fails}")
    return 0 if not fails else 1


if __name__ == "__main__":
    t0 = time.time()
    docs, failures = render_all()
    if "--check" in sys.argv:
        rc = check(docs, failures)
        print(f"({time.time() - t0:.1f}s)")
        sys.exit(rc)
    sys.exit(1 if failures else 0)
