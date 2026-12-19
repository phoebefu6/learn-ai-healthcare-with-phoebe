from pagelib import *

SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'
ME = "https://phoebefu6.github.io/learn-model-evaluation-with-phoebe/"

# the mirrored threshold chart: (threshold, alerts a day, missed of 120)
ROWS = [("1%", 8.8, 8), ("2%", 5.5, 19), ("5%", 2.3, 37), ("10%", 1.0, 64), ("20%", 0.3, 87), ("30%", 0.1, 104), ("50%", 0.1, 111)]


def column(i, t, per_day, missed):
    x = 150 + i * 95
    f_up = "mint" if t == "5%" else "soft"
    f_dn = "mint" if t == "5%" else "red"
    up = max(3, round(per_day * 10))
    dn = max(3, round(missed * 0.9))
    return [bar(x, 160 - up, 50, up, f_up), label(x + 25, 160 - up - 6, f"{per_day:.1f}", "S", "middle"),
            label(x + 25, 177, t, "B" if t == "5%" else "L", "middle"),
            bar(x, 186, 50, dn, f_dn), label(x + 25, 186 + dn + 14, str(missed), "S", "middle")]


PAGE = dict(
 level=2, accent="base rate", aud=["Clinic and hospital operations leads, analysts and clinicians", "No code: the exercise runs in the page"],
 agenda=["Why accuracy misleads, what a threshold costs, and what alert fatigue looks like", "Choose a threshold"],
 desc="An alert that is 98% accurate can miss every urgent patient. Learn sensitivity, specificity and positive predictive value in plain words, see what one threshold costs the nurses, and read a real sepsis alert's numbers.",
 sub="An urgent-care alert looks at each walk-in visit and gives it a risk score. When the score passes a line, the alert rings. Where you draw that line decides how many urgent patients are caught, how many are missed, and how many times a day a nurse checks a patient who is fine. This session puts numbers on that choice.",
 intro_h2="Where this session sits",
 intro="Session 1 named the two ways an alert is wrong: a false alarm and a miss. This session counts them. The example is the urgent-care alert at <strong>Larkspur North, a constructed walk-in clinic</strong>; its visits and every number about them are made up for teaching. The studies and quotes are real, read on 19 December 2026. These sessions teach how to judge AI tools and the work around them, not how to diagnose or treat anyone, and nothing here is medical advice. An <strong>alert</strong> is a message that tells a person to look at one patient now. A <strong>threshold</strong> is the risk score at which it rings. The <strong>base rate</strong> is how common the condition is among the people being scored.",
 win="You leave with a threshold decision for one alert: the alerts a day your team can check, the urgent cases that threshold misses in a year, and the person who signs it off.",
 parts=[
  dict(covers="accuracy and the base rate", h2="Accuracy is the wrong first question", mins=5,
   lede="At Larkspur North, 2.0% of walk-in visits need urgent hospital care the same day: 120 of 6,000 in a year. When a condition is that rare, a rule that never alerts at all is right 98 times in 100. Accuracy rewards the rare thing for being rare. Ask instead how many urgent patients are caught, and how many alerts are real.",
   fig=fig("a2a", 296, "Fifty small figures stand for 6,000 visits at Larkspur North, 120 visits each; one is shaded: 1 in 50 visits is urgent, 2.0%. Below, a bell that never rings. Its accuracy bar is full at 98.0%, and its bar for urgent cases caught is empty: 0 of 120.", "a rule that never rings is 98% accurate and catches no one", [
     label(40, 34, "A YEAR OF VISITS AT NORTH, 120 VISITS TO EACH FIGURE", "A"),
     *[person(40 + (i % 25) * 26, 50 + (i // 25) * 40, "mint" if i == 17 else "soft", 0.42) for i in range(50)],
     label(712, 72, "1 in 50 is urgent", "L"), label(712, 90, "2.0% of 6,000 visits:", "S"), label(712, 106, "120 a year", "S"),
     line(40, 140, 840, 140, dash=True),
     bell(40, 160, "white"),
     label(104, 182, "accuracy", "S"), bar(210, 170, 588, 18, "soft"), label(806, 184, "98.0%", "B"),
     label(104, 216, "urgent caught", "S"), box(210, 204, 588, 18, fill="red", dash=True, rx=6), label(806, 218, "0", "R"),
     label(40, 252, "A rule that never rings is right about all 5,880 visits that were not urgent, and wrong about all 120 that were.", "L"),
     label(40, 280, "Constructed Larkspur numbers.", "N")]),
   cards=[("live", "Three questions instead of one", 3, "<p><strong>Sensitivity</strong> is the share of urgent cases the alert catches. <strong>Specificity</strong> is the share of other visits it leaves quiet. <strong>Positive predictive value</strong> (PPV) is the share of alerts that turn out to be urgent: the number the nurse feels at the desk. A rule that never alerts has a specificity of 100% and a sensitivity of 0%. Every alert trades one of these against another, and the trade depends on the base rate.</p>"),
     ("live", "Say it in people, not percentages", 3, "<p>Gerd Gigerenzer and Adrian Edwards argued in the BMJ in 2003 that risks are easier to understand as <strong>natural frequencies</strong>: counts of people. In their mammography example, \"Only seven of the 77 women who test positive actually have breast cancer, which is one in 11 (9%).\" For Larkspur North at a 5% threshold: of 6,000 visits, 120 are urgent. The alert rings for 83 of them, and for 484 of the 5,880 others. So 567 alerts, and 83 of those are urgent: about 1 in 7.</p>"),
     ("self", "Why the base rate moves PPV", 2, "<p>Keep the alert exactly the same and move it to a place where the condition is three times as common. The same share of urgent cases is caught, but there are more of them among the alerts, so the share of alerts that are urgent goes up. PPV is not a property of the model alone. It belongs to the model and the people it is used on. Session 3 sees this at Larkspur Harbour, where 6.0% of visits are urgent.</p>")],
   story="<strong>The question the data analyst asked.</strong> In session 1's constructed meeting, the vendor said the alert was 98% accurate. The data analyst asked for three other numbers instead: how many urgent cases it caught, how many alerts a day it would make, and how many of those were urgent. The vendor's answer at a 5% threshold: 83 of 120, 2.3 a day, about 1 in 7. All three are in the table in Part 2."),
  dict(covers="the threshold is a choice", h2="The threshold is a choice, and someone pays for it", mins=5,
   lede="The model gives a score. People choose where it rings. A low threshold catches more urgent patients and buries the nurse in alerts. A high one keeps the desk quiet and lets more urgent patients through. There is no setting with no cost. The choice is which cost, paid by whom.",
   fig=fig("a2b", 344, "A mirrored bar chart for the alert at Larkspur North at seven thresholds. Upward bars: alerts a day, 8.8 at 1%, 5.5 at 2%, 2.3 at 5%, 1.0 at 10%, 0.3 at 20%, 0.1 at 30% and 50%. Downward bars: urgent cases missed in a year, 8, 19, 37, 64, 87, 104, 111. The 5% column is shaded.", "every threshold buys fewer alerts with more missed patients", [
     label(40, 34, "ONE ALERT, SEVEN THRESHOLDS, LARKSPUR NORTH", "A"),
     label(40, 110, "Alerts a day", "L"), label(40, 126, "nurse's work", "S"),
     label(40, 177, "Threshold", "S"),
     label(40, 236, "Urgent cases", "L"), label(40, 252, "missed in a year", "S"), label(40, 268, "(of 120)", "S"),
     *[it for i, r in enumerate(ROWS) for it in column(i, *r)],
     label(40, 314, "At 5%: 567 alerts a year, 83 of 120 caught, about 1 in 7 alerts urgent, 6.8 alerts checked per case found.", "L"),
     label(40, 334, "Constructed Larkspur numbers, from the table in this part.", "N")]),
   cards=[("live", "The table behind the chart", 3, table(["Threshold", "Alerts a day", "Caught (of 120)", "Missed", "Alerts that were urgent", "Alerts per case found"], [["1%", "8.8", "112", "8", "5.1%", "19.7"], ["2%", "5.5", "101", "19", "7.4%", "13.5"], ["5%", "2.3", "83", "37", "14.6%", "6.8"], ["10%", "1.0", "56", "64", "23.0%", "4.3"], ["20%", "0.3", "33", "87", "41.2%", "2.4"]]) + "<p>At 5%, specificity is 91.8%, which sounds high. It still means 484 quiet visits a year get an alert. Raise the threshold to 10% and alerts fall to 1.0 a day, while missed urgent cases rise from 37 to 64.</p>"),
     ("live", "Who pays for each setting", 3, f"<p>Go back to session 1's two errors. A false alarm costs the nurse lead a few minutes and the patient some worry. A miss costs a patient who needed hospital care that day. The column <em>alerts per case found</em> is the nurse's side: at 5%, 6.8 checks for each urgent patient found. The column <em>missed</em> is the patient's side. Write both down, and name who agreed to them. For ROC and precision-recall curves, which show every threshold at once, see <a href=\"{ME}\">Model Evaluation</a>.</p>"),
     ("self", "A threshold is a workload decision", 2, "<p>Start from what the team can check, not from what the model can do. If the nurse lead says the front desk can properly check two alerts in a day of about 24 visits, the table rules out 1% and 2% at once. A threshold set without that conversation is set by whoever configured the software. Record who set it, when, and the date it will be looked at again.</p>")],
   story="<strong>The base rate in a vendor's own study.</strong> A 2019 paper with an Epic author reported that the company's sepsis model had a positive predictive value of 0.44 at a threshold of 5, at five hospitals where 18% of hospital stays involved sepsis. Sepsis is a life-threatening reaction to an infection. At Michigan Medicine in 2021, where 7% of stays involved sepsis, the same model's PPV was 12% at a threshold of 6. Part of that gap is the base rate, and part is the threshold, before any question of how good the model is."),
  dict(covers="alert fatigue and a real case", h2="Alert fatigue, and a real sepsis alert", mins=5,
   lede="When most alerts are false alarms, people stop reacting to them. This is called alert fatigue. Whether clinical alerts help patients, given that, is argued about, and both sides have evidence. Read the numbers, the study design and who wrote it before you take a side.",
   fig=fig("a2c", 300, "Left: an AUC scale from 0.5 to 1.0. Epic's internal documentation reported 0.76 to 0.83, shown as a band; Michigan Medicine measured 0.63, shown as a shaded dot well below it. Right: eight bells, one shaded, for the study's count of about eight alerts to check for each real sepsis case. 6,971 alerts for 38,455 patients; 12% of alerts were sepsis; 1,709 of 2,552 sepsis cases missed.", "a lower AUC than promised, and one real case in eight alerts", [
     label(40, 34, "AUC: SAME MODEL, TWO MEASUREMENTS", "A"),
     line(60, 100, 400, 100),
     bar(237, 90, 47, 20, "soft"), label(260, 78, "Epic's own: 0.76 to 0.83", "S", "middle"),
     dot(148, 100, 8, "mint"), label(148, 130, "Michigan, 2021: 0.63", "B", "middle"),
     label(60, 154, "0.5", "S", "middle"), label(230, 154, "0.75", "S", "middle"), label(400, 154, "1.0", "S", "middle"),
     label(40, 190, "AUC: the chance a patient with sepsis", "S"), label(40, 206, "scores above a patient without it.", "S"),
     line(440, 48, 440, 220, dash=True),
     label(470, 34, "ALERTS TO CHECK FOR EACH REAL CASE", "A"),
     *[bell(470 + i * 46, 56, "mint" if i == 0 else "white", 0.8) for i in range(8)],
     label(470, 134, "6,971 alerts for 38,455 patients (18%)", "L"),
     label(470, 152, "12% of alerts were sepsis", "S"),
     label(470, 170, "1,709 of 2,552 sepsis cases missed (67%)", "R"),
     label(40, 252, "Wong and colleagues, Michigan Medicine, JAMA Internal Medicine, June 2021. Alert at a score of 6 or higher.", "N"),
     label(40, 272, "The study counted about 8 alerts to check for each real case. The bells illustrate that count.", "N")]),
   cards=[("live", "What Michigan measured", 3, "<p>In 2021, Andrew Wong and colleagues tested Epic's sepsis model on 38,455 hospital stays at Michigan Medicine. Its AUC, the chance that a patient with sepsis scores above one without it, was 0.63, which they called \"substantially worse than that reported by Epic Systems (AUC, 0.76-0.83) in internal documentation\". The model \"did not identify 1709 patients with sepsis (67%)\" while alerting for 6,971 of 38,455 patients (18%), \"thus creating a large burden of alert fatigue.\" Its positive predictive value was 12%.</p>"),
     ("live", "Both sides of the argument", 3, "<p><strong>Alerts get ignored.</strong> A 2006 review of 17 studies by Heleen van der Sijs and colleagues found \"Drug safety alerts are overridden by clinicians in 49% to 96% of cases.\" The same review notes \"Alert overriding may often be justified\". <strong>Alerts can help.</strong> In 2022, Roy Adams and colleagues reported on TREWS, a sepsis alert used at five hospitals: patients whose alert a clinician confirmed within 3 hours had an in-hospital death rate 3.3 percentage points lower, after adjustment, than those whose alert was not confirmed. That was an observational comparison, not a randomised trial, and the senior author lists a company that sells TREWS. The two sides are not settled.</p>"),
     ("self", "Part of the argument is definitions", 2, "<p>Vendor and outside studies of sepsis models often disagree partly because they count differently: when sepsis \"starts\", and whether a prediction counts if clinicians had already begun treatment. A 2024 Michigan study of the same model found an AUC of 0.62 overall, which \"dropped to 0.47\" when predictions made after clinicians had recognised sepsis were left out. Before comparing two numbers, ask what each one counted.</p>")],
   story="<strong>A rule that reads like the study.</strong> At a constructed Larkspur meeting, the nurse lead read the Michigan numbers aloud: 18% of patients alerted, 12% of alerts real. Then they put up the Larkspur North table. At 5%, 9.5% of visits get an alert and 14.6% of alerts are urgent. \"Ours looks like theirs,\" the nurse lead said, \"so let us decide now what happens when we ignore one.\" The team agreed that every dismissed alert is logged with a reason, and that the medical director reads the log each month.")],
 demo=dict(h2="Choose a threshold", lede="Try every threshold on Larkspur North's alert, answer four questions from what you see, count the same result in the starter file, then write a threshold decision for an alert in your own service.",
  fig=fig("a2d", 236, "Four steps: try the thresholds, answer four questions, count in the starter, write your threshold decision.", "try it, answer it, count it, decide it", [
     dial(90, 44, "mint"), label(125, 156, "Try the thresholds", "B", "middle"), label(125, 174, "5 min", "S", "middle"), arrow(176, 78, 262, 78),
     cells(280, 40, 2, 4, 40, 18, {(0, 1): "soft", (1, 1): "soft", (2, 1): "soft", (3, 1): "soft"}), label(320, 156, "Four questions", "L", "middle"), label(320, 174, "5 min", "S", "middle"), arrow(374, 78, 456, 78),
     stack(470, 44, 80, 70, "soft"), label(510, 156, "Count in the starter", "L", "middle"), label(510, 174, "6 min", "S", "middle"), arrow(564, 78, 646, 78),
     doc(660, 34, 66, 84, "mint", 4), person(740, 44, "soft"), label(722, 156, "Your threshold decision", "L", "middle"), label(722, 174, "6 min", "S", "middle"),
     label(30, 222, "A threshold names its workload, its misses and the person who agreed to both.", "N")]),
  widget='    <div id="ahc-bench" data-mode="threshold"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Try the thresholds.</strong> Five minutes. In the exercise, press each threshold from <em>1%</em> to <em>50%</em>, then <em>Never alert</em>. For each, write the accuracy, the urgent cases caught and the alerts a day. Watch which number moves most.", "★ What to notice, after you have tried", """
Accuracy climbs as the alert rings less.
Urgent cases caught falls at the same time.
At Never alert: accuracy 98.0%,
0 of 120 caught.

The number the nurse feels is
alerts a day; the number the patient
feels is missed."""),
   ("<strong>Four questions.</strong> Five minutes. Answer the four questions under the exercise from what the model shows, not from memory. Then press <em>Check my answers</em>.", "★ The answers, after you have tried", """
1 Accuracy at 1%:         65.0%, and it
                          catches 112 of 120
2 Beats never alerting:   50% only (98.1%)
3 Specificity at 1%:      64.4%
4 Accuracy at 20%:        97.8%, and it
                          misses 87 of 120"""),
   ("<strong>Count in the starter.</strong> Six minutes. Open <code>larkspur-visits-north.csv</code> from <a href=\"https://github.com/phoebefu6/learn-ai-healthcare-with-phoebe/tree/main/starter\">the starter</a> in any spreadsheet. Filter <code>risk_score</code> to 0.05 or more. Count the rows, and add up the <code>urgent</code> column. On paper, use the table in Part 2.", "★ The counts, after you have tried", """
risk_score at or above 0.05
  rows (alerts in a year)   567
  urgent among them          83
  urgent in the whole file  120
  missed                     37
  share of alerts urgent    83 / 567
                            = 14.6%
Same numbers as the exercise."""),
   ("<strong>Your threshold decision.</strong> Six minutes. Pick one alert in your own service, or Larkspur's. Write: the alerts a day the team can properly check, the threshold that fits, the urgent cases it misses in a year, what happens to those patients, and who signs it off. Ask a partner who pays for the misses.", "★ Larkspur North, a filled example", """
Alert       urgent-care alert, front desk
Team can    about 2 checks a day, says
  check     the nurse lead
Threshold   5%: 2.3 alerts a day
Catches     83 of 120 a year
Misses      37 a year; the nurse's own
            triage still sees every visit
Signed by   the medical director, with
            the nurse lead
Review      in 3 months: alerts, dismissals,
            urgent cases missed""")],
  bad=("A threshold nobody chose", "Threshold: vendor default.\nAccuracy: 98%.\nAlerts a day: not counted.\nMissed cases: not counted.\nSigned off by: the go-live checklist.\n\nWho decided how many patients to miss?")),
 scripts=SCRIPTS,
 home_h2="Before session 3", home=["For one alert or score your service uses, find out its threshold and who set it.", "Count, or ask for, three numbers for that alert: alerts a day, the share that were real, and the cases it missed last year.", "Write those three numbers as natural frequencies, out of all the people it scored, and read them to a colleague.", "Ask the person who checks the alerts how many a day they can properly check, and write it next to the threshold."],
 quiz=[dict(q="A vendor says its alert is 97% accurate for a condition that 3 in 100 of your patients have. What is the most useful reply?", a=2, o=["That is excellent; ask about the price", "Ask whether 97% was measured last year", "Ask how many of the cases it catches, and what share of its alerts are real", "Ask for the accuracy at a lower threshold"], why="With a base rate of 3%, a rule that never alerts is also 97% accurate. Sensitivity and positive predictive value show whether the alert finds anyone."),
  dict(q="At North, moving the threshold from 5% to 10% cuts alerts from 2.3 to 1.0 a day. What is the cost?", a=0, o=["Missed urgent cases rise from 37 to 64 a year", "Accuracy falls from 95.8% to 91.3%", "The model's AUC drops", "Nothing: fewer alerts are always better"], why="A higher threshold buys a quieter desk with more missed patients. The model and its AUC do not change; only the line moves."),
  dict(q="A vendor study reports a PPV of 0.44 for a sepsis model; an outside study of the same model reports 12%. Which explanation should you check first?", a=3, o=["The outside team made an error", "The model was retrained between studies", "PPV is random and cannot be compared", "How common sepsis was in each place, and the threshold each used"], why="PPV depends on the base rate and the threshold. The vendor-side study had sepsis in 18% of stays and a threshold of 5; Michigan had 7% and a threshold of 6.")],
 sources=[(1, "AUC 0.63 against Epic's 0.76-0.83; 1,709 of 2,552 sepsis cases missed; alerts for 6,971 of 38,455 patients; PPV 12%; about 8 alerts per real case", "Wong A et al., External Validation of a Widely Implemented Proprietary Sepsis Prediction Model in Hospitalized Patients, JAMA Internal Medicine, 21 June 2021 (full text). Read 19 December 2026"), (1, "Vendor-side evaluation: PPV 0.44 at threshold 5, sepsis in 18% of stays", "Bennett TD et al., Accuracy of the Epic Sepsis Prediction Model in a Regional Health System, AMIA 2018, arXiv 1902.07276, February 2019"), (1, "AUC 0.62, dropping to 0.47 before clinical recognition", "Kamran F et al., Evaluation of Sepsis Prediction Models before Onset of Treatment, NEJM AI, 7 February 2024 (abstract)"), (1, "TREWS: 3.3% lower in-hospital mortality when alerts were confirmed within 3 hours (observational)", "Adams R et al., Prospective, multi-site study of patient outcomes after implementation of the TREWS machine learning-based early warning system for sepsis, Nature Medicine, 21 July 2022 (abstract)"), (1, "Drug safety alerts overridden in 49% to 96% of cases; overriding may often be justified", "van der Sijs H et al., Overriding of drug safety alerts in computerized physician order entry, JAMIA, March-April 2006 (abstract)"), (1, "Natural frequencies: seven of 77, one in 11", "Gigerenzer G, Edwards A, Simple tools for understanding risks: from innumeracy to insight, BMJ, 27 September 2003"), (1, "The threshold exercise and its counts", "Calculated in the page from the constructed visits; a separate Python program gives the same results"), (0, "Larkspur North's visits, alert, table and stories", "Constructed for teaching")],
 cheat=[("Base rate", "How common the condition is. Rare means accuracy misleads."), ("Sensitivity", "Share of urgent cases caught."), ("PPV", "Share of alerts that are urgent."), ("In people", "Say \"83 of 567 alerts\", not only a percentage."), ("Threshold", "A workload choice with a cost in missed patients."), ("Sign-off", "A named person agrees to the alerts a day and the misses.")],
 next="Every number on this page was measured at North, where the alert was built. Session 3 moves the same alert to Harbour, an older area that records readings differently, and asks whether the threshold decision still holds.")
