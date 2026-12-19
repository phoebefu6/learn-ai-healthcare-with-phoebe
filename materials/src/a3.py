from pagelib import *

SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'
OBS = "https://phoebefu6.github.io/learn-ai-observability-with-phoebe/"

# Harbour as built, from the map: (group, visits, predicted %, actual %)
CAL = [("0-1%", 1829, 0.3, 2.6), ("1-2%", 466, 1.4, 5.8), ("2-5%", 411, 3.1, 9.2), ("5-10%", 164, 7.0, 18.9),
       ("10-20%", 78, 13.9, 24.4), ("20-40%", 40, 26.4, 25.0), ("40-100%", 12, 54.0, 58.3)]


def clinic(x, y, fill="white"):
    """120 x 110: a clinic building with a roof, two windows and a door."""
    return [path(f"M{x} {y+34} L{x+60} {y} L{x+120} {y+34} L{x+120} {y+110} L{x} {y+110} Z", fill=fill),
            path(f"M{x+48} {y+110} L{x+48} {y+72} L{x+72} {y+72} L{x+72} {y+110}"),
            path(f"M{x+16} {y+52} L{x+36} {y+52} L{x+36} {y+70} L{x+16} {y+70} Z", fill="white"),
            path(f"M{x+84} {y+52} L{x+104} {y+52} L{x+104} {y+70} L{x+84} {y+70} Z", fill="white")]


def calrow(i, g, n, pred, act):
    y = 62 + i * 34
    return [label(40, y + 15, f"{g}, {n:,} visits", "S"),
            bar(160, y, max(3, round(pred * 8)), 10, "soft"), label(160 + max(3, round(pred * 8)) + 8, y + 9, f"{pred}%", "S"),
            bar(160, y + 13, max(3, round(act * 8)), 10, "mint"), label(160 + max(3, round(act * 8)) + 8, y + 22, f"{act}%", "S")]


def small(x, y, fill):
    """a clinic at half size: 60 x 55"""
    return f'<g transform="translate({x} {y}) scale(0.5)">' + "".join(p[0] for p in clinic(0, 0, fill)) + "</g>", ""


# example visits for the recalibration figure, placed on the log-odds scale: x = 550 + 85 * logit(p)
BEFORE = [(56, "0.3%"), (140, "0.8%"), (219, "2%"), (300, "5%"), (381, "12%")]
AFTER = [(163, "1.0%"), (247, "2.8%"), (326, "6.7%"), (407, "15.6%"), (488, "32.4%")]
TX = 363   # the 10% threshold on the same scale


PAGE = dict(
 level=3, accent="new clinic", aud=["Clinic and hospital operations leads, analysts and clinicians", "No code: the exercise runs in the page"],
 agenda=["Why a model weakens at a new site, what calibration is, and the local check", "Check it before go-live"],
 desc="The same alert, moved to a second clinic, catches far fewer urgent patients. Learn the difference between ranking (AUC) and calibration, what recalibration fixes and what it does not, and plan a local check before go-live.",
 sub="Larkspur's urgent-care alert was built on visits at North. Now Harbour wants it. Same software, same threshold, different patients and different habits. This session shows what happens to the alert when it moves, separates two things that can go wrong, and ends with a check to run before any model goes live at a new site.",
 intro_h2="Where this session sits",
 intro="Session 2 chose a threshold at <strong>Larkspur North</strong>, where the alert was built. Every number there was measured on North's own patients. This session moves the alert to <strong>Larkspur Harbour</strong>, the second constructed clinic. Larkspur, its patients and every number about them are made up for teaching; the reasons Harbour differs are constructed too. The studies, guidance and quotes are real, read on 19 December 2026. These sessions teach how to judge AI tools and the work around them, not how to diagnose or treat anyone, and nothing here is medical advice. <strong>Dataset shift</strong> means the data a model meets in use differs from the data it was built on.",
 win="You leave with a local-check plan for one model at one site: what to measure before go-live, for how long, what result stops it, who signs it off, and what is watched every month after.",
 parts=[
  dict(covers="the ranking weakens", h2="The same alert at a new clinic", mins=5,
   lede="Harbour serves an older area, and its nurses record readings differently. These are constructed reasons, but both kinds happen in real clinics. The alert's code did not change. Its results did: at the same 5% threshold, it catches 37% of Harbour's urgent patients, against 69% at North.",
   fig=fig("a3a", 340, "Two clinic buildings. Larkspur North, where the alert was built, on the left; Larkspur Harbour, the new site, on the right, with a page of readings recorded differently. A bell travels between them on an arrow: same alert, same threshold. Below, at a 5% threshold: North catches 83 of 120 urgent cases, 69%, AUC 0.905; Harbour catches 67 of 180, 37%, AUC 0.757.", "same code, same threshold, half the catch", [
     label(40, 34, "ONE ALERT, TWO CLINICS", "A"),
     *clinic(60, 56, "soft"),
     label(120, 192, "Larkspur North", "B", "middle"), label(120, 208, "where it was built", "S", "middle"),
     label(370, 70, "same alert, same threshold", "S", "middle"),
     bell(346, 80, "mint"),
     arrow(196, 152, 544, 152),
     *clinic(560, 56, "white"),
     doc(700, 74, 56, 72, "white", 3),
     label(620, 192, "Larkspur Harbour", "B", "middle"), label(620, 208, "older area; readings", "S", "middle"), label(620, 224, "recorded differently", "S", "middle"),
     label(40, 248, "AT A 5% THRESHOLD, SHARE OF URGENT CASES CAUGHT", "A"),
     label(40, 274, "North", "L"), bar(120, 262, 300, 16, "white"), bar(120, 262, 207, 16, "soft"), label(432, 274, "83 of 120 (69%), AUC 0.905", "S"),
     label(40, 302, "Harbour", "L"), bar(120, 290, 300, 16, "white"), bar(120, 290, 111, 16, "mint"), label(432, 302, "67 of 180 (37%), AUC 0.757", "S"),
     label(40, 324, "Constructed Larkspur numbers and reasons.", "N")]),
   cards=[("live", "What AUC measures", 3, "<p><strong>AUC</strong> is the chance that an urgent case scores above a non-urgent one, if you pick one of each at random. It measures <strong>ranking</strong>: does the alert put the urgent patients near the top? At North it is 0.905. At Harbour it is 0.757. A value of 0.5 is no better than a coin. Harbour's patients are ranked less well, so at any threshold more urgent patients sit below the line.</p>"),
     ("live", "Dataset shift, in the literature", 3, "<p>Samuel Finlayson and colleagues wrote in the New England Journal of Medicine in 2021: \"Dataset shift occurs when a machine-learning system underperforms because of a mismatch between the data set with which it was developed and the data on which it is deployed.\" They describe shifts in technology, in the population and setting, and in behaviour, such as how staff record things. Medical device regulators in the US, Canada and the UK name the remedy in their third principle of 2021: \"Clinical Study Participants and Data Sets Are Representative of the Intended Patient Population\".</p>"),
     ("self", "Hospitals leave fingerprints", 2, "<p>A 2018 study by John Zech and colleagues trained an image model to find pneumonia on chest X-rays from three hospital systems. The pneumonia rate was 34.2% at one and about 1% at the others, so \"merely sorting by hospital system achieved an AUC of 0.861\". The models could tell which hospital system an X-ray came from for 99.95% of images from one system and 99.98% from another. A model can learn the site instead of the patient, and then fail when the site changes. This is the one image model in these sessions; the lesson travels to any score.</p>")],
   story="<strong>A sepsis alert switched off.</strong> Finlayson and colleagues describe the sepsis model at the University of Michigan in 2020: \"in April 2020, the model had to be deactivated because of spurious alerting owing to changes in patients' demographic characteristics associated with the coronavirus disease 2019 pandemic.\" The patients changed, and fevers meant something different. Nobody changed the model. The clinic around it changed."),
  dict(covers="calibration", h2="Ranking is not the whole story: calibration", mins=5,
   lede="A model can rank patients in a sensible order and still give the wrong numbers. <strong>Calibration</strong> is whether predicted risk matches what happens: of visits given a 10% risk, do about 10 in 100 turn out urgent? At Harbour, the alert says the average visit has a 2.17% risk. The real rate is 6.0%. Almost every group is predicted too low.",
   fig=fig("a3b", 336, "Paired bars for seven groups of Harbour visits, by the risk the alert predicted, as built. Each pair shows predicted risk and the share that were urgent. 0-1%: predicted 0.3%, actual 2.6%. 1-2%: 1.4% and 5.8%. 2-5%: 3.1% and 9.2%. 5-10%: 7.0% and 18.9%. 10-20%: 13.9% and 24.4%. 20-40%: 26.4% and 25.0%. 40-100%: 54.0% and 58.3%. On the right, the average for all visits: predicted 2.17%, actual 6.0%.", "harbour's risks are too low in almost every group", [
     label(40, 34, "HARBOUR, AS BUILT: PREDICTED AND WHAT HAPPENED", "A"),
     bar(466, 26, 14, 10, "soft"), label(486, 35, "predicted risk", "S"), bar(580, 26, 14, 10, "mint"), label(600, 35, "share urgent", "S"),
     *[it for i, r in enumerate(CAL) for it in calrow(i, *r)],
     line(686, 60, 686, 290, dash=True),
     label(712, 96, "All 3,000 visits", "L"),
     bar(716, 207, 44, 43, "soft"), label(738, 201, "2.17%", "S", "middle"), label(738, 266, "predicted", "S", "middle"),
     bar(784, 130, 44, 120, "mint"), label(806, 124, "6.0%", "B", "middle"), label(806, 266, "actual", "S", "middle"),
     label(40, 320, "Constructed. Groups by the risk the alert gave; bars on one scale. North's groups sit much closer.", "N")]),
   cards=[("live", "Two questions, two answers", 3, "<p>Ask two separate questions of any risk score. <strong>Ranking</strong> (AUC): are the urgent patients near the top of the list? <strong>Calibration</strong>: when the score says 5%, is it about 5%? At North both answers are good: average predicted risk 2.05% against an actual 2.0%. At Harbour both got worse, and calibration got much worse: a visit the alert calls 3.1% turns out urgent 9.2% of the time.</p>"),
     ("live", "Why calibration matters for decisions", 3, "<p>Ben Van Calster and colleagues called calibration \"the Achilles heel of predictive analytics\" in 2019. They write: \"It is often overlooked that estimated risks can be unreliable even when the algorithms have good discrimination.\" Discrimination is their word for ranking. And: \"overestimation of risk leads to overtreatment. Conversely, underestimation leads to undertreatment.\" Harbour's alert underestimates, so a threshold chosen at North rings too rarely there.</p>"),
     ("self", "Two models, same ranking, twice the patients", 2, "<p>Van Calster and colleagues give a UK example. Two heart-risk tools had almost the same AUC in 2 million patients, 0.771 and 0.776. At a 20% threshold, one picked 110 per 1,000 men aged 35 to 74 for treatment; the other picked \"almost twice as many (206 per 1000 men)\" because it overestimated risk. Same ranking, very different workload. A threshold only means something if the scores are calibrated where they are used.</p>")],
   story="<strong>Higher PPV, fewer patients caught.</strong> At a 5% threshold, 22.8% of Harbour's alerts are urgent, against 14.6% at North. On its own, that looks better. It is the base rate from session 2: urgent cases are three times as common at Harbour, so more of any alert's hits are real. The same alert still misses 113 of Harbour's 180 urgent patients. A single good-looking number from a new site needs the other two beside it."),
  dict(covers="the local check and recalibration", h2="The local check, and what recalibration fixes", mins=5,
   lede="Before a model goes live at a new site, check it on that site's own recent visits. If the scores are too low or too high overall, they can be <strong>recalibrated</strong>: every score is moved by the same step, so the average matches the site's real rate. This fixes the level of the scores. It does not fix their order.",
   fig=fig("a3c", 290, "Five example visits drawn as dots on a risk scale, before and after recalibration. As built: 0.3%, 0.8%, 2%, 5% and 12%; only the last is above the 10% threshold line. Parallel arrows move each dot by the same step. Recalibrated: 1.0%, 2.8%, 6.7%, 15.6% and 32.4%; two are above the line. The order of the dots does not change. A box on the right gives Harbour's results at 10%.", "recalibration moves the level, not the order", [
     label(40, 34, "RECALIBRATION MOVES EVERY SCORE BY THE SAME STEP", "A"),
     line(TX, 66, TX, 214, dash=True), label(TX, 58, "10% threshold", "S", "middle"),
     *[it for x, t in BEFORE for it in (dot(x, 90, 7, "mint" if x > TX else "soft"), label(x, 78, t, "S", "middle"))],
     label(404, 94, "as built", "L"),
     *[arrow(x + 8, 98, x + 99, 182) for x, _ in BEFORE],
     *[it for x, t in AFTER for it in (dot(x, 190, 7, "mint" if x > TX else "soft"), label(x, 214, t, "S", "middle"))],
     label(510, 194, "recalibrated", "L"),
     box(596, 74, 244, 124, "Harbour, at a 10% threshold", ["As built: 130 alerts a year,", "36 of 180 caught.", "Recalibrated: 482 alerts a year,", "1.9 a day, 84 of 180 caught.", "AUC 0.757 before and after."], fill="white"),
     label(40, 252, "Example visits, constructed. Every visit keeps its place in the order; only the scale under them moves.", "L"),
     label(40, 274, "Dots are spaced on the log-odds scale, the scale the model uses inside, where the step is the same size.", "N")]),
   cards=[("live", "What recalibration did at Harbour", 3, "<p>Larkspur's data analyst moved every Harbour score up by the same step, so the average predicted risk became 6.00%, the real rate. The AUC stayed at 0.757, because nobody's place in the order changed. At a 10% threshold, alerts went from 130 to 482 a year, 1.9 a day, and urgent cases caught from 36 to 84 of 180. The threshold now means what the nurses think it means. More patients are caught, at the cost of more alerts.</p>"),
     ("live", "What it did not fix", 3, "<p>Recalibration fixes the level. It cannot repair a ranking that is weaker at Harbour. It can also overshoot at the top. After recalibration, the group predicted at 27.4% was urgent 19.7% of the time, and the group predicted at 55.5% was urgent 29.7% of the time. In the exercise chart, those top circles turn coral, far from the line. A recalibrated model still needs checking, group by group, on the site's own visits.</p>"),
     ("self", "Monitoring after go-live", 2, f"<p>The check does not end at go-live. Singapore's Health Sciences Authority, in its December 2025 guidelines for software medical devices, says: \"After deployment, collect real-world data to confirm that the software continues to remain safe and effective.\" It warns that \"the system's performance may deteriorate over time without detection.\" Singapore's AI in Healthcare Guidelines 2.0, March 2026, say monitoring \"should be conducted periodically to detect any anomalies or unexpected behaviour.\" For how to monitor a model in production, see <a href=\"{OBS}\">AI Observability</a>.</p>")],
   story="<strong>Harbour's silent three months.</strong> In the constructed Larkspur story, Harbour ran the alert silently for three months before go-live: scores were recorded, nobody was alerted, and the nurse lead's own triage carried on as before. Then the data analyst compared the scores with what happened. The average predicted risk was a third of the real rate. Switching it on as the vendor sheet suggested would have missed 113 of 180 urgent patients a year at the 5% threshold chosen at North.")],
 demo=dict(h2="Check it before go-live", lede="Compare the alert at North and Harbour in the exercise, recalibrate it for Harbour and see what changes, count the same results in the starter file, then write a local-check plan for one model at your own site.",
  fig=fig("a3d", 236, "Four steps: compare the two clinics, recalibrate for Harbour, count in the starter, write your local-check plan.", "compare it, recalibrate it, count it, plan the check", [
     small(64, 66, "soft"), small(150, 66, "white"),
     label(140, 172, "Compare two clinics", "B", "middle"), label(140, 190, "5 min", "S", "middle"), arrow(228, 90, 322, 90),
     dial(336, 56, "mint"), label(371, 172, "Recalibrate", "L", "middle"), label(371, 190, "6 min", "S", "middle"), arrow(420, 90, 468, 90),
     stack(482, 58, 80, 70, "soft"), label(522, 172, "Count in the starter", "L", "middle"), label(522, 190, "5 min", "S", "middle"), arrow(576, 90, 624, 90),
     doc(638, 46, 66, 84, "mint", 4), cells(720, 58, 4, 3, 28, 18, {(0, 0): "soft", (1, 1): "soft", (2, 2): "soft"}), label(726, 172, "Your local-check plan", "L", "middle"), label(726, 190, "6 min", "S", "middle"),
     label(30, 224, "A model that worked somewhere else has not yet worked here.", "N")]),
  widget='    <div id="ahc-bench" data-mode="shift"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Compare two clinics.</strong> Five minutes. In the exercise, press <em>North (where it was built)</em> with the threshold at <em>5%</em>. Write the AUC, the average predicted risk against the actual rate, and the urgent cases caught. Then press <em>Harbour (new site)</em> and write the same three.", "★ The two clinics, after you have tried", """
               North        Harbour
AUC            0.905        0.757
Predicted      2.05%        2.17%
Actual rate    2.0%         6.0%
Caught at 5%   83 of 120    67 of 180

Harbour: ranking weaker, and risks
far too low in almost every group."""),
   ("<strong>Recalibrate.</strong> Six minutes. Press <em>Recalibrated for Harbour</em>. Try <em>2%</em>, <em>5%</em> and <em>10%</em>, and press <em>As built</em> to compare. Write what changes and what does not. Then look at the chart: which circles are far from the line now?", "★ What changed, after you have tried", """
Average predicted   2.17% -> 6.00%
AUC                 0.757 -> 0.757
At 10%, as built    130 alerts, 36 caught
At 10%, recal.      482 alerts (1.9 a day),
                    84 of 180 caught
Now too high: the top groups, predicted
27.4% and 55.5%, were urgent 19.7% and
29.7% of the time."""),
   ("<strong>Count in the starter.</strong> Five minutes. Open <code>larkspur-visits-harbour.csv</code> from <a href=\"https://github.com/phoebefu6/learn-ai-healthcare-with-phoebe/tree/main/starter\">the starter</a>. Filter <code>risk_score</code> to 0.05 or more, count the rows and add up <code>urgent</code>. Compare with North's file from session 2. On paper, use the numbers in Part 1.", "★ The counts, after you have tried", """
Harbour, risk_score at or above 0.05
  rows (alerts in a year)   294
  urgent among them          67
  urgent in the whole file  180
  missed                    113
North, same filter: 567 rows, 83 urgent.
Half the visits, more urgent cases,
fewer caught."""),
   ("<strong>Your local-check plan.</strong> Six minutes. Pick one model your service runs or is buying, and the site it would go live at. Write: how it runs before go-live, what you measure, what result stops it, who signs it off, and what is watched each month after. Ask a partner to find the gap.", "★ Larkspur Harbour, a filled example", """
Before    run silently for 3 months: score
          every visit, alert nobody
Measure   AUC; average predicted against
          actual rate; each risk group;
          alerts a day and caught at
          the chosen threshold
Stop if   predicted and actual rates
          differ by more than the team
          agreed, or caught is below it
Signs     the medical director, after
          the data analyst's report
After     monthly: alerts, dismissals,
          confirmed urgent cases""")],
  bad=("A go-live with no local check", "Validated by the vendor at partner sites.\nThreshold: 5%, as at North.\nLocal data: not needed.\nMonitoring: if staff complain.\n\nWho would notice the alert catching\nhalf as many patients?")),
 scripts=SCRIPTS,
 home_h2="Before session 4", home=["For one model your service uses, find out where it was built and tested, and how those patients differ from yours.", "Ask for its average predicted risk and your site's real rate over the same months. Write both numbers side by side.", "Write the result that would make you switch the model off, before anyone needs it.", "Find who would see a monthly report on the model today. If nobody, write who should."],
 quiz=[dict(q="Harbour's scores are recalibrated so the average predicted risk matches the real 6.0%. What happens to the AUC?", a=1, o=["It rises to North's 0.905", "It stays at 0.757: the order of the patients does not change", "It falls, because more alerts ring", "It can no longer be measured"], why="Recalibration moves every score by the same step. It fixes the level, not the ranking, so the AUC is unchanged."),
  dict(q="At 5%, 22.8% of Harbour's alerts are urgent, against 14.6% at North. What does that show?", a=3, o=["The alert works better at Harbour", "Harbour's nurses record readings more carefully", "The threshold is too low at North", "Urgent cases are more common at Harbour, while it catches only 37% of them"], why="PPV rises with the base rate. Harbour's 6.0% rate lifts PPV even as the alert misses 113 of 180 urgent patients."),
  dict(q="A vendor says its alert needs no setup at a new site. Which check would most likely have caught Harbour's problem before go-live?", a=0, o=["A few months of silent scoring, comparing predicted risk with what happened", "A demonstration on the vendor's own test data", "Asking the vendor for its AUC", "Training the nurses on the alert screen"], why="Only the site's own visits show its base rate, its calibration and its ranking. A vendor's AUC from elsewhere cannot.")],
 sources=[(1, "Definition of dataset shift; Michigan's sepsis model deactivated in April 2020", "Finlayson SG et al., The Clinician and Dataset Shift in Artificial Intelligence, New England Journal of Medicine, 15 July 2021 (author manuscript). Read 19 December 2026"), (1, "Hospital system sorting alone reached AUC 0.861; models detected the hospital system of a radiograph", "Zech JR et al., Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs, PLOS Medicine, 6 November 2018"), (1, "Risks unreliable even with good discrimination; over- and underestimation; 110 against 206 per 1,000 men", "Van Calster B et al., Calibration: the Achilles heel of predictive analytics, BMC Medicine, 16 December 2019"), (1, "Principle 3: data sets representative of the intended patient population", "US FDA, Health Canada and UK MHRA, Good Machine Learning Practice for Medical Device Development: Guiding Principles, October 2021"), (1, "Collect real-world data after deployment; performance may deteriorate without detection", "Health Sciences Authority, Singapore, Regulatory Guidelines for Software Medical Devices, GL-04-R4, December 2025, pp. 16, 36"), (1, "Periodic monitoring after deployment", "Ministry of Health and Health Sciences Authority, Singapore, AIHGle 2.0, March 2026, p. 19"), (1, "The shift exercise: AUC, calibration and recalibration at both sites", "Calculated in the page from the constructed visits; a separate Python program gives the same results"), (0, "Larkspur North and Harbour, their visits, reasons and stories", "Constructed for teaching")],
 cheat=[("AUC", "Ranking: does an urgent case score above a non-urgent one?"), ("Calibration", "Does a 5% risk mean about 5 in 100?"), ("Dataset shift", "New patients or habits; the model did not change."), ("Recalibrate", "Fixes the level of scores, not their order."), ("Local check", "Score silently on your own visits before go-live."), ("Monitor", "Monthly: alerts, dismissals, confirmed cases.")],
 next="Sessions 2 and 3 judged a tool that gives a score, with counts and rates. Session 4 judges a tool that writes: an AI scribe drafting a visit note, checked line by line against what was said.")
