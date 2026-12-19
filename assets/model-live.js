// Larkspur Clinic, the live model for learn-ai-healthcare-with-phoebe. Constructed for teaching.
// Part 1 (MODEL) is pure and runs in node too: materials/compare_model.py checks it against materials/larkspur.py.
// Part 2 draws the exercise. Modes (data-mode on #ahc-bench): threshold, shift, scribe, schedule, review.
(function (root) {
  "use strict";
  var L = root.LARKSPUR;

  // ------------------------------------------------------------------ MODEL
  function sigmoid(z) { return 1 / (1 + Math.exp(-z)); }
  function logit(p) { return Math.log(p / (1 - p)); }
  function adj(sc, shift) {
    var p = Math.min(Math.max(sc / L.scale, 1e-6), 1 - 1e-6);
    return shift ? sigmoid(logit(p) + shift) : p;
  }
  function counts(site, t, shift) {
    var rows = L.sites[site].rows, tp = 0, fp = 0, pos = 0, n = rows.length;
    for (var i = 0; i < n; i++) {
      var y = rows[i][1]; pos += y;
      if (adj(rows[i][0], shift || 0) >= t - 1e-12) { if (y) tp++; else fp++; }
    }
    var fn = pos - tp, tn = n - pos - fp, alerts = tp + fp;
    return { n: n, pos: pos, tp: tp, fp: fp, fn: fn, tn: tn, alerts: alerts, sens: tp / pos, spec: tn / (n - pos),
      ppv: alerts ? tp / alerts : null, acc: (tp + tn) / n, per_day: alerts / L.days, per_tp: tp ? alerts / tp : null };
  }
  function lowerBound(a, v) { var lo = 0, hi = a.length; while (lo < hi) { var m = (lo + hi) >> 1; if (a[m] < v) lo = m + 1; else hi = m; } return lo; }
  function upperBound(a, v) { var lo = 0, hi = a.length; while (lo < hi) { var m = (lo + hi) >> 1; if (a[m] <= v) lo = m + 1; else hi = m; } return lo; }
  var AUCS = {};
  function auc(site) {
    if (AUCS[site] !== undefined) return AUCS[site];
    var rows = L.sites[site].rows, pos = [], neg = [];
    rows.forEach(function (r) { (r[1] ? pos : neg).push(r[0]); });
    neg.sort(function (a, b) { return a - b; });
    var tot = 0;
    pos.forEach(function (s) { var lo = lowerBound(neg, s), hi = upperBound(neg, s); tot += lo + 0.5 * (hi - lo); });
    return (AUCS[site] = tot / (pos.length * neg.length));
  }
  function meanPred(site, shift) {
    var rows = L.sites[site].rows, t = 0;
    for (var i = 0; i < rows.length; i++) t += adj(rows[i][0], shift || 0);
    return t / rows.length;
  }
  function calibration(site, shift) {
    var rows = L.sites[site].rows, B = L.bins, out = [];
    for (var i = 0; i < B.length - 1; i++) {
      var lo = B[i], hi = B[i + 1], n = 0, ps = 0, ys = 0;
      for (var j = 0; j < rows.length; j++) { var p = adj(rows[j][0], shift || 0); if (p >= lo && p < hi) { n++; ps += p; ys += rows[j][1]; } }
      out.push({ lo: lo, hi: Math.min(hi, 1), n: n, pred: n ? ps / n : null, obs: n ? ys / n : null });
    }
    return out;
  }
  var SHIFTS = {};
  function recalShift(site) {
    if (SHIFTS[site] !== undefined) return SHIFTS[site];
    var s = L.sites[site], target = s.urgent / s.visits, lo = -5, hi = 5;
    for (var i = 0; i < 80; i++) { var mid = (lo + hi) / 2; if (meanPred(site, mid) < target) lo = mid; else hi = mid; }
    return (SHIFTS[site] = (lo + hi) / 2);
  }

  function pickSlots(policy, k) {
    if (!k) return [];
    var B = L.booked.slice();
    function byRisk(a, b) { return b[2] - a[2] || a[0] - b[0]; }
    if (policy === "riskiest") return B.sort(byRisk).slice(0, k).map(function (b) { return b[0]; }).sort(function (a, b) { return a - b; });
    if (policy === "spread") { var r = []; for (var i = 0; i < k; i++) r.push(3 + 5 * i); return r; }
    var g = { A: B.filter(function (b) { return b[1] === "A"; }).sort(byRisk), B: B.filter(function (b) { return b[1] === "B"; }).sort(byRisk) }, out = [];
    for (var j = 0; j < k; j++) out.push(g[j % 2 === 0 ? "B" : "A"].shift()[0]);
    return out.sort(function (a, b) { return a - b; });
  }
  function schedule(policy, k) {
    var chosen = pickSlots(policy, k), extra = {}, people = [], empty = 0, both = 0, half = L.slot_min / 2;
    chosen.forEach(function (s, i) { extra[s] = L.waitlist[i]; });
    L.booked.forEach(function (b) {
      var s = 1 - b[2];
      if (extra[b[0]]) {
        var w = extra[b[0]], s2 = 1 - w[2];
        people.push([b[1], s, half * s2]); people.push([w[1], s2, half * s]);
        empty += b[2] * w[2]; both += s * s2;
      } else { people.push([b[1], s, 0]); empty += b[2]; }
    });
    var seen = 0, wait = {};
    people.forEach(function (p) { seen += p[1]; });
    ["A", "B"].forEach(function (g) {
      var num = 0, den = 0;
      people.forEach(function (p) { if (p[0] === g) { num += p[1] * p[2]; den += p[1]; } });
      wait[g] = num / den;
    });
    return { policy: policy, k: k, slots: chosen, seen: seen, empty: empty, both: both, wait_A: wait.A, wait_B: wait.B,
      pwait_A: wait.A / L.slot_min, pwait_B: wait.B / L.slot_min,
      booked_slots_B: chosen.filter(function (s) { return L.booked[s - 1][1] === "B"; }).length };
  }
  function scribeSummary() {
    var by = {};
    L.note.forEach(function (n) { by[n[2]] = (by[n[2]] || 0) + 1; });
    var om = Object.keys(L.omitted).length;
    return { lines: L.note.length, by_kind: by, errors: L.note.length - by.ok, omitted: om, harm: L.harm.length, total_problems: L.note.length - by.ok + om };
  }
  // answers: {n1: "ok", ...}, missing: ["t9", ...]
  function scoreScribe(answers, missing) {
    var right = [], wrong = [];
    L.note.forEach(function (n) { (answers[n[0]] === n[2] ? right : wrong).push(n[0]); });
    var om = Object.keys(L.omitted), found = om.filter(function (t) { return missing.indexOf(t) >= 0; }),
      extra = missing.filter(function (t) { return om.indexOf(t) < 0; });
    return { right: right, wrong: wrong, found: found, extra: extra, harmFound: L.harm.filter(function (h) { return right.indexOf(h) >= 0 || found.indexOf(h) >= 0; }) };
  }
  function scoreClaims(flags) {
    var gaps = L.claims.filter(function (c) { return c[2]; }).map(function (c) { return c[0]; });
    return { found: gaps.filter(function (g) { return flags.indexOf(g) >= 0; }), missed: gaps.filter(function (g) { return flags.indexOf(g) < 0; }),
      extra: flags.filter(function (f) { return gaps.indexOf(f) < 0; }), total: gaps.length };
  }
  function siteNumbers(site) {
    var sh = recalShift(site), byT = {}, rT = {};
    L.thresholds.forEach(function (t) { byT[String(t)] = counts(site, t); rT[String(t)] = counts(site, t, sh); });
    return { auc: auc(site), mean_pred: meanPred(site), rate: L.sites[site].urgent / L.sites[site].visits, per_day_visits: L.sites[site].visits / L.days,
      by_t: byT, never: counts(site, 2), cal: calibration(site), shift: sh, recal_by_t: rT, recal_cal: calibration(site, sh), recal_mean: meanPred(site, sh) };
  }
  function keyNumbers() {
    var sched = {};
    Object.keys(L.policies).forEach(function (p) { sched[p] = [0, 1, 2, 3, 4].map(function (k) { return schedule(p, k); }); });
    return { sites: { north: siteNumbers("north"), harbour: siteNumbers("harbour") }, scribe: scribeSummary(), schedule: sched,
      claims: { total: L.claims.length, gaps: L.claims.filter(function (c) { return c[2]; }).length } };
  }
  var MODEL = { counts: counts, auc: auc, meanPred: meanPred, calibration: calibration, recalShift: recalShift, schedule: schedule,
    pickSlots: pickSlots, scribeSummary: scribeSummary, scoreScribe: scoreScribe, scoreClaims: scoreClaims, keyNumbers: keyNumbers };
  root.MODEL = MODEL;
  if (typeof document === "undefined") return;

  // ------------------------------------------------------------------ drawing helpers
  var NS = "http://www.w3.org/2000/svg";
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
  function sv(tag, attrs, parent) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
  function txt(parent, x, y, s, anchor, cls) { var t = sv("text", { x: x, y: y, "text-anchor": anchor || "start", "class": cls || "" }, parent); t.textContent = s; return t; }
  function widthOf(host) { return Math.max(300, Math.round(host.getBoundingClientRect().width || 760)); }
  function gb(n, d) { return n.toLocaleString("en-GB", { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function pct(v, d) { return v === null ? "none" : gb(v * 100, d === undefined ? 1 : d) + "%"; }
  var TEAL = "#0F6B6B", SOFT = "#D3EEEC", CORAL = "#FFE1D6", CORALINK = "#9A3412", RED = "#991B1B", REDBG = "#FEF2F2", FAINT = "#BBD8D6", MUTED = "#435F5E", INK = "#0E2A2A";

  function chipRow(label, opts, cur, onPick) {
    var row = el("div", "ahc-row"); row.setAttribute("role", "group"); row.setAttribute("aria-label", label);
    row.appendChild(el("span", "ahc-rlabel", label));
    var btns = opts.map(function (o) {
      var b = el("button", "ahc-chip", o.label); b.type = "button"; b.setAttribute("data-k", o.k);
      b.addEventListener("click", function () { onPick(o.v); set(o.v); });
      row.appendChild(b); return b;
    });
    function set(v) { btns.forEach(function (b, i) { var on = opts[i].v === v; b.classList.toggle("is-on", on); b.setAttribute("aria-pressed", on ? "true" : "false"); }); }
    set(cur); row.set = set; row.btns = btns; return row;
  }
  function metric(box, label, value, unit, over) {
    var m = el("div", "ahc-metric" + (over ? " is-over" : ""));
    m.appendChild(el("span", "ahc-mlabel", label)); m.appendChild(el("span", "ahc-mvalue", value)); m.appendChild(el("span", "ahc-munit", unit));
    box.appendChild(m);
  }
  function legend(host, items) {
    var p = el("p", "ahc-legend");
    items.forEach(function (it) { var s = el("span"); var i = el("i"); i.style.background = it[0]; if (it[2]) i.style.borderColor = it[2]; s.appendChild(i); s.appendChild(document.createTextNode(it[1])); p.appendChild(s); });
    host.appendChild(p);
  }
  function live(host) { var l = el("p", "ahc-live"); l.setAttribute("aria-live", "polite"); host.appendChild(l); return l; }
  function panel(host, title, intro) {
    var p = el("div", "ahc-panel"); p.appendChild(el("h4", "", title)); if (intro) p.appendChild(el("p", "ahc-intro", intro)); host.appendChild(p); return p;
  }
  function questions(host, Q) {
    var p = panel(host, Q.length + " questions", "Answer from the model above. Then check.");
    var sels = Q.map(function (q, i) {
      var r = el("div", "ahc-qrow"), lab = el("label", "ahc-q", (i + 1) + ". " + q[0]), s = el("select", "ahc-select");
      s.id = "ahc-q" + (i + 1); lab.htmlFor = s.id; s.setAttribute("data-k", "q" + (i + 1));
      s.appendChild(el("option", "", "Choose")); s.options[0].value = "";
      q[1].forEach(function (o) { var op = el("option", "", o); op.value = o; s.appendChild(op); });
      r.appendChild(lab); r.appendChild(s); p.appendChild(r); return s;
    });
    var go = el("button", "ahc-chip ahc-go", "Check my answers"); go.type = "button"; go.setAttribute("data-k", "check"); p.appendChild(go);
    var res = live(p);
    go.addEventListener("click", function () {
      var wrong = [];
      sels.forEach(function (s, i) { if (s.value !== Q[i][2]) wrong.push(i + 1); });
      res.textContent = wrong.length ? (Q.length - wrong.length) + " of " + Q.length + " right. Not yet: question" + (wrong.length > 1 ? "s " : " ") + wrong.join(", ") + ". Use the model again." :
        Q.length + " of " + Q.length + " right. Every answer came from the model, not from a guess.";
    });
  }
  function tlabel(t) { return t >= 2 ? "Never alert" : gb(t * 100) + "%"; }

  // two bars on one scale: the alerts (urgent / not urgent) and the urgent cases (caught / missed)
  function alertBars(host, c) {
    var W = widthOf(host), lab = W < 500 ? 92 : 150, H = 118, x0 = lab, x1 = W - 8, max = Math.max(c.alerts, c.pos, 1);
    function w(v) { return (x1 - x0) * v / max; }
    var svg = sv("svg", { viewBox: "0 0 " + W + " " + H, "class": "ahc-svg", role: "img",
      "aria-label": "Alerts in a year: " + c.alerts + ", of which " + c.tp + " urgent. Urgent cases: " + c.pos + ", of which " + c.fn + " missed." });
    txt(svg, 0, 26, W < 500 ? "Alerts" : "Alerts in a year", "start", "ahc-t");
    txt(svg, 0, 42, gb(c.alerts), "start", "ahc-ts");
    sv("rect", { x: x0, y: 12, width: Math.max(w(c.tp), c.tp ? 2 : 0), height: 30, rx: 4, fill: TEAL }, svg);
    sv("rect", { x: x0 + w(c.tp), y: 12, width: Math.max(w(c.fp), c.fp ? 2 : 0), height: 30, rx: 4, fill: CORAL, stroke: CORALINK, "stroke-width": 1 }, svg);
    txt(svg, 0, 84, W < 500 ? "Urgent" : "Urgent cases", "start", "ahc-t");
    txt(svg, 0, 100, gb(c.pos), "start", "ahc-ts");
    sv("rect", { x: x0, y: 70, width: Math.max(w(c.tp), c.tp ? 2 : 0), height: 30, rx: 4, fill: TEAL }, svg);
    sv("rect", { x: x0 + w(c.tp), y: 70, width: Math.max(w(c.fn), c.fn ? 2 : 0), height: 30, rx: 4, fill: REDBG, stroke: RED, "stroke-width": 1.5, "stroke-dasharray": "4 3" }, svg);
    host.appendChild(svg);
    legend(host, [[TEAL, "urgent, alerted"], [CORAL, "alert, not urgent", CORALINK], [REDBG, "urgent, missed", RED]]);
  }

  // ------------------------------------------------------------------ mode: threshold (session 2)
  function mountThreshold(host) {
    var st = { t: 0.05 }, site = "north", S = L.sites[site];
    var p = panel(host, "The urgent-care alert at " + S.name, gb(S.visits) + " walk-in visits in a year, about " + gb(S.visits / L.days) + " a day. " + S.urgent + " of them (" + pct(S.urgent / S.visits) + ") needed urgent hospital care. The alert gives every visit a risk score; it fires when the score reaches the threshold.");
    var opts = L.thresholds.map(function (t) { return { label: tlabel(t), k: "t:" + t, v: t }; }).concat([{ label: "Never alert", k: "t:never", v: 2 }]);
    p.appendChild(chipRow("Alert when risk is at least", opts, st.t, function (v) { st.t = v; update(); }));
    var box = el("div", "ahc-metrics"); p.appendChild(box);
    var bars = el("div", "ahc-chart"); p.appendChild(bars);
    var say = live(p);
    function update() {
      var c = counts(site, st.t);
      box.innerHTML = "";
      metric(box, "Accuracy", pct(c.acc), "share of all visits the alert got right", false);
      metric(box, "Urgent cases caught", c.tp + " of " + c.pos, "sensitivity " + pct(c.sens, 0), c.sens < 0.5);
      metric(box, "Alerts that were urgent", c.alerts ? pct(c.ppv) : "no alerts", "positive predictive value", false);
      metric(box, "Alerts a day", gb(c.per_day, 1), gb(c.alerts) + " in a year", false);
      metric(box, "Alerts checked per urgent case found", c.per_tp ? gb(c.per_tp, 1) : "none found", "the work behind each catch", false);
      bars.innerHTML = ""; alertBars(bars, c);
      say.textContent = "Threshold " + tlabel(st.t) + ": accuracy " + pct(c.acc) + ", " + c.tp + " of " + c.pos + " urgent cases caught, " + c.fn + " missed, " +
        gb(c.alerts) + " alerts, " + (c.alerts ? pct(c.ppv) + " of them urgent." : "none of them urgent.");
    }
    update();
    var n = function (t) { return counts(site, t); }, never = counts(site, 2);
    var beats = L.thresholds.filter(function (t) { return n(t).acc > never.acc + 1e-12; });
    questions(host, [
      ["At the 1% threshold, what is the accuracy?", [pct(n(0.01).acc), pct(n(0.02).acc), pct(n(0.05).acc), pct(never.acc)], pct(n(0.01).acc)],
      ["Which threshold has a higher accuracy than never alerting at all?", ["10%", "20%", "30%", "50%"], beats.map(function (t) { return gb(t * 100) + "%"; }).join(", ")],
      ["At the 1% threshold, what share of the visits that were not urgent stay quiet (specificity)?", [pct(n(0.01).spec), pct(n(0.02).spec), pct(n(0.05).spec), pct(n(0.1).spec)], pct(n(0.01).spec)],
      ["At the 20% threshold, what is the accuracy?", [pct(n(0.05).acc), pct(n(0.1).acc), pct(n(0.2).acc), pct(n(0.5).acc)], pct(n(0.2).acc)]
    ]);
  }

  // ------------------------------------------------------------------ mode: shift (session 3)
  function calChart(host, cal, label) {
    var W = widthOf(host), H = W < 500 ? 230 : 260, m = { t: 14, r: 14, b: 40, l: 50 }, top = 0.7;
    function x(v) { return m.l + (W - m.l - m.r) * v / top; }
    function y(v) { return m.t + (H - m.t - m.b) * (1 - v / top); }
    var svg = sv("svg", { viewBox: "0 0 " + W + " " + H, "class": "ahc-svg", role: "img", "aria-label": label });
    var ax = sv("g", { "class": "ahc-axis" }, svg);
    sv("line", { x1: x(0), x2: x(top), y1: y(0), y2: y(0), stroke: MUTED }, ax);
    sv("line", { x1: x(0), x2: x(0), y1: y(0), y2: y(top), stroke: MUTED }, ax);
    [0, 0.2, 0.4, 0.6].forEach(function (v) {
      txt(ax, x(v), H - m.b + 16, gb(v * 100) + "%", "middle");
      txt(ax, m.l - 6, y(v) + 4, gb(v * 100) + "%", "end");
    });
    txt(ax, (m.l + W - m.r) / 2, H - 6, "risk the alert predicted", "middle");
    var yl = txt(ax, 12, (m.t + H - m.b) / 2, "share that were urgent", "middle"); yl.setAttribute("transform", "rotate(-90 12 " + (m.t + H - m.b) / 2 + ")");
    sv("line", { x1: x(0), y1: y(0), x2: x(top), y2: y(top), stroke: TEAL, "stroke-width": 1.5, "stroke-dasharray": "5 4" }, svg);
    txt(svg, x(0.62), y(0.62) - 8, "perfect", "end", "ahc-ts");
    cal.forEach(function (b) {
      if (b.n < 10) return;
      var r = Math.max(4, Math.min(14, Math.sqrt(b.n) / 3));
      var far = Math.abs(b.obs - b.pred) > Math.max(0.02, 0.25 * b.pred);
      sv("circle", { cx: x(b.pred), cy: y(b.obs), r: r, fill: far ? CORAL : SOFT, stroke: far ? CORALINK : TEAL, "stroke-width": 1.5 }, svg);
    });
    host.appendChild(svg);
    legend(host, [[SOFT, "a group of visits, near the line", TEAL], [CORAL, "far from the line: risk predicted wrongly", CORALINK], [SOFT, "bigger circle, more visits", TEAL]]);
  }
  function mountShift(host) {
    var st = { site: "north", t: 0.05, recal: false };
    var p = panel(host, "The same alert at a second clinic", "The alert was built on visits at Larkspur North. Larkspur Harbour serves an older area, and its nurses record readings differently. Same code, same threshold.");
    var siteRow = chipRow("Clinic", [{ label: "North (where it was built)", k: "site:north", v: "north" }, { label: "Harbour (new site)", k: "site:harbour", v: "harbour" }], st.site, function (v) { st.site = v; if (v === "north") { st.recal = false; recRow.set(false); } update(); });
    p.appendChild(siteRow);
    p.appendChild(chipRow("Alert when risk is at least", [0.02, 0.05, 0.10].map(function (t) { return { label: tlabel(t), k: "t:" + t, v: t }; }), st.t, function (v) { st.t = v; update(); }));
    var recRow = chipRow("Harbour scores", [{ label: "As built", k: "recal:off", v: false }, { label: "Recalibrated for Harbour", k: "recal:on", v: true }], st.recal, function (v) { st.recal = v; if (v && st.site !== "harbour") { st.site = "harbour"; siteRow.set("harbour"); } update(); });
    p.appendChild(recRow);
    var box = el("div", "ahc-metrics"); p.appendChild(box);
    var chart = el("div", "ahc-chart"); p.appendChild(chart);
    var say = live(p);
    function update() {
      var sh = st.recal ? recalShift(st.site) : 0, S = L.sites[st.site], c = counts(st.site, st.t, sh), mp = meanPred(st.site, sh), rate = S.urgent / S.visits;
      box.innerHTML = "";
      metric(box, "AUC (ranking)", gb(auc(st.site), 3), "chance an urgent case scores above a non-urgent one", auc(st.site) < 0.8);
      metric(box, "Average predicted risk", pct(mp), "actual rate here: " + pct(rate), Math.abs(mp - rate) > 0.01);
      metric(box, "Urgent cases caught", c.tp + " of " + c.pos, "sensitivity " + pct(c.sens, 0), c.sens < 0.5);
      metric(box, "Alerts that were urgent", c.alerts ? pct(c.ppv) : "none", gb(c.alerts) + " alerts, " + gb(c.per_day, 1) + " a day", false);
      chart.innerHTML = "";
      calChart(chart, calibration(st.site, sh), "Calibration at " + S.name + (st.recal ? ", recalibrated" : "") + ": predicted risk against the share that were urgent, by group of visits.");
      say.textContent = S.name + (st.recal ? ", recalibrated" : "") + ", threshold " + tlabel(st.t) + ": AUC " + gb(auc(st.site), 3) + ", average predicted risk " + pct(mp) + " against " + pct(rate) +
        " actual, " + c.tp + " of " + c.pos + " urgent cases caught.";
    }
    update();
  }

  // ------------------------------------------------------------------ mode: scribe (session 4, the main exercise)
  function mountScribe(host) {
    var st = { ans: {}, miss: [] };
    var p = panel(host, "Audit the drafted note", "A constructed visit at Larkspur North. On the left, what was said. On the right, the note an AI scribe drafted. Sort every note line, then tick what the note left out that the next clinician needs.");
    var grid = el("div", "ahc-scribe"); p.appendChild(grid);
    var left = el("div", "ahc-tx"); left.appendChild(el("h5", "", "What was said")); grid.appendChild(left);
    var right = el("div", "ahc-nt"); right.appendChild(el("h5", "", "The drafted note")); grid.appendChild(right);
    var boxes = {};
    L.transcript.forEach(function (t) {
      var r = el("label", "ahc-txline"); r.id = "ahc-" + t[0];
      var cb = el("input"); cb.type = "checkbox"; cb.setAttribute("data-k", "miss:" + t[0]);
      cb.addEventListener("change", function () { st.miss = st.miss.filter(function (m) { return m !== t[0]; }); if (cb.checked) st.miss.push(t[0]); });
      boxes[t[0]] = cb;
      var body = el("span", "ahc-txbody"); body.appendChild(el("b", "", t[0] + " " + t[1] + ": ")); body.appendChild(document.createTextNode(t[2]));
      r.appendChild(cb); r.appendChild(body); left.appendChild(r);
    });
    left.appendChild(el("p", "ahc-fnote", "Tick a line if the note should carry it and does not."));
    var sels = {};
    L.note.forEach(function (n) {
      var r = el("div", "ahc-ntline"), lab = el("label", "ahc-ntext", n[0] + "  " + n[1]), s = el("select", "ahc-select");
      s.id = "ahc-sel-" + n[0]; lab.htmlFor = s.id; s.setAttribute("data-k", "line:" + n[0]);
      s.appendChild(el("option", "", "Sort this line")); s.options[0].value = "";
      Object.keys(L.kinds).forEach(function (k) { var o = el("option", "", L.kinds[k]); o.value = k; s.appendChild(o); });
      s.addEventListener("change", function () { st.ans[n[0]] = s.value; });
      sels[n[0]] = s; r.appendChild(lab); r.appendChild(s); right.appendChild(r);
    });
    var go = el("button", "ahc-chip ahc-go", "Check my audit"); go.type = "button"; go.setAttribute("data-k", "check"); p.appendChild(go);
    var res = live(p);
    var rev = el("div", "ahc-plants"); rev.hidden = true; p.appendChild(rev);
    var show = el("button", "ahc-chip", "Show every problem, and why it matters"); show.type = "button"; show.setAttribute("data-k", "reveal"); rev.appendChild(show);
    var list = el("div", "ahc-plist"); list.hidden = true; rev.appendChild(list);
    var box = el("div", "ahc-metrics"); box.hidden = true; rev.appendChild(box);
    go.addEventListener("click", function () {
      var sc = scoreScribe(st.ans, st.miss), sum = scribeSummary();
      res.textContent = sc.right.length + " of " + sum.lines + " note lines sorted right. " + sc.found.length + " of " + sum.omitted + " missing items found." +
        (sc.extra.length ? " Ticked but carried in the note, or not needed there: " + sc.extra.join(", ") + "." : "") +
        (sc.harmFound.length === sum.harm ? " You caught both problems that could harm this patient." : " You missed " + (sum.harm - sc.harmFound.length) + " of the " + sum.harm + " problems that could harm this patient.");
      rev.hidden = false;
      if (!list.hidden) fill();
    });
    show.addEventListener("click", function () { list.hidden = false; box.hidden = false; show.hidden = true; fill(); });
    function fill() {
      var sc = scoreScribe(st.ans, st.miss), sum = scribeSummary();
      list.innerHTML = "";
      L.note.forEach(function (n) {
        if (n[2] === "ok") return;
        var ok = sc.right.indexOf(n[0]) >= 0, d = el("div", "ahc-arow " + (ok ? "is-pass" : "is-fail"));
        d.appendChild(el("span", "ahc-apill", ok ? "Found" : "Missed"));
        d.appendChild(el("span", "ahc-aname", n[0] + ". " + L.kinds[n[2]] + (L.harm.indexOf(n[0]) >= 0 ? ", could harm" : "")));
        d.appendChild(el("span", "ahc-anote", n[4] + (n[3].length ? " Compare " + n[3].join(", ") + "." : "")));
        list.appendChild(d);
      });
      Object.keys(L.omitted).forEach(function (t) {
        var ok = sc.found.indexOf(t) >= 0, d = el("div", "ahc-arow " + (ok ? "is-pass" : "is-fail"));
        d.appendChild(el("span", "ahc-apill", ok ? "Found" : "Missed"));
        d.appendChild(el("span", "ahc-aname", t + ". Left out" + (L.harm.indexOf(t) >= 0 ? ", could harm" : "")));
        d.appendChild(el("span", "ahc-anote", L.omitted[t]));
        list.appendChild(d);
      });
      box.innerHTML = "";
      metric(box, "Note lines", String(sum.lines), sum.by_kind.ok + " match the visit", false);
      metric(box, "Problems in this note", String(sum.total_problems), sum.errors + " wrong lines, " + sum.omitted + " left out", true);
      metric(box, "Could harm the patient", String(sum.harm), "the drug and the allergy", true);
    }
  }

  // ------------------------------------------------------------------ mode: schedule (session 5)
  function slotStrip(host, r) {
    var W = widthOf(host), n = L.booked.length, gap = W < 500 ? 3 : 6, sw = (W - gap * (n - 1)) / n, H = 156, base = 112;
    var svg = sv("svg", { viewBox: "0 0 " + W + " " + H, "class": "ahc-svg", role: "img",
      "aria-label": "Twenty slots. Bar height is the predicted chance the booked patient does not come. Overbooked slots: " + (r.slots.length ? r.slots.join(", ") : "none") + "." });
    txt(svg, 0, 12, "chance of not coming", "start", "ahc-ts");
    L.booked.forEach(function (b, i) {
      var x = i * (sw + gap), h = b[2] * 200, g = b[1];
      sv("rect", { x: x, y: base - h, width: sw, height: h, rx: 3, fill: g === "B" ? CORAL : SOFT, stroke: g === "B" ? CORALINK : TEAL, "stroke-width": 1 }, svg);
      if (r.slots.indexOf(b[0]) >= 0) {
        sv("rect", { x: x + 1, y: base + 6, width: sw - 2, height: 14, rx: 3, fill: INK }, svg);
      }
      if (b[0] === 1) txt(svg, x, base + 38, "slot 1", "start", "ahc-ts");
      else if (b[0] % 5 === 0) txt(svg, x + sw / 2, base + 38, String(b[0]), "middle", "ahc-ts");
    });
    sv("line", { x1: 0, x2: W, y1: base, y2: base, stroke: MUTED }, svg);
    host.appendChild(svg);
    legend(host, [[SOFT, "group A: lives near", TEAL], [CORAL, "group B: two buses", CORALINK], [INK, "a second patient booked into the slot"]]);
  }
  function mountSchedule(host) {
    var st = { policy: "riskiest", k: 4 };
    var p = panel(host, "One clinic day at Larkspur Harbour", "Twenty 15-minute slots. A model predicts each booked patient's chance of not coming. The clinic can book up to four patients from the waiting list into slots that already have someone. If both people come, one of them waits a slot.");
    p.appendChild(chipRow("Extra patients booked", [0, 1, 2, 3, 4].map(function (k) { return { label: String(k), k: "k:" + k, v: k }; }), st.k, function (v) { st.k = v; update(); }));
    p.appendChild(chipRow("Into which slots", Object.keys(L.policies).map(function (q) { return { label: L.policies[q], k: "policy:" + q, v: q }; }), st.policy, function (v) { st.policy = v; update(); }));
    var strip = el("div", "ahc-chart"); p.appendChild(strip);
    var box = el("div", "ahc-metrics"); p.appendChild(box);
    var say = live(p);
    function update() {
      var r = schedule(st.policy, st.k), r0 = schedule(st.policy, 0);
      strip.innerHTML = ""; slotStrip(strip, r);
      box.innerHTML = "";
      metric(box, "Patients seen", gb(r.seen, 1), "expected; " + gb(r0.seen, 1) + " with no extra bookings", false);
      metric(box, "Empty slots", gb(r.empty, 1), "expected, when nobody comes", false);
      metric(box, "Group A: chance of waiting a slot", pct(r.pwait_A), "for a patient who comes", false);
      metric(box, "Group B: chance of waiting a slot", pct(r.pwait_B), "for a patient who comes", r.pwait_B > 2 * r.pwait_A + 0.01);
      say.textContent = st.k + " extra, " + L.policies[st.policy].toLowerCase() + (r.slots.length ? " (slots " + r.slots.join(", ") + ")" : "") + ": " + gb(r.seen, 1) + " seen, " +
        gb(r.empty, 1) + " empty slots, chance of waiting a slot " + pct(r.pwait_A) + " in group A and " + pct(r.pwait_B) + " in group B.";
    }
    update();
  }

  // ------------------------------------------------------------------ mode: review (session 6)
  function mountReview(host) {
    var flags = [];
    var p = panel(host, "Review the vendor's pitch", "Twelve claims from a constructed vendor selling an urgent-care alert to Larkspur. Flag every claim that should stop the go-live until it is answered. Some claims are fine.");
    var listBox = el("div", "ahc-claims"); p.appendChild(listBox);
    L.claims.forEach(function (c) {
      var b = el("button", "ahc-claim"); b.type = "button"; b.setAttribute("data-k", "flag:" + c[0]); b.setAttribute("aria-pressed", "false");
      b.appendChild(el("span", "ahc-cid", c[0])); b.appendChild(el("span", "ahc-ctext", c[1])); var tag = el("span", "ahc-flagtag", "Flag"); b.appendChild(tag);
      b.addEventListener("click", function () {
        var on = flags.indexOf(c[0]) < 0;
        flags = on ? flags.concat([c[0]]) : flags.filter(function (f) { return f !== c[0]; });
        b.classList.toggle("is-on", on); b.setAttribute("aria-pressed", on ? "true" : "false"); tag.textContent = on ? "Flagged" : "Flag";
      });
      listBox.appendChild(b);
    });
    var go = el("button", "ahc-chip ahc-go", "Check my review"); go.type = "button"; go.setAttribute("data-k", "check"); p.appendChild(go);
    var res = live(p);
    var rev = el("div", "ahc-plants"); rev.hidden = true; p.appendChild(rev);
    var show = el("button", "ahc-chip", "Show all six, and the question to ask"); show.type = "button"; show.setAttribute("data-k", "reveal"); rev.appendChild(show);
    var list = el("div", "ahc-plist"); list.hidden = true; rev.appendChild(list);
    go.addEventListener("click", function () {
      var sc = scoreClaims(flags);
      res.textContent = "Found " + sc.found.length + " of " + sc.total + "." + (sc.extra.length ? " Flagged but fine as written: " + sc.extra.join(", ") + "." : "") +
        (sc.found.length === sc.total ? " All six." : " Keep reading: for each claim, ask what evidence would make it true here.");
      rev.hidden = false; if (!list.hidden) fill();
    });
    show.addEventListener("click", function () { list.hidden = false; show.hidden = true; fill(); });
    function fill() {
      list.innerHTML = "";
      L.claims.filter(function (c) { return c[2]; }).forEach(function (c) {
        var ok = flags.indexOf(c[0]) >= 0, d = el("div", "ahc-arow " + (ok ? "is-pass" : "is-fail"));
        d.appendChild(el("span", "ahc-apill", ok ? "Found" : "Missed"));
        d.appendChild(el("span", "ahc-aname", c[0] + ". " + c[1]));
        d.appendChild(el("span", "ahc-anote", c[3]));
        list.appendChild(d);
      });
    }
  }

  // ------------------------------------------------------------------ mount
  function mount() {
    var host = document.getElementById("ahc-bench"); if (!host) return;
    var mode = host.getAttribute("data-mode") || "scribe";
    if (mode === "threshold") mountThreshold(host);
    else if (mode === "shift") mountShift(host);
    else if (mode === "schedule") mountSchedule(host);
    else if (mode === "review") mountReview(host);
    else mountScribe(host);
    host.appendChild(el("p", "ahc-attr", "Larkspur Clinic, its patients and its vendor are constructed for teaching. Every number here is computed in your browser from the constructed visits; a separate Python program gives the same results. Nothing here is medical advice."));
  }
  var lastW = 0;
  function start() {
    var host = document.getElementById("ahc-bench"); if (!host) return;
    lastW = host.getBoundingClientRect().width; mount();
    root.addEventListener("resize", function () {
      var w = host.getBoundingClientRect().width;
      if (Math.abs(w - lastW) > 60) { lastW = w; host.innerHTML = ""; mount(); }
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})(typeof window !== "undefined" ? window : globalThis);
