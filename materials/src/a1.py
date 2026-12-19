from pagelib import *

CI = "https://phoebefu6.github.io/learn-causal-inference-with-phoebe/"


PAGE = dict(
 level=2, accent="must not decide", aud=["Clinic and hospital operations leads, analysts and clinicians", "No code: a pen and paper is enough"],
 agenda=["Where a model helps, what happens when it is wrong, and what it really predicts", "the task map"],
 desc="Map the work of a clinic: where a model can rank, draft or predict, who makes the decision, what happens when the model is wrong, and what the model was really trained to predict.",
 sub="AI in a clinic is a set of small tools, each attached to one task: a flag at the front desk, a draft of a visit note, a guess about who will not come. This session maps those tasks, names the person who decides at each one, and asks two questions of every tool: what happens when it is wrong, and what exactly was it trained to predict?",
 intro_h2="Where the course starts",
 intro="The example in every session is <strong>Larkspur, a constructed network of walk-in clinics</strong> with two sites, North and Harbour. Larkspur, its patients and every number about them are made up for teaching. The guidance, studies and quotes are real, and were read on 19 December 2026. These sessions are about judging AI tools and the work around them, not about how to diagnose or treat anyone, and nothing in it is medical advice. A <strong>model</strong> here means software that turns data about a patient or a visit into a score, a ranking or a piece of text.",
 win="You leave with a task map for Larkspur North: each task, what a model could do there, who decides, the two ways the model can be wrong and who pays for each, and what the model is really predicting.",
 parts=[
  dict(covers="tasks and who decides", h2="Where a model can help, and who decides", mins=5,
   lede="Walk through one clinic day and list the tasks. At each one, a model can do one of four things: rank, flag, draft or predict. It does not decide. A named person does, and that person must be able to see why, disagree, and act on their own judgement.",
   fig=fig("a1a", 300, "Four stations in a day at Larkspur North. Booking: a grid of appointment slots with one shaded; a model predicts who may not come; the booking team decides. Front desk: a person and a bell; a model flags who may be urgent; the nurse lead decides. Consulting room: a person and a note; a model drafts the note; the duty doctor signs it. Results inbox: a stack; a model ranks which results to read first; the duty doctor decides.", "the model suggests; a named person decides", [
     label(40, 34, "A DAY AT LARKSPUR NORTH", "A"),
     cells(40, 62, 5, 4, 30, 18, {(1, 2): "mint", (3, 0): "soft"}),
     label(40, 178, "Booking", "B"), label(40, 196, "predicts: who may not come", "S"), label(40, 212, "decides: the booking team", "S"),
     person(250, 72, "soft"), bell(306, 78, "mint"),
     label(250, 178, "Front desk", "B"), label(250, 196, "flags: who may be urgent", "S"), label(250, 212, "decides: the nurse lead", "S"),
     person(460, 72, "soft"), doc(522, 62, 66, 84, "mint", 4),
     label(460, 178, "Consulting room", "B"), label(460, 196, "drafts: the visit note", "S"), label(460, 212, "decides: the duty doctor", "S"),
     stack(670, 70, 80, 70, "soft"), dot(770, 84, 6, "pri"), dot(770, 104, 6, "soft"), dot(770, 124, 6, "soft"),
     label(670, 178, "Results inbox", "B"), label(670, 196, "ranks: what to read first", "S"), label(670, 212, "decides: the duty doctor", "S"),
     line(40, 238, 840, 238, dash=True),
     label(40, 268, "Constructed. Shaded: what the model touches. Every task has a person whose decision it is.", "N")]),
   cards=[("live", "Four kinds of help", 3, "<p>Almost every clinical AI tool does one of four things. It <strong>flags</strong> a patient (an alert that someone may be urgent). It <strong>ranks</strong> a list (which test results to read first). It <strong>drafts</strong> text (a visit note, a letter). It <strong>predicts</strong> a number (the chance someone will not come). Naming which one a tool does tells you what its mistakes will look like: a missed flag, a list in the wrong order, a wrong sentence, a wrong guess.</p>"),
     ("live", "Who decides, in the guidance", 3, "<p>The World Health Organization's 2021 guidance on AI for health says \"humans should remain in control of health-care systems and medical decisions\". Singapore's AI in Healthcare Guidelines, version 2.0 from March 2026, go further: \"human oversight is mandatory for all Clinical and Clinical-Ops use of AI\", and deployers \"should not deploy AI solutions that make clinical decisions independently without human making the final decision.\"</p><p>So for every station on the map, write the name of the role that decides, not \"the system\".</p>"),
     ("self", "In the loop, over the loop", 2, "<p>Singapore's guidelines describe three levels of oversight. <strong>Human in the loop</strong>: a person approves each output before it acts, as when a doctor signs a drafted note. <strong>Human over the loop</strong>: the tool acts and a person watches and can step in. <strong>Human out of the loop</strong>: no person is involved. For each task on your map, write which level applies today, and which the guidance allows for that task.</p>")],
   story="<strong>Promising is not proven.</strong> In 2022, an international group writing the DECIDE-AI reporting guideline for early clinical tests of AI noted that many decision support tools show strong results on past data, \"but few have yet demonstrated real benefit to patient care.\" A good score on old records is the start of the evidence, not the end. Session 6 turns this into questions for a vendor."),
  dict(covers="what happens when it is wrong", h2="Every model is wrong sometimes: who pays?", mins=5,
   lede="A flag can be wrong in two ways. It can ring for a patient who is fine, or stay quiet for a patient who is not. Both happen with every alert ever built. The questions are how often each happens, and who absorbs the cost of each.",
   fig=fig("a1b", 300, "Two panels. Left: a bell rings beside a patient who is fine. The cost falls on the nurse's time, on the patient's worry, and on trust in the next alert. Right: no bell beside a patient who needed urgent care. The cost falls on the patient, sent home or kept waiting. A label under both says the threshold decides how many of each, in session 2.", "two ways to be wrong, two different people who pay", [
     label(40, 34, "A FALSE ALARM", "A"),
     person(48, 70, "soft"), bell(104, 62, "mint"),
     box(170, 58, 270, 106, "Who pays", ["the nurse: time to check", "the patient: worry, extra tests", "everyone: less trust in the next one"], fill="white"),
     label(480, 34, "A MISSED PATIENT", "A"),
     person(488, 70, "red"),
     box(560, 58, 280, 106, "Who pays", ["the patient: sent home, or left", "waiting while getting worse", "the clinic: a serious incident"], fill="red", stroke="#991B1B"),
     line(40, 200, 840, 200, dash=True),
     label(40, 230, "Fewer of one means more of the other. Where the line sits is a choice, made in session 2.", "L"),
     label(40, 268, "Constructed Larkspur example.", "N")]),
   cards=[("live", "Name both errors, and their owners", 3, "<p>For each tool on the map, write both errors in plain words and who pays for each. For the urgent-care alert at the front desk: a false alarm costs the nurse lead a few minutes and the patient some worry; a miss costs a patient who needed hospital care that day. For the no-show predictor: a wrong \"will not come\" means a double-booked slot and a wait; a wrong \"will come\" means an empty slot. These costs are not equal, and the people who carry them are not the people who bought the tool.</p>"),
     ("live", "Judge the team, not the model", 3, "<p>Medicines regulators in the US, Canada and the UK published ten principles for machine learning in medical devices in October 2021. The seventh is titled \"Focus Is Placed on the Performance of the Human-AI Team\". A model that is right 90% of the time is only as good as the nurse who acts on its alerts at the end of a long shift. Ask how the person and the tool together perform, in the real workflow.</p>"),
     ("self", "Automation bias", 2, "<p>People tend to trust a confident machine. The EU AI Act, for high-risk systems, asks that the people overseeing them stay aware of \"the possible tendency of automatically relying or over-relying on the output produced by a high-risk AI system (automation bias)\". In practice: watch for a drafted note signed in seconds, or an alert nobody questions. Session 4 measures this for scribes.</p>")],
   story="<strong>Ninety-eight per cent accurate.</strong> In a constructed meeting at Larkspur, the clinic manager asked the vendor how accurate the urgent-care alert was. \"Ninety-eight per cent,\" the vendor said. The data analyst asked one more question: how many urgent patients did it catch? At North, a rule that never alerts at all is also 98.0% accurate, because 98 of every 100 visits are not urgent. Session 2 shows why accuracy is the wrong first question."),
  dict(covers="what the model predicts", h2="What exactly does the model predict?", mins=5,
   lede="Every model is trained to predict one recorded thing, called its label. Often the thing we care about, such as how ill someone is, was never recorded, so the builders used something that was, such as how much was spent on their care. The gap between the two is where many failures start.",
   fig=fig("a1c", 300, "Two patients with equal bars for money spent on their care, so the model gives them the same score. Their bars for how ill they are differ: the second patient is much sicker. An arrow from the cost bars points to one shared score box. Below, Larkspur's own label question: was the patient sent to hospital, or did they need to be?", "a proxy can hide who needs care", [
     label(40, 34, "WHAT THE DATA HAS, AND WHAT WE WANT", "A"),
     person(48, 66, "soft"), label(110, 80, "cost", "S"), bar(150, 70, 120, 16, "soft"), label(110, 110, "illness", "S"), bar(150, 100, 90, 16, "tint"),
     person(48, 150, "soft"), label(110, 164, "cost", "S"), bar(150, 154, 120, 16, "soft"), label(110, 194, "illness", "S"), bar(150, 184, 210, 16, "mint"),
     arrow(286, 78, 450, 118), arrow(286, 162, 450, 136),
     box(462, 100, 170, 54, "Same score", ["the model sees cost"], fill="white"),
     arrow(370, 190, 652, 152),
     box(660, 92, 180, 70, "Different need", ["the second patient is", "much sicker"], fill="mint"),
     label(40, 238, "Larkspur's label: \"was sent to hospital that day\" records what a doctor did, not what the patient needed.", "L"),
     label(40, 268, "Drawn from the mechanism Obermeyer and colleagues described in 2019. Bar lengths only illustrate.", "N")]),
   cards=[("live", "The label is a choice", 3, "<p>Ask every vendor one question first: what is the model trained to predict, and how was that recorded? Larkspur's alert is trained on visits marked \"needed urgent hospital care the same day\". Someone decided what counts. If the mark simply means \"was sent to hospital\", it records the duty doctor's decision, including their mistakes and the days when the hospital was full. A model trained on it learns to copy the past decisions, not to find the patients who needed care.</p>"),
     ("live", "A real case: cost as a stand-in for need", 3, "<p>In 2019, Ziad Obermeyer and colleagues studied a widely used tool that picked patients for extra care. They found that \"the algorithm predicts health care costs rather than illness, but unequal access to care means that we spend less money caring for Black patients than for White patients.\" At the same score, Black patients were sicker. Fixing it would raise the share of Black patients getting extra help \"from 17.7 to 46.5%\". The authors warn that convenient stand-ins for the real target \"can be an important source of algorithmic bias in many contexts.\"</p>"),
     ("self", "Who the data came from", 2, f"<p>The WHO's 2021 guidance warns that systems built mainly on data from high-income countries \"may not perform well for individuals in low- and middle-income settings.\" The same holds between two clinics in one city: session 3 moves Larkspur's alert from North to Harbour. Whether an alert actually caused better outcomes, rather than coming along with them, is a question for <a href=\"{CI}\">Causal Inference</a>.</p>")],
   story="<strong>The label that copied the doctors.</strong> Larkspur's data analyst built a first version of the alert on \"sent to hospital the same day\". It scored well. Then the nurse lead pointed out that on Fridays, when the nearest hospital was busiest, fewer patients were sent, so the model had learned that Friday visits were less urgent. The label was rebuilt from what the hospital found, not from the referral. Constructed, but the mechanism is the one the 2019 study describes.")],
 demo=dict(h2="The task map", lede="Build a task map for Larkspur North, then for your own service. For each task: what a model would do, who decides, both errors and who pays, and what the model would really predict.",
  fig=fig("a1d", 236, "Four steps: list the tasks, name who decides, name both errors, and name the label.", "list it, own it, cost it, label it", [
     cells(40, 40, 4, 4, 32, 18, {(0, 0): "soft", (1, 0): "soft", (2, 0): "soft", (3, 0): "soft"}),
     label(104, 156, "List the tasks", "B", "middle"), label(104, 174, "6 min", "S", "middle"), arrow(180, 78, 222, 78),
     person(236, 44, "soft"), label(258, 156, "Who decides", "L", "middle"), label(258, 174, "5 min", "S", "middle"), arrow(296, 78, 338, 78),
     bell(352, 46, "mint"), person(410, 44, "red"), label(408, 156, "Both errors", "L", "middle"), label(408, 174, "6 min", "S", "middle"), arrow(470, 78, 512, 78),
     doc(528, 34, 66, 84, "mint", 4), label(561, 156, "The label", "L", "middle"), label(561, 174, "5 min", "S", "middle"),
     label(30, 222, "A tool you cannot place on the map, with an owner and both errors, is not ready to buy.", "N")]),
  steps=[("<strong>List the tasks.</strong> Six minutes. Write six tasks in a day at Larkspur North where a model could help. For each, write whether it would flag, rank, draft or predict.", "★ Larkspur North, after you have tried", """
Booking         predict  who may not come
Front desk      flag     who may be urgent
Consulting room draft    the visit note
Results inbox   rank     what to read first
Letters         draft    referral letters
Phone line      flag     calls to call back first"""),
   ("<strong>Who decides.</strong> Five minutes. Next to each task, write the role that makes the decision, and the oversight level: in the loop (approves each output) or over the loop (watches and can step in).", "★ Owners", """
Booking          booking team      over the loop
Front desk       nurse lead        in the loop
Consulting room  duty doctor signs in the loop
Results inbox    duty doctor       in the loop
Letters          duty doctor signs in the loop
Phone line       nurse lead        in the loop

No line says "the system"."""),
   ("<strong>Both errors.</strong> Six minutes. Pick the front desk alert and the booking prediction. For each, write the false alarm, the miss, and who pays for each.", "★ Two tools, four errors", """
Alert, false alarm   nurse time, patient worry
Alert, miss          a patient who needed
                     hospital care that day
No-show, wrong "will not come"
                     a double-booked slot: a wait
No-show, wrong "will come"
                     an empty slot: lost time"""),
   ("<strong>The label.</strong> Five minutes. For the alert, write what it should predict, and what a lazy version would predict instead. Then do the same for one AI tool your own service uses or is being offered.", "★ Larkspur's alert", """
Should predict  needed urgent hospital
                care that day, from what
                the hospital found
Lazy version    was sent to hospital
                (copies past decisions,
                 busy Fridays included)""")],
  bad=("A task map that is a shopping list", "Use AI for triage.\nUse AI for notes.\nUse AI for scheduling.\nOwner: the system.\nErrors: rare.\n\nWho decides when the alert is wrong?")),
 home_h2="Before session 2", home=["Draw a task map of one service you know: six tasks, what a model would do at each, and who decides.", "For one task, write both errors and who pays for each, in plain words.", "For one AI tool your organisation uses or is being sold, find out what it was trained to predict and how that was recorded.", "Write down one number a vendor quoted to you, and what you would ask next."],
 quiz=[dict(q="A vendor's tool \"automatically triages walk-in patients\". What is the first thing to change in that sentence?", a=1, o=["Nothing: automatic triage saves nurse time", "Name the person who makes each triage decision, with the tool only flagging", "Add the tool's accuracy", "Say which hospital the tool came from"], why="The guidance read here keeps a person in control of clinical decisions. The tool flags; a named role decides, and can disagree."),
  dict(q="For a no-show predictor, which pair names both errors?", a=3, o=["Too slow and too expensive", "Wrong for children and wrong for adults", "A false alarm and a crash", "A patient marked as not coming who comes, and one marked as coming who does not"], why="Every flag or prediction can be wrong in two directions. Here: a double-booked slot and a wait, or an empty slot and lost clinic time."),
  dict(q="Why can a model trained on \"was sent to hospital\" go wrong?", a=0, o=["It learns past referral decisions, including their mistakes, instead of who needed care", "Hospitals do not record referrals", "Referral data is always too small", "It cannot be used at a walk-in clinic"], why="The label records what doctors did. A model trained on it copies those decisions. Obermeyer and colleagues showed the same with cost used for need.")],
 sources=[(1, "Humans should remain in control of health-care systems and medical decisions; data from high-income countries may not travel", "World Health Organization, Ethics and governance of artificial intelligence for health, 28 June 2021, pp. xi-xii. Read 19 December 2026"), (1, "Human oversight mandatory for clinical use; no AI deciding without a human making the final decision; three oversight levels", "Ministry of Health and Health Sciences Authority, Singapore, Artificial Intelligence in Healthcare Guidelines (AIHGle 2.0), March 2026, pp. 12, 23-24"), (1, "Principle 7: the performance of the Human-AI team", "US FDA, Health Canada and UK MHRA, Good Machine Learning Practice for Medical Device Development: Guiding Principles, October 2021"), (1, "Automation bias", "Regulation (EU) 2024/1689 (AI Act), Article 14(4)(b)"), (1, "Cost used as a proxy for illness; 17.7% to 46.5%", "Obermeyer Z et al., Dissecting racial bias in an algorithm used to manage the health of populations, Science, 25 October 2019 (abstract)"), (1, "Few have yet demonstrated real benefit to patient care", "Vasey B et al., DECIDE-AI reporting guideline, Nature Medicine, May 2022 (abstract)"), (0, "Larkspur Clinic, its tasks, label and stories", "Constructed for teaching")],
 cheat=[("Four kinds", "Flag, rank, draft, predict."), ("Owner", "A named role decides, never the system."), ("Two errors", "False alarm and miss, each with a payer."), ("The team", "Judge person and tool together."), ("The label", "What exactly was predicted, and how recorded?"), ("Proxies", "Cost is not need; referral is not urgency.")],
 next="The map names the front desk alert and both its errors. Session 2 puts numbers on them: why an alert that is 98% accurate can miss every urgent patient, and what one threshold costs the nurses.")
