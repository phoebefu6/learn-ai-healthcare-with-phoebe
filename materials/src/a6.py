from pagelib import *

SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'
STARTER = '<a href="https://github.com/phoebefu6/learn-ai-healthcare-with-phoebe/tree/main/starter">the starter</a>'
GOV = "https://phoebefu6.github.io/learn-ai-governance-with-phoebe/"
PDPA = "https://phoebefu6.github.io/learn-pdpa-dnc-with-phoebe/"
PRIV = "https://phoebefu6.github.io/learn-privacy-engineering-with-phoebe/"
OBS = "https://phoebefu6.github.io/learn-ai-observability-with-phoebe/"


def X(t):
    """timeline position for a date given as a decimal year"""
    return round(60 + (t - 2021) * 95)


def axis(y):
    out = [line(60, y, 830, y)]
    for i in range(8):
        x = X(2021 + i)
        out += [line(x, y - 5, x, y + 5), label(x, y + 22, str(2021 + i), "S", "middle")]
    return out


PAGE = dict(
 level=3, accent="go-live review", aud=["Clinic and hospital operations leads, analysts and clinicians", "No code: the exercise runs in the page"],
 agenda=["What the rules ask, a model that changes, and what data leaves the clinic", "Review the vendor's pitch"],
 desc="Before an AI tool touches patients, run a go-live review. Learn what the EU, US, Singapore and WHO guidance asks about intended use and human oversight, what to ask of a model that retrains itself, and what patient data leaves the clinic. Then review a vendor's pitch and fill a one-page go-live review.",
 sub="A go-live review is a one-page check, done before an AI tool is switched on for patients, that every question from the earlier sessions has an answer and a named person behind it. This session reads what the rules ask, looks at models that change after go-live and at patient data that leaves the clinic, and then has you review a vendor's pitch claim by claim.",
 intro_h2="Where this session sits",
 intro="Sessions 1 to 5 each found one kind of gap: a label that copies past decisions, a base rate that makes most alerts false, a model moved to a new clinic, a drafted note with errors, a booking rule where one group waits. The go-live review collects them. The example is a <strong>constructed vendor selling an urgent-care alert to Larkspur</strong>; the vendor, its claims and Larkspur are made up for teaching. The WHO, FDA, Singapore and EU guidance and the studies quoted are real, and were read on 19 December 2026. These sessions teach how to judge AI tools and the work around them, not how to diagnose or treat anyone. Nothing here is medical or legal advice. <strong>Intended use</strong> is the written statement of which patients, which setting and which decision a tool is for. <strong>Human oversight</strong> means a named person can see what the tool did, disagree, and override it. A <strong>change control plan</strong> is a written plan, agreed before go-live, of what in a model may change and how each change is tested.",
 win="You leave with a review of a vendor's twelve claims (which six stop the go-live and the question to ask for each), a filled go-live review for Larkspur's alert, and a first draft for an AI tool in your own service.",
 parts=[
  dict(covers="intended use and human oversight", h2="What the rules ask", mins=5,
   lede="The rules read here, from the WHO, Singapore, the US and the EU, ask two things first. Write down what the tool is for, and keep a person in charge who can override it. The EU also says when its rules start to apply to medical AI, and that date moved in 2026.",
   fig=fig("a6a", 376, "A timeline from 2021 to 2028 in two lanes. EU lane: the AI Act published July 2024; its high-risk rules for AI in medical devices were to apply from 2 August 2027; Regulation (EU) 2026/1744, published July 2026, moved that to 2 August 2028, which is shaded. Singapore and WHO lane: WHO guidance June 2021; HSA's software medical device guidelines GL-04-R4, December 2025; Singapore's AIHGle 2.0, March 2026.", "the guidance is already here; the EU's medical AI date moved to 2 August 2028", [
     label(40, 34, "EU AI ACT", "A"),
     line(60, 116, 830, 116),
     dot(X(2024.53), 116, 7, "pri"), label(X(2024.53), 94, "AI Act published, Jul 2024", "L", "middle"),
     dot(X(2026.56), 116, 7, "pri"), label(X(2026.56), 94, "2026/1744, Jul 2026", "L", "middle"),
     line(X(2027.58), 74, X(2027.58), 106, dash=True), dot(X(2027.58), 116, 7, "white"),
     label(X(2027.58), 64, "2 Aug 2027 in the 2024 text", "S", "middle"),
     dot(X(2028.58), 116, 9, "mint"),
     path(f"M{X(2027.58)+6} 128 C{X(2027.58)+30} 150 {X(2028.58)-30} 150 {X(2028.58)-6} 130", arrow=True),
     label(840, 170, "2 Aug 2028: high-risk rules for", "B", "end"),
     label(840, 186, "AI in medical devices (Annex I)", "B", "end"),
     label(X(2024.53), 146, "Art 6(1), Annex I, Art 14", "S", "middle"),
     line(40, 206, 840, 206, dash=True),
     label(40, 232, "SINGAPORE AND WHO", "A"),
     line(60, 284, 830, 284),
     dot(X(2021.46), 284, 7, "pri"), label(X(2021.46), 262, "WHO guidance, Jun 2021", "L", "middle"),
     dot(X(2025.92), 284, 7, "pri"), label(X(2025.92) + 2, 262, "HSA GL-04-R4, Dec 2025", "L", "end"),
     dot(X(2026.19), 284, 7, "pri"), label(X(2026.19) - 4, 314, "Singapore AIHGle 2.0, Mar 2026", "L", "start"),
     *axis(340)]),
   cards=[("live", "Intended use, and when it is high-risk", 3, f"<p>Start every review with the intended use: which patients, which setting, which decision. Everything else is judged against it. A tool tested on adults and sold for \"every patient\" has a gap you can see on paper.</p><p>Under the EU AI Act of 2024, an AI system is high-risk under Article 6(1) when \"the AI system is intended to be used as a safety component of a product, or the AI system is itself a product, covered by the Union harmonisation legislation listed in Annex I\", and that product \"is required to undergo a third-party conformity assessment\". Annex I lists the EU regulations on medical devices and on in vitro diagnostic devices. The 2024 text applied these rules from 2 August 2027. Regulation (EU) 2026/1744, published in July 2026, moved that to \"2 August 2028\". Risk tiers and obligations in depth are in <a href=\"{GOV}\">AI Governance &amp; the EU AI Act</a>.</p>"),
     ("live", "Human oversight, in the rules", 3, "<p>Article 14 of the EU AI Act says high-risk systems must be built so \"that they can be effectively overseen by natural persons during the period in which they are in use.\" The person overseeing must be able \"to decide, in any particular situation, not to use the high-risk AI system or to otherwise disregard, override or reverse the output\". Singapore's AIHGle 2.0, March 2026, says \"human oversight is mandatory for all Clinical and Clinical-Ops use of AI.\" Singapore's Health Sciences Authority, in its December 2025 guidelines for software medical devices (GL-04-R4), asks makers to \"Identify the degree of human intervention in the clinical workflow.\" For the review: name the person, and check they can override and that each override is recorded.</p>"),
     ("self", "The WHO's six principles", 2, "<p>The WHO's 2021 guidance on AI for health sets six principles: protecting human autonomy; promoting human well-being and safety and the public interest; ensuring transparency, explainability and intelligibility; fostering responsibility and accountability; ensuring inclusiveness and equity; and promoting AI that is responsive and sustainable. On oversight it says: \"Human warranty requires application of regulatory principles upstream and downstream of the algorithm by establishing points of human supervision.\" Use the six as a last read of your review: is any one of them missing an answer?</p>")],
   story="<strong>The date that moved.</strong> The EU AI Act, published in July 2024, said Article 6(1) and its obligations \"shall apply from 2 August 2027.\" In July 2026, Regulation (EU) 2026/1744 changed this: for systems that are high-risk under Article 6(1) and Annex I, which includes AI in medical devices, the rules now apply from \"2 August 2028\". Any plan, slide or contract written before July 2026 that says August 2027 is out of date. Check the date of the text before you rely on it."),
  dict(covers="a model that changes", h2="A model that changes after go-live", mins=5,
   lede="Some models are retrained on new data after they go live. Each retraining makes a new model, with new errors. A review that passed the old model says nothing about the new one, unless there is a plan, agreed in advance, for what may change and how each change is tested before it reaches patients.",
   fig=fig("a6b", 352, "Top: a loop with no plan. A month of new visits retrains the model, and the new model goes straight to live alerts, every month; a red box says nobody decided what may change or tested the change. Bottom: with a change control plan, three parts named by the FDA: Description of Modifications, what may change; Modification Protocol, how each change is made and tested; Impact Assessment, what each change does. Then an open door to go live, and monitoring in real use.", "a model that changes needs a plan for each change, written before the first one", [
     stack(40, 58, 80, 60, "soft"), label(80, 146, "new visits", "S", "middle"),
     arrow(130, 88, 170, 88),
     dial(180, 53, "white"), label(215, 146, "retrained model", "S", "middle"),
     arrow(260, 88, 300, 88),
     bell(310, 60, "red"), label(334, 146, "live alerts", "S", "middle"),
     path("M334 52 C334 26 80 26 80 52", arrow=True),
     box(420, 48, 420, 86, "Retrained every month, no written plan", ["Nobody decided in advance what may change,", "or tested each change before it reached patients."], fill="red"),
     line(40, 170, 840, 170, dash=True),
     label(40, 196, "WITH A CHANGE CONTROL PLAN (US FDA, 2024)", "A"),
     box(40, 212, 180, 70, "Description of Modifications", ["what may change"], fill="mint"),
     arrow(226, 247, 250, 247),
     box(256, 212, 180, 70, "Modification Protocol", ["how each change is made and tested"], fill="mint"),
     arrow(442, 247, 466, 247),
     box(472, 212, 180, 70, "Impact Assessment", ["what each change does"], fill="mint"),
     arrow(658, 247, 690, 247),
     door(700, 206, False, "white"),
     label(770, 238, "go live", "L"), label(770, 256, "then monitor", "S"), label(770, 272, "in real use", "S"),
     label(40, 330, "Top row constructed. Part names quoted from the FDA's change control plan guidance.", "N")]),
   cards=[("live", "The FDA's change control plan", 3, "<p>The US FDA's guidance on a Predetermined Change Control Plan (PCCP) for AI-enabled devices was first issued on 4 December 2024 and reissued on 18 August 2025. The maker sends the plan with its marketing submission, and the FDA reviews it \"to ensure the continued safety and effectiveness of the device without necessitating additional marketing submissions for implementing each modification described in the PCCP.\" It has three parts: the \"Description of Modifications\", the \"Modification Protocol\" and the \"Impact Assessment\". In plain words: what may change, how each change is made and tested, and what effect each change has.</p>"),
     ("live", "Monitor it in real use", 3, f"<p>The tenth of the 2021 Good Machine Learning Practice principles from the US, Canadian and UK regulators says: \"Deployed models have the capability to be monitored in \"real world\" use with a focus on maintained or improved safety and performance.\" Singapore's HSA guidelines (December 2025) warn about models that keep learning: \"While this adaptability is advantageous, it also poses a risk: the system's performance may deteriorate over time without detection.\" They also say: \"For all registered MLMD, companies must monitor the real-world performance post deployment.\" MLMD means machine-learning-enabled medical devices. How to build that monitoring is in <a href=\"{OBS}\">AI Observability</a>.</p>"),
     ("self", "What the clinic monitors", 2, "<p>Monitoring is not only the vendor's job. The clinic sees what the vendor cannot: alerts a day, dismissals, the share of alerts that turned out urgent, and the urgent cases the alert missed. Session 3 showed these numbers move when a model meets a new clinic. Write down which numbers you watch, how often, who reads them, and which level makes the nurse lead pause the alert. The WHO asks the same: \"Responsiveness requires that designers, developers and users continuously, systematically and transparently assess AI applications during actual use.\"</p>")],
   story="<strong>The quiet retrain.</strong> Larkspur's data analyst set the alert at North to retrain itself every month on the newest visits, to keep it fresh. There was no written plan. One month a new reading was added to the visit form, and the retrained model leaned on it heavily. Alerts a day changed, and nobody had decided they should. The nurse lead noticed first, from the workload, not from a report. Constructed, and it is the case for writing the plan before the first retrain."),
  dict(covers="data, privacy and evidence", h2="What leaves the clinic", mins=5,
   lede="Many AI tools send patient data outside the clinic. A scribe may send the audio of a visit to its maker. A tool may send the text of a visit note to another company's language model. Before go-live, the clinic should know what leaves, who receives it, where, for how long, and on what legal basis.",
   fig=fig("a6c", 372, "A clinic drawn as a building with a patient, a speech bubble and a note inside. A dashed line marks the clinic's walls. Two arrows cross it. One carries the audio of the visit to a scribe vendor. The other, shaded, carries the text of the visit note to a partner's language model. Below, the four questions to ask about each.", "know every path patient data takes out of the clinic", [
     path("M40 116 L190 48 L340 116 L340 288 L40 288 Z", fill="tint"),
     person(64, 186, "soft"),
     speech(118, 132, 120, 40, "\"Since Tuesday.\""),
     doc(256, 180, 60, 82, "white", 4),
     label(190, 314, "Larkspur, inside the walls", "S", "middle"),
     line(380, 40, 380, 300, dash=True),
     label(396, 46, "LEAVES THE CLINIC", "A"),
     arrow(246, 140, 560, 104),
     stack(572, 74, 80, 64, "soft"),
     label(668, 98, "Scribe vendor", "L"), label(668, 116, "audio of the visit", "S"),
     arrow(324, 222, 560, 214),
     stack(572, 184, 80, 64, "mint"),
     label(668, 208, "A partner's language", "L"), label(668, 224, "model: note text", "L"), label(668, 242, "to write each alert reason", "S"),
     line(40, 330, 840, 330, dash=True),
     label(40, 356, "For each path: who processes it, where, for how long, and on what legal basis?", "L")]),
   cards=[("live", "What leaves, and who answers for it", 3, f"<p>List every path. The scribe in session 4 records the visit: the audio and the transcript may go to the scribe's maker. Some alerts write a reason in words by sending part of the note to another company's language model. For each path, write who processes the data, in which country, for how long it is kept, whether it is used to train their models, and on what legal basis it is sent. Consent and the legal obligations in Singapore are covered in <a href=\"{PDPA}\">PDPA + DNC</a>. Ways to share less, such as removing names and anonymising, are in <a href=\"{PRIV}\">Privacy Engineering</a>.</p>"),
     ("live", "How much oversight, and must it explain itself? (contested)", 3, "<p>One side says a person must stay in charge and must be able to see why. Singapore's AIHGle 2.0 makes oversight \"mandatory\" for clinical use and says \"AI solutions should have appropriate levels of explainability tailored to user needs and associated risks.\" The EU AI Act asks for oversight by design, including the power to \"disregard, override or reverse the output\". The 2021 regulators' principles ask about \"the performance of the Human-AI team\".</p><p>The other side points out that the evidence that people catch a tool's errors is thin. In the UCLA scribe trial, 2025, clinicians reported that inaccuracies were noted \"occasionally\". Koenecke and colleagues, 2024, showed made-up text that reads fluently. A person who signs every output is oversight on paper. Whether that is enough is still argued about. The review should at least record who checks, how, and how often they catch something.</p>"),
     ("self", "Ask for evidence in a standard shape", 2, "<p>When a vendor sends evidence, ask them to report it against TRIPOD+AI, a 27-item checklist published in the BMJ in April 2024. It \"provides harmonised guidance for reporting prediction model studies, irrespective of whether regression modelling or machine learning methods have been used.\" It also says \"The new checklist supersedes the TRIPOD 2015 checklist, which should no longer be used.\" A report that follows it tells you which data built the model, how it was tested, and on whom, so the gaps are easier to see.</p>")],
   story="<strong>Where does the text go?</strong> At Larkspur, the clinic manager liked that the vendor's alert explained itself in a sentence. The data analyst asked how the sentence was written. The answer was that part of each visit note went to another company's language model. Nobody at Larkspur had known. The medical director asked for the contract, the country, the time the text was kept, and the legal basis before anything else. Constructed, and the build-along has you find the same thing in a pitch.")],
 demo=dict(h2="Review the vendor's pitch", lede="Read twelve claims from a constructed vendor, flag the ones that should stop the go-live, and write the question to ask for each. Then fill a one-page go-live review for Larkspur's alert, and start one for an AI tool in your own service.",
  fig=fig("a6d", 236, "Four steps: flag the claims, write the question for each, fill the go-live review for Larkspur, start your own.", "flag it, ask it, fill it, own it", [
     doc(40, 34, 70, 90, "white", 5), dot(122, 50, 6, "mint"), dot(122, 74, 6, "soft"), dot(122, 98, 6, "mint"),
     label(84, 156, "Flag the claims", "B", "middle"), label(84, 174, "7 min", "S", "middle"), arrow(146, 78, 190, 78),
     person(204, 44, "soft"), doc(254, 50, 50, 66, "white", 3), label(254, 156, "Ask the question", "L", "middle"), label(254, 174, "4 min", "S", "middle"), arrow(316, 78, 360, 78),
     cells(374, 40, 4, 4, 30, 18, {(0, 1): "mint", (1, 1): "mint", (2, 1): "mint", (3, 1): "mint"}), label(434, 156, "Fill Larkspur's review", "L", "middle"), label(434, 174, "6 min", "S", "middle"), arrow(508, 78, 552, 78),
     person(566, 44, "soft"), cells(620, 52, 3, 3, 22, 16), label(620, 156, "Your own tool", "L", "middle"), label(620, 174, "5 min", "S", "middle"),
     label(30, 222, "A claim is fine when you can say what evidence makes it true here.", "N")]),
  widget='    <div id="ahc-bench" data-mode="review"></div>\n    <noscript><p>The exercise needs JavaScript. The claims and the review template are in the starter folder.</p></noscript>\n',
  steps=[("<strong>Flag the claims.</strong> Seven minutes. In the exercise, read the twelve claims. Click each claim that should stop the go-live until it is answered: its tag changes from <em>Flag</em> to <em>Flagged</em>. Some claims are fine as written. Then press <em>Check my review</em>.", "★ The six, after you have tried", """
c1   AUC on its own development data only
c4   a benefit modelled, not measured
c5   retrains itself every month
c7   "every patient, including children",
     but the intended use (c8) says adults
c9   "no setup needed" at a new site
c11  note text sent to a partner's model

Fine as written: c2 c3 c6 c8 c10 c12"""),
   ("<strong>Ask the question.</strong> Four minutes. After checking, press <em>Show all six, and the question to ask</em>. For each flagged claim, write the one question you would send the vendor, and which session it comes from.", "★ The questions, after you have tried", """
c1   Results from clinics that had no
     part in building it? (session 3)
c4   What happened to patients in a
     real clinic? (sessions 1 and 2)
c5   A written plan: what may change, and
     how each change is tested? (session 6)
c7   Tested on children? If not, adults
     only, as written. (session 1)
c9   A local check of alerts and
     calibration before go-live? (session 3)
c11  Who processes it, where, how long,
     on what legal basis? (session 6)"""),
   (f"<strong>Fill Larkspur's review.</strong> Six minutes. Open <code>go-live-review-template.md</code> from {STARTER}, or copy its ten rows on paper. Fill it for the vendor's alert at Larkspur Harbour, using the claims and sessions 1 to 5. End with a decision: go live, go live with conditions, or not yet.", "★ Larkspur's review, after you have tried", """
Intended use  adults, walk-in visits (c8);
              not children
Who decides   nurse lead; dismissals logged
              with a reason (c6)
Outside       two outside clinics, by age
evidence      and sex (c2); ask for more
Base rate     Harbour 6.0%; alerts a day:
              unknown until the local check
Local check   required first (c9)
Changes       monthly retrain: no plan (c5)
Data          note text to a partner (c11):
              who, where, how long, basis?
Monitoring    monthly report (c10); pause
              level set by the nurse lead
Accountable   clinic manager; vendor contact
Stop rule     medical director, same day

Decision: not yet. Conditions: answers
on c1, c4, c5, c7, c9 and c11."""),
   ("<strong>Your own tool.</strong> Five minutes. Pick one AI tool your service uses or is being offered. Fill the first five rows of the template for it, and mark each answer you could not find. Ask a partner which empty row worries them most.",)],
  bad=("A go-live review that cannot fail", "Intended use: see the brochure.\nWho decides: the system.\nEvidence: the vendor's own AUC.\nChanges: the vendor handles it.\nData: covered by the contract.\nStop rule: call the vendor.\n\nDecision: go live.")),
 scripts=SCRIPTS,
 home_h2="After session 6", home=["Fill the full go-live review for one AI tool in your service, and mark every row where the evidence is missing.", "Ask the vendor of that tool whether the model changes after go-live, and for their written plan if it does.", "Draw every path patient data takes out of your clinic for that tool, and who receives it.", "Check the date of every rule your plan relies on, including the EU date that moved to 2 August 2028."],
 quiz=[dict(q="A vendor says its alert \"retrains itself every month on your data, so it keeps getting better\". What is the most useful reply?", a=2, o=["Good: newer data always makes a model better", "Ask for the model's AUC from last month", "Ask for the written plan: what may change, how each change is tested, and what it does", "Ask them to retrain every week instead"], why="Each retrain makes a new model with new errors. The FDA's change control plan has three parts: what may change, how each change is made and tested, and its impact."),
  dict(q="A 2025 planning memo says EU high-risk rules apply to AI in medical devices from 2 August 2027. What do you do?", a=0, o=["Update it: Regulation (EU) 2026/1744 moved that date to 2 August 2028", "Nothing: the 2024 text is the one that counts", "Drop EU rules from the plan, since the date moved", "Move the date to 2 August 2026 to be safe"], why="The 2024 text said 2 August 2027. The July 2026 amendment moved Article 6(1) and Annex I systems to 2 August 2028. Check the date of the text you rely on."),
  dict(q="A vendor says \"a clinician reviews every alert, so the tool is safe\". What should the go-live review record?", a=3, o=["Nothing more: review by a clinician is enough", "Only the clinician's name", "The tool's explanation for each alert", "Who reviews, whether they can override and are recorded, and how often they actually catch errors"], why="The rules ask for oversight a person can use. Whether people catch errors in practice is argued about, so record who checks, how, and what they find.")],
 sources=[(1, "Art 6(1)(a) and (b), Annex I medical devices, Art 14(1) and 14(4)(d) human oversight; 2 August 2027 in the 2024 text", "Regulation (EU) 2024/1689 (AI Act), Official Journal 12 July 2024. Read 19 December 2026"), (1, "Annex I high-risk dates moved to 2 August 2028", "Regulation (EU) 2026/1744 (Digital Omnibus on AI), Official Journal 24 July 2026"), (1, "Human oversight mandatory; explainability tailored to user needs and risks", "Ministry of Health and Health Sciences Authority, Singapore, AIHGle 2.0, March 2026, pp. 10, 12"), (1, "Degree of human intervention; performance may deteriorate without detection; monitor real-world performance", "Health Sciences Authority, Regulatory Guidelines for Software Medical Devices, GL-04-R4, December 2025, pp. 34, 36, 37"), (1, "Six principles; human warranty; responsiveness", "World Health Organization, Ethics and governance of artificial intelligence for health, 2021, pp. xii-xiv"), (1, "Principle 10, monitoring in real-world use; the Human-AI team", "US FDA, Health Canada and UK MHRA, Good Machine Learning Practice guiding principles, October 2021"), (1, "Description of Modifications, Modification Protocol, Impact Assessment", "US FDA, Predetermined Change Control Plan guidance for AI-enabled device software functions, 4 December 2024, reissued 18 August 2025, pp. 6-7"), (1, "Harmonised reporting guidance; supersedes TRIPOD 2015", "Collins GS et al., TRIPOD+AI statement, BMJ, 16 April 2024 (abstract)"), (1, "Inaccuracies noted occasionally; fluent made-up text", "Lukac PJ et al., NEJM AI, November 2025 (abstract); Koenecke A et al., ACM FAccT 2024"), (1, "The review exercise and its six gaps", "Checked in the page against the constructed claims; a separate Python program gives the same results"), (0, "The vendor, its claims, Larkspur's review and stories", "Constructed for teaching")],
 cheat=[("Intended use", "Which patients, setting, decision."), ("Oversight", "A named person who can override."), ("EU date", "Annex I medical AI: 2 August 2028."), ("Change plan", "What may change, how tested, impact."), ("Data paths", "Who, where, how long, legal basis."), ("Evidence", "Outside sites, by group, TRIPOD+AI.")],
 next=f"That is the last of the six sessions. You can now judge an AI tool in a clinic from its label to its go-live review. To go further into risk tiers, obligations and how an organisation governs AI across many tools, continue with <a href=\"{GOV}\">AI Governance &amp; the EU AI Act</a>.")
