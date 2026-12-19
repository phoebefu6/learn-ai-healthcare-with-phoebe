from pagelib import *

SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'
STARTER = '<a href="https://github.com/phoebefu6/learn-ai-healthcare-with-phoebe/tree/main/starter">the starter</a>'

# the constructed Harbour day, as in materials/larkspur.py: (slot, group, predicted chance of not coming)
DAY = [(1, "A", .06), (2, "B", .30), (3, "A", .10), (4, "A", .08), (5, "B", .36), (6, "A", .12), (7, "A", .05),
       (8, "B", .24), (9, "A", .09), (10, "B", .40), (11, "A", .07), (12, "A", .14), (13, "B", .28), (14, "A", .11),
       (15, "B", .33), (16, "A", .06), (17, "A", .10), (18, "B", .22), (19, "A", .13), (20, "B", .38)]
RISKIEST = (5, 10, 15, 20)


def day_strip(base):
    """twenty bars, height = chance of not coming; a dot under each group B slot"""
    out = []
    for s, g, ns in DAY:
        x = 40 + (s - 1) * 40
        h = round(ns * 250)
        out.append(bar(x, base - h, 28, h, "mint" if s in RISKIEST else "soft"))
        if s in RISKIEST:
            out.append(label(x + 14, base - h - 8, f"{round(ns * 100)}%", "B", "middle"))
        if g == "B":
            out.append(dot(x + 14, base + 14, 4, "pri"))
        if s == 1:
            out.append(label(x, base + 38, "slot 1", "S"))
        elif s % 5 == 0:
            out.append(label(x + 14, base + 38, str(s), "S", "middle"))
    out.append(line(36, base + 2, 836, base + 2))
    return out


def policy_row(y, name, slots, a, b, empty, main=False):
    """two bars for one policy at four extra bookings: group A, then group B; then empty slots"""
    k = 14
    return [label(40, y + 15, name, "L"), label(40, y + 33, "slots " + slots, "S"),
            bar(272, y, round(a * k), 20, "white"), label(272 + round(a * k) + 10, y + 15, f"A {a}%", "L"),
            bar(272, y + 26, round(b * k), 20, "mint" if main else "soft"), label(272 + round(b * k) + 10, y + 41, f"B {b}%", "B" if main else "L"),
            label(760, y + 34, f"{empty}", "V", "middle")]


def bus(x, y):
    """120 x 62: a bus, the picture of the trip group B makes"""
    return [path(f"M{x} {y+8} Q{x} {y} {x+8} {y} L{x+112} {y} Q{x+120} {y} {x+120} {y+8} L{x+120} {y+46} L{x} {y+46} Z", fill="tint"),
            path(f"M{x+10} {y+10} L{x+30} {y+10} L{x+30} {y+26} L{x+10} {y+26} Z", fill="white"),
            path(f"M{x+40} {y+10} L{x+60} {y+10} L{x+60} {y+26} L{x+40} {y+26} Z", fill="white"),
            path(f"M{x+70} {y+10} L{x+90} {y+10} L{x+90} {y+26} L{x+70} {y+26} Z", fill="white"),
            path(f"M{x+98} {y+10} L{x+112} {y+10} L{x+112} {y+40} L{x+98} {y+40} Z", fill="white"),
            dot(x + 26, y + 50, 8, "white"), dot(x + 94, y + 50, 8, "white")]


PAGE = dict(
 level=3, accent="no-shows", aud=["Clinic and hospital operations leads, analysts and clinicians", "No code: the exercise runs in the page"],
 agenda=["Predicting no-shows, booking extra patients, and who ends up waiting", "Book the extra patients"],
 desc="A no-show model predicts who will not come, and the clinic books extra patients into those slots. Learn what overbooking buys and what it costs, see why one group can end up doing most of the waiting, and write a fairness check for a scheduling model.",
 sub="A no-show is a patient who has a booking and does not come. A model can predict the chance of a no-show for each booking, and the clinic can then book an extra patient into the slots most likely to be empty. More patients are seen. But when both people come, one of them waits, and the model decides whose slot that is. This session runs one clinic day, shows who ends up waiting, and has you write a fairness check.",
 intro_h2="Where this session sits",
 intro="Session 4 judged a scribe, whose errors fall on one note at a time. A booking model's errors fall on groups of people, and you only see them when you count by group. The example is <strong>one constructed clinic day at Larkspur Harbour</strong>, made up for teaching: the patients, their groups and every number about them. The studies, the US rule and the quotes are real, and were read on 19 December 2026. These sessions teach how to judge AI tools and the work around them, not how to diagnose or treat anyone, and nothing here is medical advice. <strong>Overbooking</strong> means booking a second patient into a slot that already has one, because the model predicts the first may not come.",
 win="You leave with the results of four booking policies on one clinic day, a clear view of who waits under each, and a written fairness check for a scheduling or allocation model in your own service: which groups, which number for each group, and what gap triggers a change.",
 parts=[
  dict(covers="predicting no-shows and overbooking", h2="What overbooking buys, and what it costs", mins=5,
   lede="Harbour has 20 slots of 15 minutes in a morning and early afternoon session. A model gives each booked patient a predicted chance of not coming. With no extra bookings, the clinic expects to see 16.4 patients and to have 3.6 empty slots. Booking extra patients from the waiting list fills some of those slots, and creates a new cost: when both people come, one waits.",
   fig=fig("a5a", 420, "Twenty bars, one per slot, showing each booked patient's predicted chance of not coming. Eight slots have a dot marking group B, patients who rely on two buses. The four tallest bars, slots 5, 10, 15 and 20 at 36%, 40%, 33% and 38%, are shaded, and all four are group B. Below: what can happen in an overbooked slot: neither person comes, one comes and is seen on time, or both come and one waits a slot. A box gives the day's totals: with no extra bookings 16.4 seen and 3.6 empty slots; with four extra in the riskiest slots 19.6 seen, 2.4 empty and 2.1 slots where both came.", "overbooking turns empty slots into patients seen, and some into waits", [
     label(40, 34, "ONE CONSTRUCTED DAY AT LARKSPUR HARBOUR: 20 SLOTS OF 15 MINUTES", "A"),
     label(40, 56, "Bar height: the model's predicted chance that the booked patient does not come.", "S"),
     *day_strip(186),
     dot(46, 254, 4, "pri"), label(58, 258, "group B: relies on two buses (8 patients)", "S"),
     label(340, 258, "no dot: group A, lives near (12 patients)", "S"),
     bar(610, 247, 14, 14, "mint"), label(632, 258, "the four riskiest slots", "S"),
     line(40, 280, 840, 280, dash=True),
     label(40, 306, "AN OVERBOOKED SLOT, THREE WAYS", "A"),
     box(40, 320, 74, 54, "", [], fill="none", dash=True),
     label(40, 394, "Neither comes", "L"), label(40, 410, "an empty slot", "S"),
     person(190, 318, "soft", 0.8),
     label(170, 394, "One comes", "L"), label(170, 410, "seen on time", "S"),
     person(300, 318, "soft", 0.8), person(346, 318, "tint", 0.8),
     label(300, 394, "Both come", "L"), label(300, 410, "one waits a slot", "S"),
     box(470, 306, 370, 92, "The day's totals", ["No extra bookings: 16.4 seen, 3.6 empty slots.", "4 extra, riskiest slots: 19.6 seen, 2.4 empty,", "and 2.1 slots where both came."], fill="white")]),
   cards=[("live", "What the model predicts", 3, "<p>A <strong>no-show model</strong> is trained on past bookings, each marked \"came\" or \"did not come\". For a new booking it gives a predicted chance of not coming. At Harbour the 12 patients in group A, who live near, sit between 5% and 14%. The 8 patients in group B, who rely on two buses, sit between 22% and 40%. Nobody told the model about buses. It learned from what it was given, such as home address, distance and past missed visits, and these carry the bus trip.</p>"),
     ("live", "What four extra bookings buy", 3, "<p>Book the four patients on the waiting list into the four riskiest slots, and the clinic expects to see 19.6 patients instead of 16.4. Empty slots fall from 3.6 to 2.4. The price is 2.1 slots, on average, where both patients came. In each of those, one person waits a slot. Each is equally likely to be the one who waits. That is the whole trade: more people seen, and some waiting, and the next part asks who does it.</p>"),
     ("self", "Why not book more?", 2, "<p>Every extra booking adds patients seen only when the first patient does not come. It adds a wait every time both come. In a slot where the booked patient has a 10% chance of not coming, a second booking almost always means a wait. This is why booking models choose the riskiest slots first. Try 1, 2, 3 and 4 extra in the exercise below and watch both numbers move together.</p>")],
   story="<strong>The quiet slots.</strong> At Larkspur Harbour, the clinic manager noticed that the afternoon often had gaps while the waiting list was long. The data analyst offered the no-show model as the fix, and the nurse lead asked one question before it went live: when two people turn up for one slot, who waits? Constructed, but it is the question the rest of this session answers."),
  dict(covers="who waits", h2="Who ends up waiting?", mins=5,
   lede="Put the four extra bookings in the riskiest slots, and all four land on group B. For a group B patient who comes, the chance of waiting a slot is 21.3%. For group A it is 4.7%. Two other policies share the waiting differently, and each leaves a few more slots empty. The model was never told anyone's group.",
   fig=fig("a5b", 452, "Bar chart for four extra bookings. Riskiest slots, slots 5, 10, 15 and 20: chance of waiting a slot 4.7% for group A and 21.3% for group B, 2.4 empty slots. Spread through the day, slots 3, 8, 13 and 18: 9.0% and 20.8%, 2.9 empty. Riskiest, taking turns by group, slots 10, 12, 19 and 20: 10.8% and 14.9%, 2.8 empty. All three see 19.6 patients. Below, the chain: lives far and takes two buses, a higher predicted chance of not coming, the extra patient is booked into that slot, and group B waits.", "the riskiest slots were all group B, so group B does most of the waiting", [
     label(40, 34, "FOUR EXTRA BOOKINGS: CHANCE OF WAITING A SLOT, FOR A PATIENT WHO COMES", "A"),
     label(40, 62, "A: group A, lives near. B: group B, two buses. Shaded: the policy with the widest gap.", "S"),
     label(760, 62, "empty slots", "S", "middle"),
     *policy_row(80, "Riskiest slots", "5, 10, 15, 20", 4.7, 21.3, 2.4, main=True),
     *policy_row(158, "Spread through the day", "3, 8, 13, 18", 9.0, 20.8, 2.9),
     *policy_row(236, "Riskiest, taking turns by group", "10, 12, 19, 20", 10.8, 14.9, 2.8),
     label(40, 318, "All three see 19.6 patients: the extra patients come either way.", "N"),
     line(40, 336, 840, 336, dash=True),
     label(40, 362, "THE MODEL IS NEVER TOLD THE GROUP. DISTANCE AND BUSES CARRY IT.", "A"),
     box(40, 378, 168, 46, "", ["Lives far, takes two buses"], fill="white"),
     arrow(214, 401, 248, 401),
     box(254, 378, 180, 46, "", ["Higher predicted chance of not coming"], fill="white"),
     arrow(440, 401, 474, 401),
     box(480, 378, 168, 46, "", ["Extra patient booked into that slot"], fill="white"),
     arrow(654, 401, 688, 401),
     box(694, 378, 146, 46, "", ["Group B waits"], fill="mint")]),
   cards=[("live", "Three policies, one day", 3, "<p><strong>Riskiest slots</strong> books into the four slots most likely to be empty. It leaves the fewest empty slots, 2.4, and puts all four extra bookings on group B: 21.3% against 4.7%. <strong>Spread through the day</strong> books into slots 3, 8, 13 and 18 whatever the model says: 20.8% against 9.0%, with 2.9 empty. <strong>Riskiest, taking turns by group</strong> picks the riskiest slot in group B, then in group A, and so on: 14.9% against 10.8%, with 2.8 empty. That is a third of a slot more empty each day than the riskiest policy, which is the price of sharing the waiting.</p>"),
     ("live", "The real case", 3, "<p>Samorani and colleagues studied appointment scheduling in a large specialty clinic, published in 2022. They explain the mechanism: \"if a racial group is characterized by a higher no-show risk, then the patients belonging to that racial group will be scheduled into or right after overbooked slots disproportionately to the general population.\" Their result: \"We demonstrate that state-of-the-art scheduling systems cause the black patients in our data set to wait about 30% longer than nonblack patients.\"</p>"),
     ("self", "Not because of who they are", 2, "<p>In a shorter 2020 piece, Samorani and Blount wrote that \"Black patients are overbooked, not because they're Black but because of the lived experiences of being Black and having a low income.\" The model does not need a race or group column to sort people by group. Distance, bus routes, work shifts and past missed visits can carry it. Leaving the group out of the model does not leave it out of the result. You can only see the gap by counting the waits for each group.</p>")],
   story="<strong>About 30% longer.</strong> Samorani and colleagues found that the scheduling methods they tested, built to keep total waiting low for all patients, made Black patients in their data wait about 30% longer than other patients. The patients with the highest predicted no-show risk were booked into or next to the overbooked slots. The same mechanism produces Larkspur's constructed numbers. Their paper, in Manufacturing and Service Operations Management in 2022, also reports that \"the race-unaware methodologies fail to obtain both efficiency and fairness.\""),
  dict(covers="what to do about it, contested", h2="What to do about it: an open argument", mins=5,
   lede="People who study this disagree about the fix. Some say use the group to balance the waits. Some say fix what the model predicts, or the cause of the missed visits. Some argue against adjusting clinical algorithms by race at all. The law also has something to say. This part sets out each side. It does not settle the argument, and neither should you alone.",
   fig=fig("a5c", 440, "A map of positions around one problem: group B waits longer. Top left: use the group to balance the waits, Samorani and colleagues 2022, a race-aware objective. Top right: fix the label or the cause, Obermeyer and colleagues 2019. Bottom left: argue against race correction, Vyas and colleagues 2020, by title. Bottom right: fix it outside the model with transport help and reminders, constructed Larkspur options, with a bus drawn. Below: the US rule 45 CFR 92.210 and a note that a lawyer should advise.", "four answers to one gap, and a rule that applies to all of them", [
     label(40, 34, "ONE GAP, FOUR ANSWERS", "A"),
     box(40, 52, 270, 82, "Use the group to balance", ["Samorani and colleagues, 2022:", "a race-aware objective"], fill="white"),
     box(570, 52, 270, 82, "Fix the label or the cause", ["Obermeyer and colleagues, 2019:", "change what is predicted"], fill="white"),
     box(340, 156, 200, 64, "Group B waits longer", ["21.3% against 4.7%"], fill="mint", center=True),
     box(40, 242, 270, 82, "Argue against race correction", ["Vyas and colleagues, 2020", "(cited by title only)"], fill="white"),
     box(570, 242, 270, 82, "Fix it outside the model", ["transport help, reminders:", "constructed Larkspur options"], fill="white"),
     arrow(314, 128, 352, 152), arrow(566, 128, 528, 152), arrow(314, 248, 352, 224), arrow(566, 248, 528, 224),
     line(40, 346, 840, 346, dash=True),
     doc(40, 360, 46, 62, "white", 3),
     label(100, 378, "US rule 45 CFR 92.210 (2024): no discrimination through patient care decision support tools.", "L"),
     label(100, 398, "Using a protected characteristic, even to balance waits: ask a lawyer first.", "S"),
     *bus(720, 356)]),
   cards=[("live", "Use the group to balance", 3, "<p>Samorani and colleagues propose a different goal for the scheduler. \"We develop a race-aware objective, which instead of minimizing the waiting times of all patients, minimizes the waiting times of the racial group expected to wait the longest.\" In their data it removed the gap at a similar cost. At Larkspur, \"Riskiest, taking turns by group\" is a simple version of the same idea, and it needs the clinic to record each patient's group.</p><p><strong>Fix the label or the cause.</strong> Obermeyer and colleagues, in 2019, traced bias in another tool to what it predicted: \"the choice of convenient, seemingly effective proxies for ground truth can be an important source of algorithmic bias in many contexts.\" On this side, the question is why group B misses visits, and whether the model should predict something else. Session 1 showed that case.</p>"),
     ("live", "The other objections, and the law", 3, "<p>Vyas, Eisenstein and Jones argued in 2020, in \"Hidden in Plain Sight - Reconsidering the Use of Race Correction in Clinical Algorithms\", against adjusting clinical algorithms by race. We name it by title only, because we did not read its text.</p><p>In the US, rule 45 CFR 92.210 says \"A covered entity must not discriminate on the basis of race, color, national origin, sex, age, or disability in its health programs or activities through the use of patient care decision support tools.\" It also says \"a covered entity must make reasonable efforts to mitigate the risk of discrimination resulting from the tool's use\". Using race inside a scheduler to even out waits may sit uneasily with a rule like this. A lawyer should advise before any protected characteristic is used in a booking rule, in any country.</p>"),
     ("self", "The fix outside the model", 2, "<p>Group B misses more visits because the trip is hard. Larkspur could change that instead of only booking around it. Two constructed options: a transport voucher or a pickup for patients with two-bus trips, and a reminder message the day before with an easy way to cancel, so the slot can be offered to someone else. If group B comes more often, the model rates their slots less risky, and the extra bookings spread out. These options cost money and need their own check. They also treat the cause, which no booking policy does.</p>")],
   story="<strong>The rota meeting.</strong> At Larkspur, the data analyst brought the three policies to the clinic manager and the nurse lead. The clinic manager wanted the fewest empty slots. The nurse lead wanted the waits shared. The medical director asked for legal advice before any group was recorded for booking, and for a costed pilot of reminders and transport help. They chose to measure waits by group every month while they decided. Constructed, and the right answer here is still argued about.")],
 demo=dict(h2="Book the extra patients", lede="Run the clinic day under each policy, read the day in the starter file, and then write a fairness check for a scheduling or allocation model in your own service. A fairness check is a short, written test: which groups you count, which number you compare, and what gap makes you change something.",
  fig=fig("a5d", 236, "Four steps: try the policies in the exercise, read the clinic day file, write Larkspur's fairness check, write your own.", "book it, read it, check it, own it", [
     dial(40, 40, "white"), label(75, 156, "Try the policies", "B", "middle"), label(75, 174, "6 min", "S", "middle"), arrow(126, 76, 172, 76),
     cells(186, 40, 4, 4, 30, 18, {(1, 3): "mint", (3, 3): "mint"}), label(246, 156, "Read the day", "L", "middle"), label(246, 174, "5 min", "S", "middle"), arrow(320, 76, 366, 76),
     doc(380, 34, 66, 88, "mint", 4), label(413, 156, "Larkspur's check", "L", "middle"), label(413, 174, "6 min", "S", "middle"), arrow(460, 76, 506, 76),
     person(520, 44, "soft"), doc(574, 40, 56, 76, "white", 3), label(574, 156, "Your own check", "L", "middle"), label(574, 174, "5 min", "S", "middle"),
     label(30, 222, "A gap you never count is a gap you never see.", "N")]),
  widget='    <div id="ahc-bench" data-mode="schedule"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Try the policies.</strong> Six minutes. In the exercise, choose a number of extra patients (the chips <em>0</em> to <em>4</em>), then a policy: <em>Riskiest slots</em>, <em>Spread through the day</em>, or <em>Riskiest, taking turns by group</em>. For each policy at 4 extra, write patients seen, empty slots, and the chance of waiting a slot for group A and for group B. Before you look, guess which policy is kindest to group B.", "★ At 4 extra, after you have tried", """
                 seen  empty  A      B
Riskiest slots   19.6  2.4    4.7%   21.3%
Spread           19.6  2.9    9.0%   20.8%
Taking turns     19.6  2.8    10.8%  14.9%

Same patients seen. Taking turns shares
the waiting, at a third of a slot more
empty each day than riskiest slots."""),
   (f"<strong>Read the day.</strong> Five minutes. Open <code>larkspur-clinic-day.csv</code> from {STARTER}, or use the table on paper. Each row is a slot: start time, group, and the predicted chance of not coming. Find the four riskiest slots and write their group and time. Then add up the chance of not coming for each group.", "★ The four riskiest, after you have tried", """
slot 10  11:15  group B  40%
slot 20  13:45  group B  38%
slot  5  10:00  group B  36%
slot 15  12:30  group B  33%

Expected empty slots with no extra:
group A (12 patients)  1.11
group B (8 patients)   2.51
All four riskiest slots are group B."""),
   ("<strong>Larkspur's fairness check.</strong> Six minutes. Write a fairness check for the Harbour booking model in five lines: the groups, the number for each group, the gap that triggers a change, how often it is checked, and who acts. Then test it on the three policies.", "★ One fairness check, constructed", """
Groups    A lives near, B two-bus trips
          (from home area, not race)
Number    chance of waiting a slot, for a
          patient who comes; empty slots
Trigger   B more than 1.5 times A
Checked   monthly, by the data analyst
Acts      clinic manager; legal advice
          before any group is used to book

Riskiest slots 21.3% vs 4.7%: fails.
Taking turns   14.9% vs 10.8%: passes."""),
   ("<strong>Your own check.</strong> Five minutes. Pick a scheduling or allocation model in your own service: bookings, bed allocation, a call-back list, a home visit route. Write the same five lines for it. Then ask a partner which group your check leaves out.",)],
  bad=("A fairness check that cannot fail", "Groups: none recorded.\nNumber: total patients seen.\nTrigger: complaints.\nChecked: when there is time.\nActs: the vendor.\n\nResult: more patients seen. Fair?")),
 scripts=SCRIPTS,
 home_h2="Before session 6", home=["Find one scheduling or allocation tool in your organisation, and ask whether anyone counts its results by group.", "For that tool, write which groups could be sorted by distance, transport, work shifts or past missed visits, even if no group is recorded.", "Ask who in your organisation gives legal advice on using a protected characteristic, before you need it.", "List two fixes outside the model, such as reminders or transport help, and what each would cost to try."],
 quiz=[dict(q="Harbour's no-show model is never told anyone's group, yet all four extra bookings land on group B. Why?", a=1, o=["The model was secretly given the group", "Distance and bus trips raise group B's predicted no-show chance, and the policy picks the riskiest slots", "Group B patients asked for later appointments", "The waiting list had more group B patients"], why="The model learns from inputs that carry the group. A policy that picks the riskiest slots then follows the group, with no group column anywhere."),
  dict(q="The clinic manager moves from \"Riskiest slots\" to \"Riskiest, taking turns by group\" at 4 extra. What changes?", a=3, o=["Fewer patients are seen, about one fewer a day", "Nothing: both policies give the same waits", "Group A stops waiting at all", "Same 19.6 seen; group B's chance of waiting falls to 14.9%, group A's rises to 10.8%, and a third of a slot more is empty"], why="The extra patients come either way, so patients seen do not change. Sharing the waits moves some to group A and leaves a little more empty time."),
  dict(q="A vendor says its no-show model is fair because it does not use race or any group variable. What is the best reply?", a=0, o=["Leaving the group out does not stop other inputs carrying it: show us the waits counted by group", "Then it is fair, and no check is needed", "Then add race as an input to make it fairer", "Fairness only matters for clinical models, not booking"], why="Samorani and colleagues found the gap with race-unaware methods. Whether to use the group in a fix is argued about and needs legal advice; counting by group is how you see the gap at all.")],
 sources=[(1, "Higher no-show risk groups booked into or next to overbooked slots; black patients waited about 30% longer; race-aware objective; race-unaware methods fail to get both efficiency and fairness", "Samorani M et al., Overbooked and Overlooked: Machine Learning and Racial Bias in Medical Appointment Scheduling, Manufacturing & Service Operations Management, 2022 (abstract). Read 19 December 2026"), (1, "Overbooked not because they're Black but because of lived experiences", "Samorani M, Blount LG, Machine Learning and Medical Appointment Scheduling, American Journal of Public Health, April 2020"), (1, "No discrimination through patient care decision support tools; reasonable efforts to mitigate", "US 45 CFR 92.210, Nondiscrimination in the use of patient care decision support tools (eCFR, 2024 text)"), (1, "Convenient proxies as a source of algorithmic bias", "Obermeyer Z et al., Science, 25 October 2019 (abstract)"), (0, "Against race correction in clinical algorithms", "Vyas DA, Eisenstein LG, Jones DS, NEJM, 2020: named by title only; text not read"), (1, "The clinic day under three policies", "Calculated in the page from the constructed day; a separate Python program gives the same results"), (0, "Larkspur Harbour's patients, groups, options and stories", "Constructed for teaching")],
 cheat=[("No-show model", "Predicts who may not come."), ("Overbooking", "More seen, and some wait."), ("Count by group", "The gap hides in the total."), ("Proxies", "Distance and buses carry the group."), ("Fixes argued", "Balance, relabel, or fix the cause."), ("The law", "Ask a lawyer before using a group.")],
 next="Sessions 2 to 5 each found one kind of gap: the base rate, a new site, a drafted note, a group that waits. Session 6 puts them together into a go-live review, with what the rules ask, a model that changes after go-live, and what patient data leaves the clinic.")
