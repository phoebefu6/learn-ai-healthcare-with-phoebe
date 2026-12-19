# Official course map - learn-ai-healthcare-with-phoebe

Internal. The ONE source of every number and quote on the pages. Numbers in sections 3-8 are generated from `materials/larkspur.py` (do not edit them by hand; rerun the generator). Quotes only from `materials/sources-raw.md`, section 9.

## 1. Shape

Six sessions, 45 minutes each, applied-AI shelf (aiap), level 2. Audience: clinic and hospital operations leads, the analysts and data scientists who work with them, and clinicians handed an AI tool. No code.

| # | File | Session | Exercise mode |
|---|---|---|---|
| 1 | a1-where-ai-helps-in-a-clinic.html | Where AI helps in a clinic, and where it must not decide | none |
| 2 | a2-triage-alerts-and-the-base-rate.html | Triage alerts and the base rate | threshold |
| 3 | a3-when-the-model-moves.html | When the model moves to a new clinic | shift |
| 4 | a4-documentation-and-ai-scribes.html | Documentation and AI scribes (main exercise) | scribe |
| 5 | a5-scheduling-and-no-shows.html | Scheduling and no-shows | schedule |
| 6 | a6-safety-privacy-and-go-live.html | Safety, privacy and the go-live review | review |

Every page says: Larkspur is constructed; the course teaches how to judge AI tools, not how to diagnose or treat; nothing is medical advice.

## 2. Seams (link once, do not reteach)

- Model Evaluation https://phoebefu6.github.io/learn-model-evaluation-with-phoebe/ : metric families, ROC and PR curves in depth (sessions 2, 3).
- AI Governance & the EU AI Act https://phoebefu6.github.io/learn-ai-governance-with-phoebe/ : risk tiers and obligations in depth (session 6).
- Privacy Engineering https://phoebefu6.github.io/learn-privacy-engineering-with-phoebe/ : anonymisation, k-anonymity, differential privacy (session 6).
- PDPA + DNC https://phoebefu6.github.io/learn-pdpa-dnc-with-phoebe/ : consent and the ten obligations (session 6).
- AI Observability https://phoebefu6.github.io/learn-ai-observability-with-phoebe/ : monitoring in production (sessions 3, 6).
- Causal Inference https://phoebefu6.github.io/learn-causal-inference-with-phoebe/ : whether an alert caused better outcomes (session 1 or 2, optional).

Not covered: diagnosis or treatment of any condition; image models (radiology, pathology) beyond one mention; building models; billing and claims; drug discovery; country-by-country law beyond the named guidance.

## 3. The case: Larkspur Clinic (constructed)

A constructed network of walk-in primary-care clinics. Two sites:

- **Larkspur North**: 6,000 walk-in visits in a year (250 clinic days, about 24 a day); **120** needed urgent same-day hospital care (2.0%).
- **Larkspur Harbour**: 3,000 walk-in visits in a year (250 clinic days, about 12 a day); **180** needed urgent same-day hospital care (6.0%).

The urgent-care alert was built at North. It gives each visit a risk score (0-100%) and fires when the score is at or above a threshold. Harbour serves an older area and its nurses record readings differently (constructed reasons for the shift).

## 4. The alert at North (session 2)

AUC 0.905. Average predicted risk 2.05% against an actual rate of 2.0%.

| Threshold | Alerts a year | a day | Urgent caught (of 120) | Missed | Sensitivity | Specificity | Alerts that were urgent (PPV) | Accuracy | Alerts per urgent case found |
|---|---|---|---|---|---|---|---|---|---|
| 1% | 2,203 | 8.8 | 112 | 8 | 93% | 64.4% | 5.1% | 65.0% | 19.7 |
| 2% | 1,367 | 5.5 | 101 | 19 | 84% | 78.5% | 7.4% | 78.6% | 13.5 |
| 5% | 567 | 2.3 | 83 | 37 | 69% | 91.8% | 14.6% | 91.3% | 6.8 |
| 10% | 243 | 1.0 | 56 | 64 | 47% | 96.8% | 23.0% | 95.8% | 4.3 |
| 20% | 80 | 0.3 | 33 | 87 | 28% | 99.2% | 41.2% | 97.8% | 2.4 |
| 30% | 32 | 0.1 | 16 | 104 | 13% | 99.7% | 50.0% | 98.0% | 2.0 |
| 50% | 13 | 0.1 | 9 | 111 | 8% | 99.9% | 69.2% | 98.1% | 1.4 |
| never alert | 0 | 0 | 0 | 120 | 0% | 100.0% | none | 98.0% | none |

Teaching lines:
- **Never alert** scores 98.0% accuracy and misses all 120 urgent cases. Accuracy rewards the rare condition being rare.
- At **5%**: 83 of 120 caught (69%), specificity 91.8%, yet only 14.6% of alerts are urgent: about **1 in 7**. 567 alerts a year, 2.3 a day; 6.8 alerts checked per urgent case found.
- The lowest threshold with at most 1 alert a day is **10%** (243 a year, 1.0 a day): it misses **64** of 120.
- Exercise answers (threshold mode questions; none of these appear in the page text): accuracy at 1% 65.0%; only 50% beats never alerting on accuracy (98.1% against 98.0%; 30% ties at 98.0%); specificity at 1% 64.4%; accuracy at 20% 97.8%.

## 5. The alert moves to Harbour (session 3)

| | North | Harbour |
|---|---|---|
| AUC | 0.905 | 0.757 |
| Actual urgent rate | 2.0% | 6.0% |
| Average predicted risk | 2.05% | 2.17% |
| At 2%: caught | 101 of 120 (84%) | 105 of 180 (58%) |
| At 2%: alerts, PPV | 1,367 (5.5/day), 7.4% | 705 (2.8/day), 14.9% |
| At 5%: caught | 83 of 120 (69%) | 67 of 180 (37%) |
| At 5%: alerts, PPV | 567 (2.3/day), 14.6% | 294 (1.2/day), 22.8% |
| At 10%: caught | 56 of 120 (47%) | 36 of 180 (20%) |
| At 10%: alerts, PPV | 243 (1.0/day), 23.0% | 130 (0.5/day), 27.7% |

Harbour calibration, as built (risk group: visits, average predicted, share urgent):

- 0-1%: 1829 visits, predicted 0.3%, actual 2.6%
- 1-2%: 466 visits, predicted 1.4%, actual 5.8%
- 2-5%: 411 visits, predicted 3.1%, actual 9.2%
- 5-10%: 164 visits, predicted 7.0%, actual 18.9%
- 10-20%: 78 visits, predicted 13.9%, actual 24.4%
- 20-40%: 40 visits, predicted 26.4%, actual 25.0%
- 40-100%: 12 visits, predicted 54.0%, actual 58.3%

North calibration, for comparison:

- 0-1%: 3797 visits, predicted 0.3%, actual 0.2%
- 1-2%: 836 visits, predicted 1.4%, actual 1.3%
- 2-5%: 800 visits, predicted 3.1%, actual 2.2%
- 5-10%: 324 visits, predicted 7.0%, actual 8.3%
- 10-20%: 163 visits, predicted 14.2%, actual 14.1%
- 20-40%: 61 visits, predicted 26.4%, actual 34.4%
- 40-100%: 19 visits, predicted 59.8%, actual 63.2%

**Recalibration for Harbour** (intercept only: every score moved by 1.259 on the log-odds scale, so average predicted risk = 6.00%, the actual rate). AUC does not change (0.757): recalibration fixes the level of the scores, not their ranking.

- Recalibrated, at 2%: 1,574 alerts (6.3/day), caught 151 of 180 (84%), PPV 9.6%
- Recalibrated, at 5%: 894 alerts (3.6/day), caught 118 of 180 (66%), PPV 13.2%
- Recalibrated, at 10%: 482 alerts (1.9/day), caught 84 of 180 (47%), PPV 17.4%

Recalibrated Harbour calibration:

- 0-1%: 920 visits, predicted 0.5%, actual 1.6%
- 1-2%: 506 visits, predicted 1.4%, actual 2.8%
- 2-5%: 680 visits, predicted 3.2%, actual 4.9%
- 5-10%: 412 visits, predicted 7.1%, actual 8.3%
- 10-20%: 261 visits, predicted 13.8%, actual 12.6%
- 20-40%: 147 visits, predicted 27.4%, actual 19.7%
- 40-100%: 74 visits, predicted 55.5%, actual 29.7%

## 6. The scribe audit (session 4, main exercise)

A constructed visit: 14 spoken lines (clinician, patient, daughter); a drafted note of 9 lines.
- 5 lines match the visit; 4 are wrong: 2 said differently (n2 chest tightness became "denies chest pain"; n8 doxycycline became amoxicillin), 1 said by someone else (n3, the daughter), 1 not said at all (n7, an oxygen level nobody measured).
- 2 left out: t9 the penicillin allergy; t14 the standing blood pressure check.
- **6 problems** in total; **2 could harm this patient**: n8 (amoxicillin is a penicillin) and t9 (the allergy is missing).
- Labels used in the exercise: Matches the visit, Not said at all, Said differently, Said by someone else.

## 7. Scheduling at Harbour (session 5)

One constructed clinic day: 20 slots of 15 minutes. Group A lives near (12 patients, predicted chance of not coming 5-14%); group B relies on two buses (8 patients, 22-40%). Waiting list of 4: W1 A 10%, W2 B 30%, W3 A 8%, W4 B 26%, booked in that order into the chosen slots by time. If both people in a slot come, one waits one slot; each is equally likely to be the one. "Chance of waiting a slot" = expected wait / 15 minutes, for a patient who comes.

| Policy | Extra | Slots | Seen | Empty slots | Both came | Chance of waiting, A | Chance of waiting, B |
|---|---|---|---|---|---|---|---|
| Riskiest slots | 0 | - | 16.4 | 3.6 | 0.0 | 0.0% | 0.0% |
| Riskiest slots | 1 | 10 | 17.3 | 3.3 | 0.5 | 2.3% | 4.9% |
| Riskiest slots | 2 | 10, 20 | 18.0 | 3.0 | 1.0 | 2.3% | 11.4% |
| Riskiest slots | 3 | 5, 10, 20 | 18.9 | 2.7 | 1.6 | 4.5% | 16.0% |
| Riskiest slots | 4 | 5, 10, 15, 20 | 19.6 | 2.4 | 2.1 | 4.7% | 21.3% |
| Spread through the day | 0 | - | 16.4 | 3.6 | 0.0 | 0.0% | 0.0% |
| Spread through the day | 1 | 3 | 17.3 | 3.5 | 0.8 | 6.9% | 0.0% |
| Spread through the day | 2 | 3, 8 | 18.0 | 3.4 | 1.3 | 6.9% | 8.6% |
| Spread through the day | 3 | 3, 8, 13 | 18.9 | 3.1 | 2.0 | 9.0% | 13.9% |
| Spread through the day | 4 | 3, 8, 13, 18 | 19.6 | 2.9 | 2.6 | 9.0% | 20.8% |
| Riskiest, taking turns by group | 0 | - | 16.4 | 3.6 | 0.0 | 0.0% | 0.0% |
| Riskiest, taking turns by group | 1 | 10 | 17.3 | 3.3 | 0.5 | 2.3% | 4.9% |
| Riskiest, taking turns by group | 2 | 10, 12 | 18.0 | 3.2 | 1.1 | 4.8% | 9.2% |
| Riskiest, taking turns by group | 3 | 10, 12, 20 | 18.9 | 2.8 | 1.7 | 6.7% | 13.8% |
| Riskiest, taking turns by group | 4 | 10, 12, 19, 20 | 19.6 | 2.8 | 2.4 | 10.8% | 14.9% |

Teaching lines: with 4 extra, every policy sees the same 19.6 patients (the extra patients come either way). Riskiest slots leaves the fewest empty slots (2.4, against 2.9 spread and 2.8 balanced) and puts all four extra bookings on group B: chance of waiting 21.3% for B against 4.7% for A. Taking turns by group: 14.9% against 10.8%, at 0.33 more empty slots a day.

## 8. The vendor pitch (session 6)

12 claims from a constructed vendor (no product name); 6 should stop the go-live until answered:

- c1 GAP: AUC of 0.91, measured on our own development data. -> Only the builder's own data. Ask for results from clinics that had no part in building it (session 3).
- c2 fine: Tested at two outside clinics, with results shown by age group and by sex.
- c3 fine: At the recommended threshold, 22 of every 100 alerts at those clinics were urgent cases.
- c4 GAP: Will cut missed urgent cases by 40%, based on our modelling. -> A modelled benefit, not a measured one. Ask what happened to patients in a real clinic (sessions 1 and 2).
- c5 GAP: The model retrains itself every month on your clinic's data. -> A model that changes itself needs a written plan for what may change and how each change is tested before use (session 6).
- c6 fine: A clinician can dismiss any alert, and every dismissal is logged with a reason.
- c7 GAP: Suitable for every patient, including children. -> The written intended use (claim c8) says adults. Nothing shows it was tested on children (session 1).
- c8 fine: Registered as a medical device, with its intended use written down: adults at walk-in visits.
- c9 GAP: No setup needed: switch it on and it works as it did at our partner sites. -> A new site has different patients and different recording habits. Ask for a local check of alerts and calibration before go-live (session 3).
- c10 fine: We send you a monthly report of alerts, dismissals and confirmed urgent cases.
- c11 GAP: Free text from the visit note is sent to a partner's language model to write the reason for each alert. -> Patient data leaves the clinic for a third party. Ask who processes it, where, for how long, and on what legal basis (session 6).
- c12 fine: Each alert shows the three readings that raised the score most.

## 9. Sources and contested points

All read 19 December 2026; word-for-word quotes and denominators in `sources-raw.md` (S-numbers). Use only VERIFIED items.

| Session | Sources |
|---|---|
| 1 | WHO 2021 six principles and "humans should remain in control" (S19); Singapore AIHGle 2.0, March 2026: oversight "mandatory" for clinical use, no deploying AI that decides "independently" (S25); FDA/HC/MHRA GMLP 2021, principle 7, the Human-AI team (S21); Obermeyer 2019, cost as a proxy for need, abstract only (S5); DECIDE-AI 2022, "few have yet demonstrated real benefit" (S29) |
| 2 | Wong 2021, the Epic Sepsis Model at Michigan Medicine: AUC 0.63 vs Epic's 0.76-0.83; 1709 of 2552 sepsis missed (67%); alerts for 6971 of 38 455 (18%); PPV 12% (S1); Bennett 2019 vendor-side (S1b); Kamran 2024 (S1c); Adams 2022 TREWS (S1d); van der Sijs 2006 overrides 49-96% (S2); Poly 2020 (S3); Gigerenzer and Edwards 2003, natural frequencies (S4) |
| 3 | Finlayson 2021 NEJM, dataset shift; Michigan switched the sepsis model off in April 2020 (S7); Zech 2018 pneumonia model across hospitals (S8); Van Calster 2019 calibration (S9); GMLP principle 3 representative data (S21); HSA GL-04-R4 Dec 2025, real-world monitoring (S26) |
| 4 | Koenecke 2024 Careless Whisper: roughly 1% hallucinated, 38% of those harmful; Whisper is general speech-to-text, not a clinical scribe (S10); Kaiser 2024 and 2025 release, "nearly 16,000 hours" (S11, S12); Lukac 2025 UCLA RCT: Nabla -9.5%, DAX no significant change (S13); Afshar 2025 UW RCT: -0.36 hours a day (S14); Chowdhury 2026 (S15); Olson 2025 (S16, vendor-affiliated, no control); Martini 2026 (S17); Ke 2026 scoping review: 52 studies, 4 RCTs, omissions prominent (S18); WHO 2024 LMM guidance, "hallucinate" (S20) |
| 5 | Samorani 2022: about 30% longer waits for Black patients; race-aware objective (S6); Samorani and Blount 2020 (S6a); US 45 CFR 92.210 (S6b); Obermeyer 2019 (S5) |
| 6 | WHO 2021 (S19); GMLP 2021 (S21); FDA PCCP guidance, Dec 2024, reissued Aug 2025: three parts (S22); Singapore AIHGle 2.0 (S25); HSA GL-04-R4 (S26); EU AI Act Art 6(1), Annex I, Art 14 human oversight, and Regulation (EU) 2026/1744 moving Annex I high-risk dates to 2 August 2028 (S27); TRIPOD+AI 2024 (S28) |

Do NOT cite: the FDA AI-enabled device list (S24, read only through an extraction tool, wording unconfirmed), the FDA transparency principles wording (S23, unconfirmed), Obermeyer full-text numbers, Epic's press response, Vyas 2020 text, the 2021 AIHGle and HSA Revision 2 (superseded).

Contested (show both sides, never settle; detail in sources-raw.md "Contested"):
1. Do AI scribes save meaningful time? Large totals (Kaiser) vs minutes per note in trials (UCLA, UW, Duke, Mayo); burnout signals more consistent than time.
2. Do clinical alerts help, given alert fatigue? Overrides 49-96% and the Epic numbers vs TREWS associated with lower mortality (observational).
3. Vendor vs external validation of sepsis models, partly about definitions (when sepsis starts; predictions after treatment began).
4. Should models or schedulers use race or group variables? Samorani's race-aware objective vs fixing the label (Obermeyer) vs arguments against race correction (Vyas, title only); US rule 92.210 (quote only its two verified sentences: no discrimination through patient care decision support tools; reasonable efforts to mitigate the risk).
5. How much human oversight; is explainability required? Singapore, EU Art 14, GMLP; evidence that humans catch errors is thin.
6. When EU high-risk rules apply to medical AI: 2 August 2027 in the 2024 text, moved to 2 August 2028 by Regulation (EU) 2026/1744.


## 10. Added from the session writers (computed with larkspur.py)

- North at 5%: 484 alerts for visits that were not urgent (567 - 83); 5,880 non-urgent visits; 9.5% of visits alerted (567 / 6,000).
- Harbour at 5%: 113 of 180 urgent cases missed. Harbour average predicted risk is about a third of the real rate (2.17 / 6.0 = 0.36).
- Recalibration on five example visits (shift 1.2587 on the log-odds scale): 0.3% to 1.0%, 0.8% to 2.8%, 2% to 6.7%, 5% to 15.6%, 12% to 32.4%.
- Wong 2021: number needed to evaluate 8 (Table 2); sepsis in 7% of stays (Wong) against 18% (Bennett).
- Clinic day: the four riskiest slots are 10 (40%), 20 (38%), 5 (36%), 15 (33%), all group B, starting at 11:15, 13:45, 10:00 and 12:30. Empty slots with no extra bookings: group A 1.11, group B 2.51. Taking turns costs 0.33 more empty slots a day than riskiest slots (2.761 - 2.431). Wait ratio B to A: 4.5 (riskiest), 1.38 (taking turns).
