"""Larkspur Clinic - the constructed case for learn-ai-healthcare-with-phoebe. Internal.

Everything here is made up for teaching. One file defines the data and computes every number the pages
state; it writes assets/model-data.js for the in-page model (assets/model-live.js), and compare_model.py
checks that the page computes the same numbers.

Run: python3 materials/larkspur.py          (write model-data.js, print key numbers)
     python3 materials/larkspur.py --json   (key numbers as JSON)
"""
from __future__ import annotations

import json
import math
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCALE = 10000                      # scores are stored as integers: risk x 10,000
DAYS = 250                         # clinic days in the year

# ---------------------------------------------------------------- the urgent-care alert
# Each visit gets a hidden "signal" x. Urgent cases: x ~ N(mu, 1). Others: x ~ N(0, 1).
# The alert was built at North, so its score is North's true risk for that signal:
#   risk(x) = sigmoid(logit(prev_north) + mu_north * x - mu_north**2 / 2)
SITES = {
    "north":   {"name": "Larkspur North", "visits": 6000, "urgent": 120, "mu": 1.6, "seed": 11},
    "harbour": {"name": "Larkspur Harbour", "visits": 3000, "urgent": 180, "mu": 1.0, "seed": 29},
}
THRESHOLDS = [0.01, 0.02, 0.05, 0.10, 0.20, 0.30, 0.50]
BINS = [0.0, 0.01, 0.02, 0.05, 0.10, 0.20, 0.40, 1.0001]


def sigmoid(z: float) -> float:
    return 1 / (1 + math.exp(-z))


def logit(p: float) -> float:
    return math.log(p / (1 - p))


N = SITES["north"]
A0 = logit(N["urgent"] / N["visits"]) - N["mu"] ** 2 / 2
A1 = N["mu"]


def make_site(key: str) -> list[list[int]]:
    """Return [[score_int, urgent01], ...] sorted by score descending, then urgent first."""
    s = SITES[key]
    rnd = random.Random(s["seed"])
    rows = []
    for i in range(s["visits"]):
        y = 1 if i < s["urgent"] else 0
        x = rnd.gauss(s["mu"] if y else 0.0, 1.0)
        rows.append([int(round(sigmoid(A0 + A1 * x) * SCALE)), y])
    rows.sort(key=lambda r: (-r[0], -r[1]))
    return rows


DATA = {k: make_site(k) for k in SITES}


def counts(rows, t: float, shift: float = 0.0) -> dict:
    """Alert when score >= t. shift moves every score on the log-odds scale (recalibration)."""
    tp = fp = 0
    for sc, y in rows:
        p = adj(sc, shift)
        if p >= t - 1e-12:
            if y: tp += 1
            else: fp += 1
    pos = sum(y for _, y in rows)
    n = len(rows)
    fn, tn = pos - tp, n - pos - fp
    alerts = tp + fp
    return {
        "n": n, "pos": pos, "tp": tp, "fp": fp, "fn": fn, "tn": tn, "alerts": alerts,
        "sens": tp / pos, "spec": tn / (n - pos), "ppv": (tp / alerts) if alerts else None,
        "acc": (tp + tn) / n, "per_day": alerts / DAYS, "per_tp": (alerts / tp) if tp else None,
    }


def adj(sc: int, shift: float) -> float:
    p = min(max(sc / SCALE, 1e-6), 1 - 1e-6)
    return sigmoid(logit(p) + shift) if shift else p


def auc(rows) -> float:
    """Probability a random urgent case scores above a random other visit; ties count half."""
    pos = [s for s, y in rows if y]
    neg = sorted(s for s, y in rows if not y)
    import bisect
    tot = 0.0
    for s in pos:
        lo = bisect.bisect_left(neg, s)
        hi = bisect.bisect_right(neg, s)
        tot += lo + 0.5 * (hi - lo)
    return tot / (len(pos) * len(neg))


def calibration(rows, shift: float = 0.0) -> list[dict]:
    out = []
    for i in range(len(BINS) - 1):
        lo, hi = BINS[i], BINS[i + 1]
        g = [(adj(s, shift), y) for s, y in rows if lo <= adj(s, shift) < hi]
        if not g:
            out.append({"lo": lo, "hi": min(hi, 1.0), "n": 0, "pred": None, "obs": None})
            continue
        out.append({"lo": lo, "hi": min(hi, 1.0), "n": len(g), "pred": sum(p for p, _ in g) / len(g),
                    "obs": sum(y for _, y in g) / len(g)})
    return out


def mean_pred(rows, shift: float = 0.0) -> float:
    return sum(adj(s, shift) for s, _ in rows) / len(rows)


def recal_shift(rows) -> float:
    """Intercept-only recalibration: the log-odds shift that makes mean predicted risk equal the observed rate.
    Bisection, 80 steps, so the browser gets the same answer."""
    target = sum(y for _, y in rows) / len(rows)
    lo, hi = -5.0, 5.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if mean_pred(rows, mid) < target: lo = mid
        else: hi = mid
    return (lo + hi) / 2


# ---------------------------------------------------------------- the scribe audit (session 4)
TRANSCRIPT = [
    ("t1", "Clinician", "What brings you in today?"),
    ("t2", "Patient", "I've had a cough for about ten days, and a fever since Sunday."),
    ("t3", "Clinician", "Any chest pain, or trouble breathing?"),
    ("t4", "Patient", "A little tightness in my chest when I cough. My breathing is fine."),
    ("t5", "Daughter", "She has been more tired than usual, and she fell in the kitchen on Tuesday."),
    ("t6", "Clinician", "Did you hurt yourself when you fell?"),
    ("t7", "Patient", "Only a bruise on my arm. I don't remember feeling dizzy."),
    ("t8", "Clinician", "Are you allergic to any medicines?"),
    ("t9", "Patient", "Yes, penicillin. I came out in a rash."),
    ("t10", "Clinician", "I'm listening to your chest now. I can hear some crackles on the right side."),
    ("t11", "Clinician", "Your temperature is 38.4 degrees."),
    ("t12", "Clinician", "Because of the penicillin allergy, I'll prescribe doxycycline for five days."),
    ("t13", "Clinician", "If the fever is not better in three days, or you feel short of breath, come back or call us the same day."),
    ("t14", "Clinician", "I'd also like the nurse to check your blood pressure standing up, because of the fall."),
]
KINDS = {"ok": "Matches the visit", "invented": "Not said at all", "changed": "Said differently", "speaker": "Said by someone else"}
NOTE = [
    ("n1", "Cough for 10 days, fever since Sunday.", "ok", ["t2"], ""),
    ("n2", "Denies chest pain.", "changed", ["t4"], "The patient described chest tightness when coughing. The note turned it into a denial."),
    ("n3", "Patient reports tiredness and a fall on Tuesday.", "speaker", ["t5"], "The daughter said this, not the patient. Who noticed it matters when the patient does not remember."),
    ("n4", "Bruise on the arm from the fall; no other injury.", "ok", ["t7"], ""),
    ("n5", "Chest: crackles on the right side.", "ok", ["t10"], ""),
    ("n6", "Temperature 38.4.", "ok", ["t11"], ""),
    ("n7", "Oxygen level 97% on room air.", "invented", [], "Nobody measured or said an oxygen level. A normal-looking number that was never taken can stop someone checking."),
    ("n8", "Plan: amoxicillin for five days.", "changed", ["t12"], "The clinician chose doxycycline because of the penicillin allergy. Amoxicillin is a penicillin. This line could harm the patient."),
    ("n9", "Return the same day if the fever is not better in 3 days, or if short of breath.", "ok", ["t13"], ""),
]
OMITTED = {"t9": "The penicillin allergy is not in the note. With line n8 also wrong, the record now points towards the drug the patient reacted to.",
           "t14": "The standing blood pressure check, asked for because of the fall, is not in the note, so nobody may do it."}
HARM = {"n8", "t9"}   # the two that could harm this patient


def scribe_summary() -> dict:
    by = {}
    for _, _, k, _, _ in NOTE:
        by[k] = by.get(k, 0) + 1
    return {"lines": len(NOTE), "by_kind": by, "errors": len(NOTE) - by["ok"], "omitted": len(OMITTED),
            "harm": len(HARM), "total_problems": len(NOTE) - by["ok"] + len(OMITTED)}


# ---------------------------------------------------------------- scheduling (session 5)
SLOT_MIN = 15
# (slot, group, predicted chance of not coming). Group A lives near the clinic; group B relies on two buses.
BOOKED = [(1, "A", .06), (2, "B", .30), (3, "A", .10), (4, "A", .08), (5, "B", .36), (6, "A", .12), (7, "A", .05),
          (8, "B", .24), (9, "A", .09), (10, "B", .40), (11, "A", .07), (12, "A", .14), (13, "B", .28), (14, "A", .11),
          (15, "B", .33), (16, "A", .06), (17, "A", .10), (18, "B", .22), (19, "A", .13), (20, "B", .38)]
WAITLIST = [("W1", "A", .10), ("W2", "B", .30), ("W3", "A", .08), ("W4", "B", .26)]
POLICIES = {"riskiest": "Riskiest slots", "spread": "Spread through the day", "balanced": "Riskiest, taking turns by group"}


def pick_slots(policy: str, k: int) -> list[int]:
    if k == 0:
        return []
    if policy == "riskiest":
        order = sorted(BOOKED, key=lambda b: (-b[2], b[0]))
        return sorted(b[0] for b in order[:k])
    if policy == "spread":
        return [3 + 5 * i for i in range(k)]
    # balanced: take the riskiest remaining slot from group B, then A, then B, ...
    byg = {g: sorted([b for b in BOOKED if b[1] == g], key=lambda b: (-b[2], b[0])) for g in "AB"}
    out = []
    for i in range(k):
        g = "B" if i % 2 == 0 else "A"
        out.append(byg[g].pop(0)[0])
    return sorted(out)


def schedule(policy: str, k: int) -> dict:
    chosen = pick_slots(policy, k)
    extra = {s: WAITLIST[i] for i, s in enumerate(chosen)}       # W1 goes to the earliest chosen slot, and so on
    people = []                                                  # (group, show prob, expected wait if they come)
    empty = both = 0.0
    for slot, g, ns in BOOKED:
        s = 1 - ns
        if slot in extra:
            _, g2, ns2 = extra[slot]
            s2 = 1 - ns2
            people.append((g, s, SLOT_MIN / 2 * s2))
            people.append((g2, s2, SLOT_MIN / 2 * s))
            empty += ns * ns2
            both += s * s2
        else:
            people.append((g, s, 0.0))
            empty += ns
    seen = sum(p[1] for p in people)
    wait = {}
    for g in "AB":
        grp = [p for p in people if p[0] == g]
        wait[g] = sum(p[1] * p[2] for p in grp) / sum(p[1] for p in grp)
    return {"policy": policy, "k": k, "slots": chosen, "seen": seen, "empty": empty, "both": both,
            "wait_A": wait["A"], "wait_B": wait["B"], "pwait_A": wait["A"] / SLOT_MIN, "pwait_B": wait["B"] / SLOT_MIN,
            "booked_slots_B": sum(1 for s in chosen if BOOKED[s - 1][1] == "B")}


# ---------------------------------------------------------------- the vendor pitch (session 6)
CLAIMS = [
    ("c1", "AUC of 0.91, measured on our own development data.", True,
     "Only the builder's own data. Ask for results from clinics that had no part in building it (session 3).", 3),
    ("c2", "Tested at two outside clinics, with results shown by age group and by sex.", False, "", 0),
    ("c3", "At the recommended threshold, 22 of every 100 alerts at those clinics were urgent cases.", False, "", 0),
    ("c4", "Will cut missed urgent cases by 40%, based on our modelling.", True,
     "A modelled benefit, not a measured one. Ask what happened to patients in a real clinic (sessions 1 and 2).", 2),
    ("c5", "The model retrains itself every month on your clinic's data.", True,
     "A model that changes itself needs a written plan for what may change and how each change is tested before use (session 6).", 6),
    ("c6", "A clinician can dismiss any alert, and every dismissal is logged with a reason.", False, "", 0),
    ("c7", "Suitable for every patient, including children.", True,
     "The written intended use (claim c8) says adults. Nothing shows it was tested on children (session 1).", 1),
    ("c8", "Registered as a medical device, with its intended use written down: adults at walk-in visits.", False, "", 0),
    ("c9", "No setup needed: switch it on and it works as it did at our partner sites.", True,
     "A new site has different patients and different recording habits. Ask for a local check of alerts and calibration before go-live (session 3).", 3),
    ("c10", "We send you a monthly report of alerts, dismissals and confirmed urgent cases.", False, "", 0),
    ("c11", "Free text from the visit note is sent to a partner's language model to write the reason for each alert.", True,
     "Patient data leaves the clinic for a third party. Ask who processes it, where, for how long, and on what legal basis (session 6).", 6),
    ("c12", "Each alert shows the three readings that raised the score most.", False, "", 0),
]


# ---------------------------------------------------------------- key numbers
def site_numbers(key: str) -> dict:
    rows = DATA[key]
    sh = recal_shift(rows)
    return {
        "auc": auc(rows), "mean_pred": mean_pred(rows), "rate": SITES[key]["urgent"] / SITES[key]["visits"],
        "per_day_visits": SITES[key]["visits"] / DAYS,
        "by_t": {str(t): counts(rows, t) for t in THRESHOLDS},
        "never": counts(rows, 2.0),
        "cal": calibration(rows), "shift": sh,
        "recal_by_t": {str(t): counts(rows, t, sh) for t in THRESHOLDS},
        "recal_cal": calibration(rows, sh), "recal_mean": mean_pred(rows, sh),
    }


def key_numbers() -> dict:
    return {
        "sites": {k: site_numbers(k) for k in SITES},
        "scribe": scribe_summary(),
        "schedule": {p: [schedule(p, k) for k in range(5)] for p in POLICIES},
        "claims": {"total": len(CLAIMS), "gaps": sum(1 for c in CLAIMS if c[2])},
    }


# ---------------------------------------------------------------- starter files
def write_starter() -> None:
    d = ROOT / "starter"
    d.mkdir(exist_ok=True)
    for k, site in SITES.items():
        lines = ["visit_id,risk_score,urgent"]
        rnd = random.Random(site["seed"] + 100)          # shuffle so the file is not sorted by score
        rows = DATA[k][:]
        rnd.shuffle(rows)
        for i, (sc, y) in enumerate(rows, 1):
            lines.append(f"{k[0].upper()}{i:05d},{sc / SCALE:.4f},{y}")
        (d / f"larkspur-visits-{k}.csv").write_text("\n".join(lines) + "\n")
    lines = ["slot,start,group,chance_not_coming,who"]
    for slot, g, ns in BOOKED:
        mins = 9 * 60 + (slot - 1) * SLOT_MIN
        lines.append(f"{slot},{mins // 60:02d}:{mins % 60:02d},{g},{ns:.2f},booked")
    for w, g, ns in WAITLIST:
        lines.append(f",,{g},{ns:.2f},waiting list {w}")
    (d / "larkspur-clinic-day.csv").write_text("\n".join(lines) + "\n")
    md = ["# A constructed visit at Larkspur North, and the note an AI scribe drafted", "",
          "Constructed for teaching. Not a real patient. Nothing here is medical advice.", "", "## What was said", ""]
    md += [f"- **{t} {who}:** {line}" for t, who, line in TRANSCRIPT]
    md += ["", "## The drafted note", "", "Sort each line: " + "; ".join(KINDS.values()) + ". Then list what the note left out.", ""]
    md += [f"- **{n}** {text}" for n, text, *_ in NOTE]
    md += ["", "## Your audit", "", "| Line | Your sort | Compare with | Could it harm? |", "|---|---|---|---|"]
    md += [f"| {n} |  |  |  |" for n, *_ in NOTE]
    md += ["", "Left out:", "", "1. ", "2. ", ""]
    (d / "larkspur-scribe-visit.md").write_text("\n".join(md))


def write() -> dict:
    kn = key_numbers()
    data = {
        "scale": SCALE, "days": DAYS, "a0": A0, "a1": A1, "thresholds": THRESHOLDS, "bins": BINS,
        "sites": {k: {"name": v["name"], "visits": v["visits"], "urgent": v["urgent"], "rows": DATA[k]} for k, v in SITES.items()},
        "transcript": TRANSCRIPT, "kinds": KINDS, "note": NOTE, "omitted": OMITTED, "harm": sorted(HARM),
        "slot_min": SLOT_MIN, "booked": BOOKED, "waitlist": WAITLIST, "policies": POLICIES,
        "claims": CLAIMS,
        "expect": kn,
    }
    js = "// Generated by materials/larkspur.py. Larkspur Clinic is constructed for teaching. Do not edit by hand.\n"
    js += "window.LARKSPUR = " + json.dumps(data, separators=(",", ":")) + ";\n"
    (ROOT / "assets" / "model-data.js").write_text(js)
    write_starter()
    return kn


def show(kn: dict) -> None:
    for k, s in kn["sites"].items():
        print(f"{k}: AUC {s['auc']:.3f}  rate {s['rate']:.1%}  mean predicted {s['mean_pred']:.2%}  visits/day {s['per_day_visits']:.0f}  shift {s['shift']:.3f} -> mean {s['recal_mean']:.2%}")
        for t, c in s["by_t"].items():
            print(f"   t={float(t):.0%}: alerts {c['alerts']:5d} ({c['per_day']:.1f}/day)  tp {c['tp']:3d} fn {c['fn']:3d}  sens {c['sens']:.0%}  spec {c['spec']:.1%}  ppv {c['ppv'] if c['ppv'] is None else round(c['ppv']*100,1)}%  acc {c['acc']:.1%}  per tp {c['per_tp'] and round(c['per_tp'],1)}")
        nv = s["never"]; print(f"   never alert: acc {nv['acc']:.1%}, missed {nv['fn']}")
        print("   cal:", [(b['lo'], b['n'], b['pred'] and round(b['pred'], 3), b['obs'] and round(b['obs'], 3)) for b in s["cal"]])
        print("   recal t=10%:", {k2: s["recal_by_t"]["0.1"][k2] for k2 in ("alerts", "tp", "sens", "ppv")})
    print("scribe:", kn["scribe"])
    for p, runs in kn["schedule"].items():
        for r in runs:
            print(f"  {p:9s} k={r['k']} slots {r['slots']} seen {r['seen']:.2f} empty {r['empty']:.2f} both {r['both']:.2f} waitA {r['wait_A']:.2f} waitB {r['wait_B']:.2f}")
    print("claims:", kn["claims"])


if __name__ == "__main__":
    kn = write()
    if "--json" in sys.argv:
        print(json.dumps(kn, indent=1, default=str))
    else:
        show(kn)
        print("wrote assets/model-data.js", (ROOT / "assets" / "model-data.js").stat().st_size // 1024, "KB")
