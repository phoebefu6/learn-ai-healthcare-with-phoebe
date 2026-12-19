#!/usr/bin/env python3
"""Write index.html for learn-ai-healthcare-with-phoebe. Internal build script.

The knowledge-map data is serialised with json.dumps (never string interpolation).
Usage: python3 materials/build_landing.py
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
G, Y, O, R = "#34D399", "#FBBF24", "#FB923C", "#F87171"

from pagelib import S
META = {
 "a1": ("🩺", G, "Map the tasks in a clinic: where a model can suggest, who decides, and what happens when it is wrong.", ["Tasks", "Who decides", "When it errs"], None),
 "a2": ("🔔", G, "Why an alert with high accuracy can be wrong most times it fires, and what one threshold costs the nurses.", ["Base rate", "Threshold", "Alert load"], None),
 "a3": ("🏥", Y, "The same alert at a second clinic: the ranking weakens and the risk scores stop matching what happens.", ["Dataset shift", "Calibration", "Local check"], None),
 "a4": ("📝", Y, "Audit a note an AI scribe drafted against the visit itself: made-up lines, changed lines, things left out.", ["Scribes", "Hallucination", "Sign-off"], "the main exercise"),
 "a5": ("📅", O, "Predict no-shows, book extra patients, and see who ends up waiting when the model is wrong for some groups.", ["No-shows", "Overbooking", "Fairness"], None),
 "a6": ("✅", O, "A one-page go-live review: intended use, evidence from outside, change control, data, monitoring, a stop rule.", ["Oversight", "Privacy", "Go-live"], "final review"),
}
def rows(t):
    return [(S[c][0], META[c][0], S[c][1], META[c][1], META[c][2], META[c][3], META[c][4]) for c in S if c[0] == t]
LEADER, BUILDER = rows("a"), []
SHORT = {"a1": "Where AI helps", "a2": "Base rate", "a3": "New clinic", "a4": "AI scribes", "a5": "No-shows", "a6": "Go-live"}


def cards(rows, track):
    out = []
    for i, (f, icon, title, diff, blurb, _c, pill) in enumerate(rows):
        n = i + 1
        cnum = f"Session {n}"
        meta = f'\n        <span class="meta"><span class="pill amber">{html.escape(pill)}</span></span>' if pill else ""
        out.append(f'''      <a class="course-card" href="courses/{f}" style="--diff:{diff}">
        <span class="cicon">{icon}</span>
        <span class="cnum">{cnum}</span>
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(blurb)}</p>{meta}
      </a>''')
    return "\n".join(out)


def mindmap():
    sessions = []
    for rows in (LEADER, BUILDER):
        for f, _i, _t, diff, _b, concepts, _p in rows:
            key = f.split("-")[0]
            sessions.append({"label": SHORT[key], "href": "courses/" + f, "color": diff,
                             "concepts": [{"label": c, "href": "courses/" + f} for c in concepts]})
    return {"title": "AI in\nHealthcare", "centerColor": "#0A4F4F", "sessions": sessions}


def path(label, steps, note):
    parts = []
    for i, (code, f) in enumerate(steps):
        if i:
            parts.append('        <span class="parr">→</span>')
        parts.append(f'        <a class="pstep" href="courses/{f}">{code}</a>')
    return (f'      <div class="path"><b>{label}</b>\n' + "\n".join(parts) +
            f'\n        <span style="font-size:.82rem;color:var(--muted)">{note}</span>\n      </div>')


def main():
    donor_style = open(os.path.join(HERE, "landing-style.css")).read()
    L = {r[0].split("-")[0]: r[0] for r in LEADER}
    paths = "\n".join([
        path("🌱 New to AI in care", [(f"S{i}", L[f"a{i}"]) for i in range(1, 7)], "in order, one or two a week"),
        path("🏥 I run a clinic or service", [("S1", L["a1"]), ("S2", L["a2"]), ("S5", L["a5"]), ("S6", L["a6"])], "tasks, alert load, scheduling, go-live"),
        path("📊 I analyse health data", [("S2", L["a2"]), ("S3", L["a3"]), ("S5", L["a5"])], "base rates, shift and calibration, fairness"),
    ])
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Judge AI in a clinic before it touches patients: triage alerts and the base rate, models that move to a new site, AI scribes and the notes they draft, no-show prediction, and a go-live review. Six hands-on sessions on a constructed clinic.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn AI in Healthcare with Phoebe">
<meta property="og:description" content="Judge AI in a clinic before it touches patients: triage alerts and the base rate, models that move to a new site, AI scribes and the notes they draft, no-show prediction, and a go-live review. Six hands-on sessions on a constructed clinic.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-ai-healthcare-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-ai-healthcare-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Learn AI in Healthcare with Phoebe">
<meta name="twitter:description" content="Judge AI in a clinic before it touches patients: triage alerts and the base rate, models that move to a new site, AI scribes and the notes they draft, no-show prediction, and a go-live review. Six hands-on sessions on a constructed clinic.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-ai-healthcare-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Learn AI in Healthcare with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
<style>
{donor_style}</style>
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · AI applied</div>
    <h1>AI in <span class="accent">Healthcare</span></h1>
    <p class="sub">For clinic and hospital operations leads, the analysts who work with them, and clinicians handed an AI tool. Learn to judge an AI tool before it touches patients: how often its alerts are right, what changes when it moves to a new clinic, what an AI scribe gets wrong in a note, who waits when a scheduling model books extra patients, and what to ask before go-live. Every session after the first runs on a live model of a constructed clinic. It teaches judgement about tools, not diagnosis or treatment.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="6">6</b><span>sessions</span></div>
      <div class="stat"><b data-count="5">5</b><span>live exercises</span></div>
      <div class="stat"><b data-count="6">6</b><span>problems in one drafted note</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>The six sessions 🧾</h2>
      <p class="plede">Each session ends with one page for your own clinic or service. The worked example is Larkspur, a constructed network of walk-in clinics with two sites and a year of visits.</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "")}
    </div>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>building</span>
      <span><i style="background:#FB923C"></i>checked and explained</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Bring an AI tool your service uses or is being sold, or use Larkspur's.</p>
{paths}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Six stamps, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">The clinic is made up, and the guidance, the studies and the cases are real. Here is which is which.</p>
    </div>
    <table class="clean">
      <tr><th>What you will see</th><th>Status</th></tr>
      <tr><td>Larkspur Clinic, its patients, visits, note, schedule and vendor</td><td>Constructed for teaching, and labelled on the pages</td></tr>
      <tr><td>The starter: two visit files, a clinic day, a drafted note and a go-live template</td><td>Yours to keep and change. The CSV files open in any spreadsheet app and give the same counts as the exercises. <a href="https://github.com/phoebefu6/learn-ai-healthcare-with-phoebe/tree/main/starter">Read the starter</a></td></tr>
      <tr><td>Results of the exercises</td><td>Calculated in your browser from the constructed visits, and matched by a separate Python program. They show how the methods behave, not how any real clinic or tool performs. Nothing on these pages is medical advice</td></tr>
      <tr><td>WHO, US FDA, Singapore and EU guidance, the studies, the cases and the quotes</td><td>Read at the original source on 19 December 2026</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">All six sessions at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-ai-healthcare-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Next: <a href="https://phoebefu6.github.io/learn-ai-governance-with-phoebe/">AI Governance &amp; the EU AI Act ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mindmap(), indent=2, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
    with open(os.path.join(HERE, "..", "index.html"), "w") as f:
        f.write(page)
    print("wrote index.html")


if __name__ == "__main__":
    main()
