from pagelib import *

SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'


def pair(y, said, note, kind, red=False):
    """one row: what was said, an arrow, the note line, and the kind of error"""
    return [box(40, y, 270, 40, "", [said], fill="white" if said else "none", dash=not said),
            arrow(318, y + 20, 362, y + 20),
            box(370, y, 270, 40, "", [note], fill=("mint" if note else "none"), dash=not note),
            label(660, y + 25, kind, "R" if red else "B")]


PAGE = dict(
 level=3, accent="AI scribes", aud=["Clinic and hospital operations leads, analysts and clinicians", "No code: the exercise runs in the page"],
 agenda=["What a scribe does, the four kinds of error, and the argument about time", "Audit the drafted note"],
 desc="An AI scribe listens to a visit and drafts the note. Learn the four ways a drafted note goes wrong, read what studies found about time saved, and audit a constructed note line by line against the visit.",
 sub="An AI scribe listens to a visit and drafts the clinical note. The doctor reads it, fixes it and signs it. The draft reads fluently even where it is wrong, and a fluent wrong line is easy to sign. This session names the four ways a note goes wrong, looks at what the studies say about time saved, and then has you audit a drafted note line by line.",
 intro_h2="Where this session sits",
 intro="Sessions 2 and 3 judged a tool that gives a score. A scribe gives text, and text is judged differently: line by line, against what happened. The example is a <strong>constructed visit at Larkspur North</strong>, made up for teaching, with no real patient. The studies and quotes are real, read on 19 December 2026. Nothing here is medical advice. An <strong>AI scribe</strong>, also called an ambient scribe, is software that records a visit, turns speech into text, and drafts a note from it. A <strong>hallucination</strong> is text a model wrote that has no source in what it was given.",
 win="You leave with an audit of a drafted note (what is wrong, what is missing, and which problems could harm the patient), a sign-off rule for your service, and a plan for auditing a scribe before you trust it.",
 parts=[
  dict(covers="what a scribe does", h2="From speech to a signed note", mins=5,
   lede="A scribe does three jobs in a row. It hears the visit and turns speech into words. It summarises those words into the shape of a clinical note. Then a clinician reads the draft and signs it. Errors can enter at each step, and the signature makes every line the clinician's.",
   fig=fig("a4a", 280, "A pipeline. Speech bubbles from the visit go into a transcript, then into a drafted note, then to a doctor who signs. Under each step, what can go wrong: mishearing; making up, leaving out or changing lines; and signing without reading.", "three steps, three places for errors to enter", [
     label(40, 34, "THE SCRIBE'S THREE STEPS", "A"),
     speech(40, 56, 150, 46, "\"Twice a day.\""),
     person(60, 128, "soft"),
     arrow(204, 104, 252, 104),
     cells(262, 62, 4, 4, 32, 16, {(0, 0): "soft", (1, 0): "soft", (2, 0): "soft", (3, 0): "soft"}),
     label(326, 158, "transcript", "S", "middle"),
     arrow(402, 104, 450, 104),
     doc(462, 56, 76, 96, "mint", 5),
     label(500, 172, "drafted note", "S", "middle"),
     arrow(552, 104, 600, 104),
     person(616, 70, "soft"), path("M672 130 L716 118 L720 124 L676 136 Z", fill="#FFFFFF"),
     label(660, 172, "signed", "S", "middle"),
     label(40, 214, "can mishear", "R"), label(262, 214, "can make up, leave out,", "R"), label(262, 230, "change, misattribute", "R"), label(600, 214, "can sign unread", "R"),
     label(40, 266, "Constructed. The signature makes every line the clinician's, whoever drafted it.", "N")]),
   cards=[("live", "Where errors enter", 3, "<p><strong>Hearing</strong>: speech-to-text can mishear a drug name, a number or a negation. <strong>Summarising</strong>: the language model can drop a line, merge two speakers, soften \"a little tightness\" into nothing, or add a normal-sounding finding nobody mentioned. <strong>Signing</strong>: a busy clinician can approve a draft that reads well. Each step needs its own check, and the last check is the person who signs.</p>"),
     ("live", "Made-up text is real, and rare", 3, "<p>Allison Koenecke and colleagues tested a widely used speech-to-text model, Whisper, in 2023 and found \"roughly 1% of audio transcriptions contained entire hallucinated phrases or sentences which did not exist in any form in the underlying audio.\" Of those, \"38% of hallucinations include explicit harms\". They note that in a patient note, a hallucination \"could include untrue lists of prescribed drugs\". Whisper is a general speech-to-text model, not a clinical scribe, but clinical scribes are built from the same kinds of parts.</p>"),
     ("self", "Consent and where the audio goes", 2, "<p>A scribe records patients. Before it is switched on, the patient should know, and the clinic should know where the recording and the text go, who processes them and for how long. Session 6 puts these on the go-live review. The WHO's 2024 guidance on large multi-modal models lists, among the risks in clinical care, \"Inaccurate, incomplete or false responses\".</p>")],
   story="<strong>Scale arrives before evidence.</strong> Kaiser Permanente's medical group in Northern California switched an ambient scribe on for 10,000 physicians and staff in October 2023. Its 2024 report says that in 10 weeks it \"has been used by 3,442 TPMG physicians to assist in as many as 303,266 patient encounters\". A tool can reach hundreds of thousands of notes before anyone has audited a few hundred of them."),
  dict(covers="the four kinds of error", h2="Four ways a drafted note goes wrong", mins=5,
   lede="Read the draft against the visit, one line at a time. Each line either matches what happened, or it fails in one of three ways: not said at all, said differently, or said by someone else. Then read the visit against the draft for the fourth way: something that should be in the note and is not.",
   fig=fig("a4b", 300, "Four rows from a second constructed visit, each with what was said on the left and the note line on the right. Left out: I live alone now, with no note line. Not said at all: no note source, note says no family history of heart disease. Said differently: twice a day became once a day. Said by someone else: the husband said he has been confused, the note says the patient reports confusion.", "match every line, then look for what is missing", [
     label(40, 34, "WHAT WAS SAID", "A"), label(370, 34, "THE DRAFTED NOTE", "A"),
     *pair(52, "Patient: \"I live alone now.\"", "", "Left out", True),
     *pair(110, "", "No family history of heart disease.", "Not said at all", True),
     *pair(168, "Patient: \"Twice a day.\"", "Takes it once a day.", "Said differently", True),
     *pair(226, "Husband: \"He's been confused.\"", "Patient reports confusion.", "Said by someone else", True),
     label(40, 290, "A second constructed visit, not the one in the exercise.", "N")]),
   cards=[("live", "The three ways a line fails", 3, "<p><strong>Not said at all</strong>: a hallucination, often a normal-looking finding, which can stop someone checking. <strong>Said differently</strong>: a number, a drug, a negation or a strength changed in the summary. <strong>Said by someone else</strong>: a relative's words written as the patient's. Who noticed something matters when the patient does not remember it.</p>"),
     ("live", "Omissions are the common error", 3, "<p>A 2026 review in Lancet Digital Health, by Yuhe Ke and colleagues in Singapore, found 52 studies of ambient scribes, of which \"only four randomised controlled trials\". It reports that \"Formal accuracy audits were uncommon, and when undertaken, reported substantial error rates, with omissions prominent in several evaluations.\" An omission is the hardest error to see: there is no wrong line to catch, only a missing one. Read the visit against the note, not just the note against the visit.</p>"),
     ("self", "Not every error is equal", 2, "<p>Sort errors by what they could do. A changed drug, a missing allergy, a made-up normal result: these could harm the patient. A tidier phrase or a reordered history usually could not. An audit that counts every error the same hides the few that matter. Mark each problem \"could harm\" or not, and report both counts.</p>")],
   story="<strong>Clinicians saw errors, sometimes.</strong> In the UCLA randomised trial of two scribes, published in November 2025, clinicians reported that \"clinically significant inaccuracies were noted \"occasionally\"\" on a five-point scale. Occasionally, across thousands of notes, is many notes. The trial's own authors say its secondary findings \"need confirmation in larger, multicenter trials.\""),
  dict(covers="time saved, contested", h2="How much time does a scribe save?", mins=5,
   lede="This is argued about, and both sides have data. Large totals come from very large numbers of visits. Controlled trials, which compare clinicians with and without a scribe, find smaller savings per note, and differences between products. Read the unit before the number.",
   fig=fig("a4c", 300, "Left: a tall stack labelled nearly 16,000 hours across 2,576,627 encounters, Kaiser Permanente, October 2023 to December 2024. Beside it, the same total divided by encounters: one small block, about 22 seconds an encounter. Right: two bars from the UCLA randomised trial: one product cut time in notes by 9.5 percent; the other showed no significant change.", "the same saving, read two ways", [
     label(40, 34, "ONE TOTAL, TWO SCALES", "A"),
     *[bar(40 + (i % 6) * 22, 210 - (i // 6) * 18, 18, 14, "soft") for i in range(48)],
     label(40, 238, "nearly 16,000 hours,", "L"), label(40, 254, "2,576,627 encounters", "S"),
     arrow(186, 150, 246, 150),
     bar(262, 196, 14, 14, "mint"),
     label(262, 238, "about 22 seconds", "L"), label(262, 254, "an encounter", "S"),
     line(440, 50, 440, 260, dash=True),
     label(470, 34, "UCLA TRIAL, NOVEMBER 2025", "A"),
     label(470, 76, "Time in notes, against usual care", "S"),
     bar(470, 92, 200, 22, "soft"), bar(470, 92, 181, 22, "mint"), label(680, 108, "-9.5%", "B"),
     label(470, 136, "Product one", "S"),
     bar(470, 156, 200, 22, "soft"), bar(470, 156, 197, 22, "tint"), label(680, 172, "no significant change", "L"),
     label(470, 200, "Product two", "S"),
     label(40, 290, "Kaiser figures from its research division, April 2025; 22 seconds is our division of its two numbers.", "N")]),
   cards=[("live", "The large side", 3, "<p>Kaiser Permanente's research division reported in April 2025 that between October 2023 and December 2024 the scribe \"was used by 7,260 TPMG physicians to assist in 2,576,627 patient encounters\", and that it \"saved nearly 16,000 hours in documentation time.\" A study across six health systems, published in October 2025, found the share of clinicians reporting burnout fell from 51.9% to 38.8% after 30 days, with no comparison group and two authors working for the vendor.</p>"),
     ("live", "The small side", 3, "<p>Divide Kaiser's total by its encounters and it is about 22 seconds per encounter, on average across everyone who used it. In the UCLA randomised trial, one product cut time in notes by 9.5% and the other \"exhibited no significant change\". In a University of Wisconsin trial, time on notes fell by 0.36 hours a day, and a fall in after-hours work stopped being significant once the top 3% of days were removed. Both sides are measuring something real. Ask which unit, which comparison group, and who paid.</p>"),
     ("self", "Count the review time", 2, "<p>A scribe moves work: less typing, more reading. A pilot that measures typing time and not careful reading time will report a saving that a careful clinician never gets. Measure the time from the end of the visit to a signed, checked note. Then audit a sample of the signed notes, because a fast signature on an unread draft also looks like a saving.</p>")],
   story="<strong>Fewer tired doctors, few minutes.</strong> The Wisconsin trial, published in November 2025 in NEJM AI, found the scribe \"reduced health care practitioners' work exhaustion/interpersonal disengagement but did not significantly increase professional fulfillment.\" Several studies point the same way: clinicians feel better with a scribe even where the minutes saved are small. That is a real benefit, and a different one from the time savings in a sales pitch.")],
 demo=dict(h2="Audit the drafted note", lede="Sort every line of a drafted note against the visit, find what the note left out, and mark what could harm the patient. Then write a sign-off rule and plan an audit for a scribe pilot of your own.",
  fig=fig("a4d", 236, "Four steps: sort the nine note lines, find what is missing, write a sign-off rule, plan a pilot audit.", "sort it, find the gaps, set the rule, plan the audit", [
     doc(40, 34, 70, 90, "mint", 5), dot(122, 50, 6, "pri"), dot(122, 74, 6, "soft"), dot(122, 98, 6, "soft"),
     label(84, 156, "Sort nine lines", "B", "middle"), label(84, 174, "8 min", "S", "middle"), arrow(146, 78, 190, 78),
     cells(204, 40, 3, 4, 30, 18, {(1, 0): "mint", (3, 0): "mint"}), label(249, 156, "Find what is missing", "L", "middle"), label(249, 174, "5 min", "S", "middle"), arrow(306, 78, 350, 78),
     person(364, 44, "soft"), path("M418 98 L460 86 L464 92 L422 104 Z", fill="#FFFFFF"), label(412, 156, "A sign-off rule", "L", "middle"), label(412, 174, "4 min", "S", "middle"), arrow(478, 78, 522, 78),
     cells(536, 40, 5, 4, 28, 18, {(0, 4): "soft", (1, 4): "soft", (2, 4): "soft", (3, 4): "soft"}), label(606, 156, "Your pilot audit", "L", "middle"), label(606, 174, "5 min", "S", "middle"),
     label(30, 222, "A note is checked line by line against the visit, and the visit is checked against the note.", "N")]),
  widget='    <div id="ahc-bench" data-mode="scribe"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show the four kinds of error.</p></noscript>\n',
  steps=[("<strong>Sort nine lines.</strong> Eight minutes. In the exercise, read the visit on the left. Then sort each line of the drafted note: matches the visit, not said at all, said differently, or said by someone else. Use the line numbers: t for what was said, n for the note.", "★ The sort, after you have tried", """
n1 matches (t2)        n6 matches (t11)
n2 said differently:   n7 not said at all:
   tightness became       no oxygen level
   "denies chest pain"    was measured
n3 said by someone     n8 said differently:
   else: the daughter     doxycycline became
n4 matches (t7)           amoxicillin
n5 matches (t10)       n9 matches (t13)"""),
   ("<strong>Find what is missing.</strong> Five minutes. Tick every spoken line the next clinician needs that the note does not carry. Then press <em>Check my audit</em>, and <em>Show every problem, and why it matters</em>.", "★ The gaps, after you have tried", """
Left out: t9   the penicillin allergy
          t14  standing blood pressure

6 problems: 4 wrong lines, 2 left out.
2 could harm this patient: n8 and t9.
Amoxicillin is a penicillin, and the
allergy that would have caught it is
missing from the same note."""),
   ("<strong>A sign-off rule.</strong> Four minutes. Open <code>larkspur-scribe-visit.md</code> from <a href=\"https://github.com/phoebefu6/learn-ai-healthcare-with-phoebe/tree/main/starter\">the starter</a>, or use paper. Write the rule Larkspur's doctors should follow before signing a drafted note, in three lines or fewer.", "★ One rule that would have caught both", """
Before signing, check against the visit:
1 every drug, dose and allergy
2 every number (readings, results)
3 who said each symptom or event
If a line has no source in the visit,
delete it."""),
   ("<strong>Your pilot audit.</strong> Five minutes. Plan an audit for a scribe pilot in a service you know: how many notes, who reads them against the recording, what you count, and what result would stop the pilot. Ask a partner to find the weak point in your plan.",)],
  bad=("A scribe pilot that cannot fail", "Measure: typing time only.\nAudit: none; doctors sign as usual.\nErrors: counted only if reported.\nComparison group: none.\n\nResult: time saved, no errors found. Roll out?")),
 scripts=SCRIPTS,
 home_h2="Before session 5", home=["If your service uses or is testing a scribe, ask for five signed notes and the recordings, and audit them with the four kinds of error.", "Write your service's sign-off rule in three lines, and ask one clinician whether it fits their day.", "Find one claim of time saved and write its unit: per note, per day, or a total. Then find the comparison group.", "List what would make you stop a scribe pilot, before it starts."],
 quiz=[dict(q="A drafted note says \"Oxygen level 97% on room air\", and nobody measured it. Which kind of error is it, and why does it matter?", a=2, o=["Said differently: the number is a little off", "Left out: the real reading is missing", "Not said at all: a normal-looking number that was never taken can stop someone checking", "Said by someone else: the nurse measured it"], why="Nothing in the visit supports the line. A made-up normal finding is dangerous because it looks reassuring."),
  dict(q="Why are omissions the hardest error to catch when reviewing a draft?", a=0, o=["There is no wrong line to see: you must read the visit against the note", "They are always minor", "Scribes never omit anything clinical", "Omissions only happen with poor audio"], why="A reviewer reading the note finds wrong lines. Only reading the visit against the note finds what is missing, which the 2026 review found prominent."),
  dict(q="A vendor says its scribe saved nearly 16,000 hours. What is the most useful next question?", a=3, o=["Which language model does it use?", "How many hours a year is that?", "Was it tested in Singapore?", "Across how many encounters, against what comparison, and including review time?"], why="Kaiser's total is about 22 seconds an encounter. Trials with a comparison group find differences of minutes, or none, depending on the product.")],
 sources=[(1, "Roughly 1% of transcriptions contained hallucinated phrases; 38% of those included explicit harms; untrue lists of prescribed drugs", "Koenecke A et al., Careless Whisper: Speech-to-Text Hallucination Harms, ACM FAccT 2024 (arXiv 2402.08021). Read 19 December 2026"), (1, "3,442 physicians, up to 303,266 encounters in 10 weeks", "Tierney AA et al., Ambient Artificial Intelligence Scribes to Alleviate the Burden of Clinical Documentation, NEJM Catalyst, 21 February 2024 (abstract)"), (1, "7,260 physicians, 2,576,627 encounters; nearly 16,000 hours", "Kaiser Permanente Division of Research news release, 1 April 2025"), (1, "One product -9.5% time in note, the other no significant change; inaccuracies occasionally", "Lukac PJ et al., Ambient AI Scribes in Clinical Practice: A Randomized Trial, NEJM AI, 26 November 2025 (abstract)"), (1, "-0.36 hours a day on notes; after-hours effect not robust; less exhaustion, not more fulfilment", "Afshar M et al., A Pragmatic Randomized Controlled Trial of Ambient Artificial Intelligence, NEJM AI, 26 November 2025 (abstract)"), (1, "Burnout 51.9% to 38.8% after 30 days, no control group", "Olson KD et al., JAMA Network Open, 1 October 2025 (abstract)"), (1, "52 studies, four randomised trials; omissions prominent", "Ke Y et al., Ambient digital scribes in health care: a scoping review, Lancet Digital Health, 27 November 2026 (abstract)"), (1, "Inaccurate, incomplete or false responses", "World Health Organization, Guidance on large multi-modal models, 2024, p. x"), (1, "The audit exercise and its problem counts", "Calculated in the page from the constructed visit; a separate Python program gives the same results"), (0, "Larkspur's visits, note and stories", "Constructed for teaching")],
 cheat=[("Three steps", "Hear, summarise, sign."), ("Four errors", "Not said, changed, wrong speaker, left out."), ("Read both ways", "Note against visit, visit against note."), ("Harm first", "Drugs, allergies, numbers, who said it."), ("Time claims", "Ask the unit and the comparison."), ("Sign-off", "No source in the visit: delete it.")],
 next="A scribe's errors fall on one note at a time. Session 5 looks at a model whose errors fall on groups of people: a no-show predictor deciding where extra patients are booked, and who ends up waiting.")
