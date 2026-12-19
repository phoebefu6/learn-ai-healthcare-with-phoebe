# Agent brief - every session page of learn-ai-healthcare-with-phoebe

Internal. Never link from a page. REPO = ~/Documents/Claude_Work/github_repo/learn-ai-healthcare-with-phoebe

You write CONTENT ONLY, as Python: one file per session, `REPO/materials/src/<code>.py`, defining `PAGE`.
`pagelib.py` adds all boilerplate. If your target file exists, do not overwrite it: report and stop.
Touch no other file. Never commit or push.

Build with: `cd REPO && python3 materials/build.py <code>`. It refuses to write a page that breaks a rule and says why.
Fix and rerun until it prints "wrote". Then LOOK at your figures:
`cd ~/Documents/claude_work/course-estate-audit && node shot-page.js learn-ai-healthcare-with-phoebe/courses/<file>.html /private/tmp/claude-504/ahcp-<code>`
and Read `/private/tmp/claude-504/ahcp-<code>-figs.png`. Fix overlaps, arrows crossing words, empty-looking or lopsided layouts.

## Read first
1. `REPO/materials/src/a1.py` and `a4.py`: copy the PAGE shape, depth and voice exactly. Match their length.
2. `REPO/materials/pagelib.py`: figure functions (box, label, arrow, path, line, dot, bar, net, person, screen, phone, doc, bell,
   dial, socket, door, brick, stack, cells, speech, fig, table, code). `cells(...)` draws a grid (a schedule, a table of visits).
   Do not use `code()` on this course: there is no code. Read the docstrings for sizes.
3. `REPO/materials/official-course-map.md`: all case numbers (sections 3 to 8), the seams (section 2), sources and the
   contested list (section 9). Quotes ONLY from `REPO/materials/sources-raw.md`, word for word, with the year. Keep quotes short.
4. `REPO/assets/model-live.js` for your session's exercise mode (open a built page to try it; button labels must match),
   and `REPO/materials/larkspur.py`, which defines every constructed visit, the note, the schedule and the vendor claims.

## Content rules
- Use ONLY numbers from the map. New small constructed details are fine when clearly part of the Larkspur story and
  consistent with it; say "constructed" at first use on the page (in `intro`) and in each Larkspur story. If you need a
  number the map does not have, compute it with `materials/larkspur.py` (import it) and list it
  in your reply so it can be added to the map; never estimate. Never
  invent a statistic, study, survey or real-company fact. Quote sources only with the map's words, in double quotes.
  Where the map says contested or an opinion, show both sides.
- Three parts. Each: covers, h2, mins 5, lede, fig, 2 to 3 cards (about 2 live and 1 self-study), story. At least one story
  per page uses a verified source from section 4 that fits; the others may be constructed Larkspur stories.
- The build-along (`demo`) is 22 minutes, four timed steps, hands-on with the learner's OWN clinic or service, or the starter; filled
  Larkspur example in the prompt boxes; one `bad` example. The output is the document in the title.
- Quiz: 3 questions testing judgement, not memory; 4 plausible options of similar length; vary `a` (0-based); `why` teaches.
- Where a sibling course owns a subject, link it once with its absolute URL and do not reteach it. Link other sessions by
  file name from `pagelib.S` only where useful.
- Every session should build on the previous one's document and hand over to the next (`next`).

## Voice (strict)
Plain, warm English for a busy operations lead, analyst or clinician who has never built a model and whose first language may not be English. Short sentences, common words. One idea per
sentence. Explain any term in the same sentence. Use the same word for the same thing. Say "the clinic manager", "the nurse lead", "the duty doctor", "the data analyst", "the vendor", "the patient",
"the medical director"; never name people; use they.
Avoid: leverage, robust, seamless, unlock value, landscape, synergy, stakeholders (say who), "it's not X, it's Y" patterns,
catchy fragments, rhetorical questions in series, lists of three for rhythm, idioms.
Never: em dash or en dash (hyphen only), "this course", draw, bet, cross marks, multiplication sign (write "times" or "by"),
any real employer or client of the author, salary or career promises, "built with".

## Figures (four per page: a, b, c in parts, d in the build-along; id = code + letter, e.g. "a4a")
- Draw the MECHANISM, and at least two figures per page must be led by drawn objects (a waiting room of people drawn as small figures with the urgent few shaded, a bell for an alert, a threshold drawn as a line across a row of scores, two clinic buildings, a speech bubble turning into a note line, a day of appointment slots, a person reading a vendor sheet), arranged so the picture
  explains the point before the words do. Real charts where there are numbers. Do not make four rows of boxes.
- Vary the composition inside the page: e.g. one scene, one chart, one map or table, one flow.
- Canvas 880 wide, margins 30. Drawn objects carry no text: put a `label` beside or below. Nothing may overlap; no line or
  arrow may cross text. Arrows start and end 4px away from shapes. Minimum 12px between neighbouring objects.
- Pale coral (fill="mint") marks the ONE thing the figure is about. Red only for a wrong way or a failure. `fill="pri"` gives white text.
- Text fit is enforced: the builder raises when words do not fit. Shorten words before growing boxes.
- `aria` describes the data and the point. `caption` states the takeaway in lower case.

Return only: each file path with one line of coverage, plus any contradiction you found in the map. No code in the reply.

## Extra rules here
- Larkspur Clinic, its sites, patients, visits, note, schedule and vendor are constructed. The WHO, FDA, Singapore and EU
  guidance, the papers and the cases in sources-raw.md are real and were read 19 December 2026. Say so once on each page.
- Every page says once, plainly, that it teaches how to judge AI tools and the work around them, not how to diagnose or
  treat anyone, and that nothing on it is medical advice. Never give a clinical recommendation. Clinical details stay
  as they are in larkspur.py.
- Explain each term at first use in plain words: alert, threshold, sensitivity (share of urgent cases the alert catches),
  specificity (share of other visits it leaves quiet), positive predictive value (share of alerts that are urgent),
  base rate (how common the condition is), AUC (chance an urgent case scores above a non-urgent one), calibration
  (whether predicted risk matches what happens), dataset shift, AI scribe, hallucination (text the model made up),
  no-show, overbooking, intended use, human oversight, change control plan.
- Exercise modes: threshold (a2), shift (a3), scribe (a4), schedule (a5), review (a6). `widget='    <div id="ahc-bench" data-mode="MODE"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n'`
  and `scripts=SCRIPTS` with SCRIPTS exactly as in a4.py (two script tags). a1 has no widget.
- Link the starter once in the build-along: `<a href="https://github.com/phoebefu6/learn-ai-healthcare-with-phoebe/tree/main/starter">the starter</a>`
  and name the file. There is always a way on paper.
- Never give away an exercise answer before the learner has tried: put it in the prompt box labelled "after you have tried".
- Contested items (map section 9): show both sides, say who said what and when, never settle them.
- Real cases (sepsis alert validation, the cost-as-need algorithm, scheduling bias, transcription hallucinations) are
  told only with the numbers and words in sources-raw.md, with the year. Name the vendor or product only if the source names it.
- Do not reteach what a sibling owns (map section 2): link it once.
- Percentages as "6%". Write "times" or "x", never the multiplication sign.
- "Session" wording: "session 3", never "module" or "track". Quote marks inside a Python string that is not triple-quoted: escape them.
