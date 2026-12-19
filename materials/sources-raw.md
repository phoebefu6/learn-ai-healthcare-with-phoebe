# AI in Healthcare - raw source notes

Compiled 19 December 2026 for the six-session course. Every quote below was copied from the text of the original (publisher page, journal abstract as deposited by the publisher, regulator PDF or official journal) that was opened on 19 December 2026, unless the line says NOT VERIFIED.

House rules for this file:
- Quotes are word for word. The only change: en dashes and em dashes in the originals are written here as plain hyphens (house style), and the symbol for "greater than or equal" is kept where printed.
- "Abstract" means the publisher's abstract as indexed in PubMed (efetch) or deposited with Crossref; full text means the article body (PMC, publisher site or the official PDF).
- NOT VERIFIED = could not open the original. Nothing from those items is quoted.
- Numbers are given with their denominators exactly as stated.

---

## Session 2 - Triage alerts and the base rate

### S1. Wong et al. 2021 - Epic Sepsis Model external validation

- Citation: Wong A, Otles E, Donnelly JP, Krumm A, McCullough J, DeTroyer-Cooley O, Pestrue J, Phillips M, Konye J, Penoza C, Ghous M, Singh K. External Validation of a Widely Implemented Proprietary Sepsis Prediction Model in Hospitalized Patients. JAMA Internal Medicine. 2021;181(8):1065-1070. doi:10.1001/jamainternmed.2021.2626. Erratum: JAMA Intern Med. 2021;181(8):1144.
- Date published: online 21 June 2021; issue 1 August 2021.
- URL: https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2781307 (read via full text at https://pmc.ncbi.nlm.nih.gov/articles/PMC8218233/ ; publisher page not opened).
- Read 19 December 2026 (PMC full text).
- Quotes:
  1. Abstract, Results: "The ESM had a hospitalization-level area under the receiver operating characteristic curve of 0.63 (95% CI, 0.62-0.64)."
  2. Abstract, Results: "The ESM also did not identify 1709 patients with sepsis (67%) despite generating alerts for an ESM score of 6 or higher for 6971 of all 38 455 hospitalized patients (18%), thus creating a large burden of alert fatigue."
  3. Discussion: "Our observed hospitalization-level model performance (AUC, 0.63) was substantially worse than that reported by Epic Systems (AUC, 0.76-0.83) in internal documentation (shared with permission)"
  4. Results, ESM Performance: "At our selected score threshold of 6, the ESM had a hospitalization-level sensitivity of 33%, specificity of 83%, positive predictive value of 12%, and negative predictive value of 95%"
  5. Abstract, Conclusions: "The widespread adoption of the ESM despite its poor performance raises fundamental concerns about sepsis management on a national level."
- Key numbers:
  - Cohort: 27 697 patients, 38 455 hospitalizations, Michigan Medicine, 6 Dec 2018 to 20 Oct 2019.
  - Sepsis in 2552 hospitalizations (7%).
  - AUC 0.63 (95% CI 0.62-0.64) at hospitalization level; 0.72 to 0.76 at 24h/12h/8h/4h horizons (authors call the horizon AUCs "misleading").
  - Missed: 1709 of 2552 sepsis patients (67%).
  - Alerted (score 6 or higher): 6971 of 38 455 hospitalized patients (18%).
  - Added value: ESM flagged 183 of 2552 (7%) sepsis patients who did not get timely antibiotics.
  - PPV 12% at threshold 6; number needed to evaluate 8 (hospitalization level) and 109 (4-hour horizon) (Table 2).
  - Vendor figure: Epic internal documentation AUC 0.76-0.83; Epic-coauthored conference paper AUC 0.73.
  - Threshold 6 is "within the recommended score range (5-8) suggested by its developer" (Methods).
  - Sensitivity analysis: AUC rises to 0.80 (95% CI 0.79-0.81) when scores up to 3 hours after sepsis onset are included.

### S1a. Epic's published response (contested side)

- Epic's own statement to press (June 2021): NOT VERIFIED. Press reports (Healthcare IT News, Fierce Healthcare) and the Michigan Medicine news release were blocked to automated reading; Epic newsroom statement not found. Do not quote Epic until a human opens one of these. Search summaries say Epic objected that the study did not account for local tuning and that threshold 6 suits a "cast a wide net" use; treat as unverified.

### S1b. Bennett et al. 2018/2019 - Epic-coauthored evaluation (the vendor-side number Wong cites)

- Citation: Bennett TD, Russell S, King J, Schilling L, Voong C, Rogers N, Adrian B, Bruce N, Ghosh D. Accuracy of the Epic Sepsis Prediction Model in a Regional Health System. Presented at AMIA Symposium 2018. arXiv:1902.07276. Author affiliation list includes "Epic Corporation, Verona, WI" (N Bruce).
- Date published: arXiv 19 February 2019 (presented AMIA 2018).
- URL: https://arxiv.org/abs/1902.07276 (PDF https://arxiv.org/pdf/1902.07276)
- Read 19 December 2026.
- Quotes:
  1. Results, p1-2: "Using a threshold value of 5 for both scores (Figure 1b), the ESPM predicted sepsis better than the EWS: positive predictive value of 0.44 versus 0.33, recall of 0.66 versus 0.61"
  2. Results, p2: "However, the ESPM identified patients after some may have already come to the attention of UCHealth's existing sepsis detection program"
  3. Discussion, p2: "The ESPM predicts sepsis moderately accurately in a five-hospital regional health system."
- Key numbers: 7,427 patients, 8,206 hospitalizations, 5 hospitals, June-October 2017; sepsis in 1,507/8,206 (18%) of hospitalizations; AUC 0.73 (ESPM) vs 0.62 (EWS); threshold 5 reached a median of 7 hours after the first lactate was drawn.
- Teaching note: sepsis prevalence here (18%, ICD-code outcome) is far higher than in Wong (7%), so PPV 0.44 vs 0.12 is partly a base-rate effect.

### S1c. Kamran et al. 2024 - same model, predictions before treatment only

- Citation: Kamran F, Tjandra D, Heiler A, Virzi J, Singh K, King JE, Valley TS, Wiens J. Evaluation of Sepsis Prediction Models before Onset of Treatment. NEJM AI. 2024;1(3):AIoa2300032. doi:10.1056/AIoa2300032.
- Date published: online 7 February 2024.
- URL: https://ai.nejm.org/doi/full/10.1056/AIoa2300032 (abstract read via PubMed PMID 42932739; publisher page not opened).
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract, Results: "ESM achieved an AUROC of 0.62 (95% confidence interval [CI], 0.61 to 0.63) when including predictions before sepsis criteria were met and in some cases, after clinical recognition."
  2. Abstract, Results: "When excluding predictions after clinical recognition, the AUROC dropped to 0.47 (95% CI, 0.46 to 0.48)."
  3. Abstract, Background: "Predictions occurring after sepsis is clinically recognized (i.e., after treatment begins) may be of limited utility."
- Key numbers: 77,582 hospitalizations (Michigan, 2018-2020); sepsis in 3766 (4.9%); AUROC 0.62 overall, 0.47 when restricted to before clinical recognition.

### S1d. Adams et al. 2022 - TREWS, an alert that was associated with lower mortality (the "alerts can help" side)

- Citation: Adams R, Henry KE, Sridharan A, et al. (Saria S senior author). Prospective, multi-site study of patient outcomes after implementation of the TREWS machine learning-based early warning system for sepsis. Nature Medicine. 2022;28(7):1455-1460. doi:10.1038/s41591-022-01894-0.
- Date published: online 21 July 2022.
- URL: https://www.nature.com/articles/s41591-022-01894-0 (abstract read via PubMed PMID 35864252).
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "During the study, 590,736 patients were monitored by TREWS across five hospitals."
  2. Abstract: "patients in this group whose alert was confirmed by a provider within 3 h of the alert had a reduced in-hospital mortality rate (3.3%, confidence interval (CI) 1.7, 5.1%, adjusted absolute reduction"
- Key numbers: 590,736 monitored; analysis on 6,877 sepsis patients flagged before antibiotics; adjusted absolute mortality reduction 3.3% (CI 1.7-5.1), adjusted relative reduction 18.7% (CI 9.4-27.0) when alert confirmed within 3 h vs not; 4.5% absolute (CI 0.8-8.3) among those also flagged high risk.
- Caveats for teaching: observational comparison of confirmed vs not-confirmed alerts, not a randomized trial; senior author lists Bayesian Health (the TREWS commercializer) as an affiliation.

### S2. van der Sijs et al. 2006 - override rates of drug safety alerts

- Citation: van der Sijs H, Aarts J, Vulto A, Berg M. Overriding of drug safety alerts in computerized physician order entry. Journal of the American Medical Informatics Association. 2006;13(2):138-147. doi:10.1197/jamia.M1809.
- Date published: Epub 15 December 2005; issue March-April 2006.
- URL: https://academic.oup.com/jamia/article/13/2/138/732045 (abstract read via PubMed PMID 16357358; PMC full text blocked by a browser check).
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "In total, 17 papers met the inclusion criteria. Drug safety alerts are overridden by clinicians in 49% to 96% of cases."
  2. Abstract: "Alert overriding may often be justified and adverse drug events due to overridden alerts are not always preventable."
  3. Abstract: "The alerting system may contain error-producing conditions like low specificity, low sensitivity, unclear information content, unnecessary workflow disruptions, and unsafe and inefficient handling."
- Key numbers: 17 papers reviewed; override range 49% to 96% of alerts.

### S3. Poly et al. 2020 - later systematic review of override appropriateness

- Citation: Poly TN, Islam MM, Yang HC, Li YJ. Appropriateness of Overridden Alerts in Computerized Physician Order Entry: Systematic Review. JMIR Medical Informatics. 2020;8(7):e15653. doi:10.2196/15653.
- Date published: 20 July 2020.
- URL: https://medinform.jmir.org/2020/7/e15653 (abstract read via PubMed PMID 32706721).
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract, Results: "We included 23 articles in our systematic review. The range of average override alerts was 46.2%-96.2%."
  2. Abstract, Results: "An average of 29.4%-100% of the overrides alerts were classified as appropriate"
  3. Abstract, Results: "The most common reasons given for the override were "will monitor" and "patients have tolerated before.""
- Key numbers: 23 studies, searched 1 Jan 2000 to 31 Mar 2019; override 46.2%-96.2%; appropriate overrides by type: drug-allergy 63.4%-100%, drug-drug 0%-95%, dose 43.9%-88.8%, geriatric 14.3%-57%, renal 27%-87.5%.

### S4. Gigerenzer and Edwards 2003 - base rate and positive predictive value in plain numbers

- Citation: Gigerenzer G, Edwards A. Simple tools for understanding risks: from innumeracy to insight. BMJ. 2003;327(7417):741-744. doi:10.1136/bmj.327.7417.741.
- Date published: 27 September 2003.
- URL: https://www.bmj.com/content/327/7417/741 (BMJ site blocked by a browser check; read the published BMJ PDF hosted by the first author's institute: https://library.mpib-berlin.mpg.de/ft/gg/GG_Simple_2003.pdf).
- Read 19 December 2026.
- Quotes:
  1. Box, p2: "Eight out of every 1000 women have breast cancer. Of these eight women with breast cancer seven will have a positive result on mammography."
  2. Box, p2: "Of the 992 women who do not have breast cancer some 70 will still have a positive mammogram."
  3. Text, p2: "Only seven of the 77 women who test positive actually have breast cancer, which is one in 11 (9%)."
  4. Text, p2: "Many doctors have trouble distinguishing between the sensitivity, the specificity, and the positive predictive value of test- three conditional probabilities."
- Key numbers: base rate 0.8% (8 in 1000); sensitivity 90%; false positive rate 7%; positives 77 of 1000; true positives 7 of 77 (9%).
- Note: the printed text at one point calls the 7% figure "the specificity"; it is the false positive rate (specificity would be 93%). Avoid quoting that sentence.

### S4a. Other plain-terms base-rate sources tried

- Altman DG, Bland JM. Diagnostic tests 2: Predictive values. BMJ 1994;309:102: NOT VERIFIED (BMJ and Europe PMC PDF blocked; PubMed record has no abstract).
- StatPearls "Diagnostic Testing Accuracy" (NCBI Bookshelf NBK557491): NOT VERIFIED (browser check).
- Whitty C, Gresham College lecture slides on screening (13 January 2021) with a PPV worked example: NOT VERIFIED (PDF blocked).
- GOV.UK, "Principles of screening" (UK National Screening Committee guidance), https://www.gov.uk/guidance/principles-of-population-screening/principles-of-screening, read 19 December 2026. Quote: "False positive: a test result indicating a person does have a higher chance of the condition whereas in fact they do not." Quote: "A false positive result may lead to someone having invasive or harmful tests or treatments which they do not need." Page date not captured.

---

## Session 1 and 5 - Bias, proxies and scheduling

### S5. Obermeyer et al. 2019 - cost as a proxy for need

- Citation: Obermeyer Z, Powers B, Vogeli C, Mullainathan S. Dissecting racial bias in an algorithm used to manage the health of populations. Science. 2019;366(6464):447-453. doi:10.1126/science.aax2342.
- Date published: 25 October 2019.
- URL: https://www.science.org/doi/10.1126/science.aax2342 (publisher page returned 403; abstract read via PubMed PMID 31649194).
- Read 19 December 2026 (abstract only).
- Quotes:
  1. Abstract: "At a given risk score, Black patients are considerably sicker than White patients, as evidenced by signs of uncontrolled illnesses."
  2. Abstract: "Remedying this disparity would increase the percentage of Black patients receiving additional help from 17.7 to 46.5%."
  3. Abstract: "The bias arises because the algorithm predicts health care costs rather than illness, but unequal access to care means that we spend less money caring for Black patients than for White patients."
  4. Abstract: "We suggest that the choice of convenient, seemingly effective proxies for ground truth can be an important source of algorithmic bias in many contexts."
- Key numbers (abstract): share of Black patients receiving extra help 17.7% now vs 46.5% if the disparity were remedied.
- Full-text numbers often cited (26.3% more chronic illnesses at the same score; label change cut bias by 84%; algorithm applied to about 200 million people): NOT VERIFIED. Full text not opened (Science 403; FTC and eScholarship copies blocked). Do not use these until checked.

### S6. Samorani et al. 2022 - overbooking and racial disparity in wait times

- Citation: Samorani M, Harris SL, Blount LG, Lu H, Santoro MA. Overbooked and Overlooked: Machine Learning and Racial Bias in Medical Appointment Scheduling. Manufacturing & Service Operations Management. 2022;24(6):2825-2842. doi:10.1287/msom.2021.0999.
- Date published: online 18 August 2021 (Crossref record created); issue November 2022.
- URL: https://pubsonline.informs.org/doi/10.1287/msom.2021.0999 (INFORMS and SSRN pages blocked; abstract read from the publisher-deposited abstract in the Crossref record https://api.crossref.org/works/10.1287/msom.2021.0999).
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract, Problem definition: "if a racial group is characterized by a higher no-show risk, then the patients belonging to that racial group will be scheduled into or right after overbooked slots disproportionately to the general population."
  2. Abstract, Results: "We demonstrate that state-of-the-art scheduling systems cause the black patients in our data set to wait about 30% longer than nonblack patients."
  3. Abstract, Methodology: "We develop a race-aware objective, which instead of minimizing the waiting times of all patients, minimizes the waiting times of the racial group expected to wait the longest."
  4. Abstract, Results: "the race-unaware methodologies fail to obtain both efficiency and fairness."
- Key numbers: Black patients waited about 30% longer than non-Black patients under state-of-the-art scheduling (one large specialty clinic, as stated); race-aware method eliminates disparity at "a similar schedule cost". Underlying sample size not in abstract: NOT VERIFIED.

### S6a. Samorani and Blount 2020 - plain-language companion piece

- Citation: Samorani M, Blount LG. Machine Learning and Medical Appointment Scheduling: Creating and Perpetuating Inequalities in Access to Health Care. American Journal of Public Health. 2020;110(4):440-441. doi:10.2105/AJPH.2020.305570.
- Date published: April 2020.
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC7067080/
- Read 19 December 2026 (PMC full text).
- Quotes:
  1. "state-of-the-art appointment scheduling algorithms may, in fact, contribute to racial disparities, because they make Black patients wait longer than non-Black patients."
  2. "Black patients are overbooked, not because they're Black but because of the lived experiences of being Black and having a low income."
  3. "instead of optimizing the in-clinic waiting time of the general patient population, our method optimizes the in-clinic waiting time of the group that is worse off."
- Key numbers: none beyond the main paper.

### S6b. US rule on decision support tools and protected characteristics (relevant to race variables)

- Citation: 45 CFR 92.210, Nondiscrimination in the use of patient care decision support tools (Section 1557 final rule, HHS).
- Date: eCFR version dated 5 July 2024; same text present in eCFR point-in-time 1 December 2026.
- URL: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-A/part-92/subpart-C/section-92.210
- Read 19 December 2026 (eCFR API).
- Quotes:
  1. 92.210(a): "A covered entity must not discriminate on the basis of race, color, national origin, sex, age, or disability in its health programs or activities through the use of patient care decision support tools."
  2. 92.210(c): "a covered entity must make reasonable efforts to mitigate the risk of discrimination resulting from the tool's use in its health programs or activities."
- Enforcement status in late 2026 not checked: NOT VERIFIED.

### S6c. Vyas et al. 2020 - against race correction in clinical algorithms

- Citation: Vyas DA, Eisenstein LG, Jones DS. Hidden in Plain Sight - Reconsidering the Use of Race Correction in Clinical Algorithms. New England Journal of Medicine. 2020;383(9):874-882. doi:10.1056/NEJMms2004740.
- Date published: online 17 June 2020.
- Text: NOT VERIFIED (PubMed has no abstract; NEJM not opened). Listed only so the Contested section can name it; do not quote.

---

## Session 3 - When the model moves to a new site

### S7. Finlayson et al. 2021 - The Clinician and Dataset Shift

- Citation: Finlayson SG, Subbaswamy A, Singh K, Bowers J, Kupke A, Zittrain J, Kohane IS, Saria S. The Clinician and Dataset Shift in Artificial Intelligence. New England Journal of Medicine. 2021;385(3):283-286. doi:10.1056/NEJMc2104626. (Correspondence / letter.)
- Date published: 15 July 2021.
- URL: https://www.nejm.org/doi/full/10.1056/NEJMc2104626 (read via the author manuscript at https://pmc.ncbi.nlm.nih.gov/articles/PMC8665481/ ; NEJM page not opened).
- Read 19 December 2026.
- Quotes:
  1. "Dataset shift occurs when a machine-learning system underperforms because of a mismatch between the data set with which it was developed and the data on which it is deployed."
  2. "in April 2020, the model had to be deactivated because of spurious alerting owing to changes in patients' demographic characteristics associated with the coronavirus disease 2019 pandemic."
  3. "This was a case in which dataset shift fundamentally altered the relationship between fevers and bacterial sepsis"
  4. Table 1: "A model developed with diagnoses defined with the use of ICD-9 codes may not be accurate in hospitals that have adopted ICD-10 because of differences in definitions."
- Key points: three shift categories - changes in technology, in population and setting, in behavior. Example: University of Michigan deactivated the Epic sepsis model in April 2020. Disclosure: S. Saria lists Bayesian Health.

### S8. Zech et al. 2018 - pneumonia CNN across three hospital systems

- Citation: Zech JR, Badgeley MA, Liu M, Costa AB, Titano JJ, Oermann EK. Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs: A cross-sectional study. PLOS Medicine. 2018;15(11):e1002683. doi:10.1371/journal.pmed.1002683.
- Date published: 6 November 2018.
- URL: https://journals.plos.org/plosmedicine/article?id=10.1371/journal.pmed.1002683
- Read 19 December 2026 (publisher full text).
- Quotes:
  1. Abstract: "The prevalence of pneumonia was high enough at MSH (34.2%) relative to NIH and IU (1.2% and 1.0%) that merely sorting by hospital system achieved an AUC of 0.861"
  2. Abstract: "CNNs were able to directly detect hospital system of a radiograph for 99.95% NIH (22,050/22,062) and 99.98% MSH (8,386/8,388) radiographs."
  3. Abstract, Conclusion: "Pneumonia-screening CNNs achieved better internal than external performance in 3 out of 5 natural comparisons."
  4. Abstract: "The highest internal performance was achieved by combining training and test data from MSH and NIH (AUC 0.931, 95% CI 0.927-0.936), but this model demonstrated significantly lower external performance at IU (AUC 0.815"
- Key numbers: 158,323 chest radiographs from NIH (112,120 from 30,805 patients), Mount Sinai (42,396 from 12,904 patients), Indiana (3,807 from 3,683 patients); pneumonia prevalence 34.2% MSH vs 1.2% NIH vs 1.0% IU; hospital-sorting alone AUC 0.861 (95% CI 0.855-0.866); pooled model AUC 0.931 internal vs 0.815 (95% CI 0.745-0.885) at IU, P = 0.001.

### S9. Van Calster et al. 2019 - Calibration: the Achilles heel

- Citation: Van Calster B, McLernon DJ, van Smeden M, Wynants L, Steyerberg EW; Topic Group 'Evaluating diagnostic tests and prediction models' of the STRATOS initiative. Calibration: the Achilles heel of predictive analytics. BMC Medicine. 2019;17:230. doi:10.1186/s12916-019-1466-7.
- Date published: 16 December 2019.
- URL: https://bmcmedicine.biomedcentral.com/articles/10.1186/s12916-019-1466-7 (BMC page returned a stub; read full text at https://pmc.ncbi.nlm.nih.gov/articles/PMC6912996/).
- Read 19 December 2026.
- Quotes:
  1. Abstract: "we argue that this needs to change immediately because poorly calibrated algorithms can be misleading and potentially harmful for clinical decision-making."
  2. Main text: "It is often overlooked that estimated risks can be unreliable even when the algorithms have good discrimination."
  3. Main text: "When an algorithm is developed in a setting with a high disease incidence, it may systematically give overestimated risk estimates when used in a setting where the incidence is lower"
  4. Main text: "This example illustrates that overestimation of risk leads to overtreatment. Conversely, underestimation leads to undertreatment."
- Key numbers: QRISK2-2011 vs NICE Framingham in 2 million UK patients: AUC 0.771 vs 0.776 (Framingham slightly higher discrimination); at the 20% threshold QRISK2-2011 selects 110 per 1000 men aged 35-74, NICE Framingham "almost twice as many (206 per 1000 men)" because it overestimates risk.

---

## Session 4 - Documentation and AI scribes

### S10. Koenecke et al. 2024 - Careless Whisper

- Citation: Koenecke A, Choi ASG, Mei KX, Schellmann H, Sloane M. Careless Whisper: Speech-to-Text Hallucination Harms. In: Proceedings of the 2024 ACM Conference on Fairness, Accountability, and Transparency (FAccT '24), Rio de Janeiro, 3-6 June 2024. doi:10.1145/3630106.3658996.
- Date published: arXiv preprint February 2024 (arXiv:2402.08021); conference June 2024.
- URL: https://dl.acm.org/doi/10.1145/3630106.3658996 (ACM page blocked; read the author PDF on arXiv, which carries the "ACM FAccT '24" running header: https://arxiv.org/pdf/2402.08021).
- Read 19 December 2026.
- Quotes:
  1. Abstract, p1: "we find that roughly 1% of audio transcriptions contained entire hallucinated phrases or sentences which did not exist in any form in the underlying audio."
  2. Abstract, p1: "finding that 38% of hallucinations include explicit harms such as perpetuating violence, making up inaccurate associations, or implying false authority."
  3. Section 3, p5: "On average, we found that 1.4% of transcriptions in our dataset yielded hallucinations."
  4. Section 2: "a hallucination in an automated patient note transcription [37] could include untrue lists of prescribed drugs"
  5. Discussion: "should users accept using an on-average accurate system, in exchange for a 1% chance of yielding a potentially harmful transcription error via hallucinations?"
- Key numbers: 13,140 audio segments (7,805 control, 5,335 aphasia) run through Whisper API in April and May 2023; 187 segments reliably hallucinated; 312 hallucinated transcriptions; 1.4% average hallucination rate ("roughly 1%" in abstract); of the 312, 19% violence, 13% inaccurate associations, 8% false authority, 38% at least one harm; aphasia 1.7% vs control 1.2% (Fig 1b). Re-test December 2023: hallucinations in 12 of 187 segments still (9/92 aphasia, 3/95 control); random 250-segment rerun found 1 of 250 new hallucinations. Note: this is Whisper, a general speech-to-text model, not a clinical scribe product.

### S11. Tierney et al. 2024 - Kaiser Permanente (TPMG) 10-week rollout

- Citation: Tierney AA, Gayre G, Hoberman B, Mattern B, Ballesca M, Kipnis P, Liu V, Lee K. Ambient Artificial Intelligence Scribes to Alleviate the Burden of Clinical Documentation. NEJM Catalyst Innovations in Care Delivery. 2024;5(3). doi:10.1056/CAT.23.0404.
- Date published: 21 February 2024.
- URL: https://catalyst.nejm.org/doi/full/10.1056/CAT.23.0404 (NEJM Catalyst blocked; abstract read as reproduced on the authors' institution page https://divisionofresearch.kaiserpermanente.org/publications/ambient-artificial-intelligence-scribes-to-alleviate-the-burden-of-clinical-documentation/).
- Read 19 December 2026 (abstract via KP Division of Research).
- Quotes:
  1. "In 10 weeks since implementation, the ambient AI tool has been used by 3,442 TPMG physicians to assist in as many as 303,266 patient encounters"
  2. "Further statistical analyses after AI scribe implementation also find that usage is linked with reduced time spent in documentation and in the EHR."
  3. "careful and ongoing attention must be paid to ensure that the technology supports clinicians while also optimizing ambient AI scribe output for accuracy, relevance, and alignment"
- Key numbers: enabled for 10,000 physicians and staff in October 2023; 3,442 physicians, up to 303,266 encounters in 10 weeks; 968 physicians used it in 100 or more encounters. Minutes saved per note: not stated in the abstract (NOT VERIFIED).

### S12. Tierney et al. 2025 - Kaiser Permanente one-year follow-up

- Citation: Tierney AA, Gayre G, Hoberman B, et al. Ambient Artificial Intelligence Scribes: Learnings after 1 Year and over 2.5 Million Uses. NEJM Catalyst. 2025. doi:10.1056/CAT.25.0040.
- Date published: 16 April 2025 (Crossref).
- URL: https://catalyst.nejm.org/doi/full/10.1056/CAT.25.0040 - original NOT VERIFIED (403). Read instead the authors' institution news release: Greene J. "AI-assisted notetaking gains steady support from Kaiser Permanente physicians." Kaiser Permanente Division of Research, 1 April 2025. https://divisionofresearch.kaiserpermanente.org/ai-assisted-notetaking-gains-steady-support-from-kaiser-permanente-physicians/
- Read 19 December 2026 (KP release only).
- Quotes (from KP release, not the journal):
  1. "an analysis also found AI scribe use saved nearly 16,000 hours in documentation time."
  2. "Between October 2023 and December 2024, the tool was used by 7,260 TPMG physicians to assist in 2,576,627 patient encounters."
  3. Tierney: "The users who benefitted the most were also the highest volume users of the technology"
  4. "Two-thirds said they were comfortable with the technology being used, 26% were neutral, and 8% said they had some level of discomfort with it."
- Key numbers (KP release): 7,260 physicians; 2,576,627 encounters; 3,447 physicians used it in at least 100 encounters; physician survey n=102, 88% positive impact on visit interactions; patient survey n=118, 47% said doctor looked at the screen less, 56% no effect on time spent speaking directly.
- The exact "15,791 hours" figure and "top third of users = 89% of activations" (reported by AMA news): NOT VERIFIED at the journal. Use "nearly 16,000 hours" with the KP release as source.

### S13. Lukac et al. 2025 - UCLA three-arm randomized trial (NEJM AI)

- Citation: Lukac PJ, Turner W, Vangala S, Chin AT, Khalili J, Shih YT, Sarkisian C, Cheng EM, Mafi JN. Ambient AI Scribes in Clinical Practice: A Randomized Trial. NEJM AI. 2025;2(12). doi:10.1056/AIoa2501000. ClinicalTrials.gov NCT06792890.
- Date published: online 26 November 2025.
- URL: https://ai.nejm.org/doi/full/10.1056/AIoa2501000 (abstract read via PubMed PMID 41497288).
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract, Results: "Nabla users experienced a 9.5% (95% confidence interval [CI], -17.2% to -1.8%; P=0.02) decrease in time-in-note versus the control group, whereas DAX users exhibited no significant change"
  2. Abstract, Results: "clinically significant inaccuracies were noted "occasionally" on five-point Likert questions"
  3. Abstract, Conclusions: "these secondary end point findings need confirmation in larger, multicenter trials."
  4. Abstract, Background: "the scribes' impacts have not been examined in randomized clinical trials."
- Key numbers: 238 outpatient physicians, 14 specialties, 1:1:1 to DAX Copilot, Nabla or usual care, 4 Nov 2024 to 3 Jan 2025; DAX used in 33.5% of 24,696 visits, Nabla in 29.5% of 23,653 visits; time-in-note Nabla -9.5% (CI -17.2% to -1.8%), DAX -1.7% (CI -9.4% to +5.9%; P=0.66); one grade 1 adverse event; inaccuracy Likert DAX 2.7, Nabla 2.8.

### S14. Afshar et al. 2025 - UW Health stepped-wedge randomized trial (NEJM AI)

- Citation: Afshar M, Baumann MR, Resnik F, et al. (Gordon J senior author). A Pragmatic Randomized Controlled Trial of Ambient Artificial Intelligence to Improve Health Practitioner Well-Being. NEJM AI. 2025;2(12). doi:10.1056/AIoa2500945. NCT06517082.
- Date published: online 26 November 2025.
- URL: https://ai.nejm.org/doi/full/10.1056/AIoa2500945 (abstract read via PubMed PMID 41625485).
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract, Results: "A total of 71,487 notes were authored, of which 27,092 (38%) were generated using ambient AI."
  2. Abstract, Results: "Among secondary measures, time spent on notes decreased (-0.36 hours per day; 95% CI, -0.55 to -0.17)."
  3. Abstract, Results: "was sensitive to exclusion of extreme values and was no longer significant after removing the top 3% of daily observations."
  4. Abstract, Conclusions: "ambient AI reduced health care practitioners' work exhaustion/interpersonal disengagement but did not significantly increase professional fulfillment."
- Key numbers: 66 practitioners, 24 weeks, two states; work exhaustion -0.44 points (CI -0.62 to -0.25) on 5-point scale; note time -0.36 h/day (about 22 minutes); work outside work -0.50 h/day (CI -0.90 to -0.09) but not robust to removing top 3% of observations; PDSQI-9 quality 3.97 to 4.99 of 5.

### S15. Chowdhury et al. 2026 - Duke randomized crossover of two scribes (JAMIA)

- Citation: Chowdhury A, Casey M, Wilson J, Pollak KI, Goldstein BA, Bedoya A, Poon EG. Comparing ambient scribes: a randomized crossover clinical trial addressing ambient scribe technologies' impact on physician burnout. Journal of the American Medical Informatics Association. 2026;33(5):990-999. doi:10.1093/jamia/ocag018.
- Date published: issue 1 May 2026.
- URL: https://academic.oup.com/jamia/article/33/5/990 (abstract via PubMed PMID 41729180).
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract, Results: "Product B demonstrated greater reductions in average minutes-in-notes per day compared to product A (B - A = -3.19 minutes; 95% CI -4.87 to -1.50)."
  2. Abstract, Discussion: "efficiency metrics like pajama time were largely unaffected, potentially due to participant selection bias and the study period's timing."
- Key numbers: 160 clinicians randomized (2 groups of 80), 136 survey respondents analyzed; satisfaction gain 2.51 (B) vs 1.91 (A) on 7-point scale.

### S16. Olson et al. 2025 - six-system pre/post study (JAMA Network Open)

- Citation: Olson KD, Meeker D, Troup M, et al. (Schwamm LH senior author). Use of Ambient AI Scribes to Reduce Administrative Burden and Professional Burnout. JAMA Network Open. 2025;8(10):e2534976. doi:10.1001/jamanetworkopen.2025.34976.
- Date published: 1 October 2025.
- URL: https://jamanetwork.com/journals/jamanetworkopen/fullarticle/10.1001/jamanetworkopen.2025.34976 (abstract via PubMed PMID 41037268).
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract, Results: "After 30 days with the ambient AI scribe, the proportion of participants experiencing burnout decreased significantly from 51.9% to 38.8% (odds ratio, 0.26; 95% CI, 0.13-0.54)."
  2. Abstract, Design: "Clinicians were recruited by the health systems' digital health leaders; participation was voluntary."
- Key numbers: 451 enrolled, 272 completed both surveys (60.3%), 263 analysed; after-hours documentation time difference 0.90 (SE 0.19) hours (self-reported). Disclosures: two authors held roles at Abridge AI (the vendor), one on an Abridge advisory committee. No control group.

### S17. Martini et al. 2026 - emergency physicians, EHR audit logs (Annals of Emergency Medicine)

- Citation: Martini WA, Heaton H, Walker L, Urumov A, Rappaport D, Hodgson N. Ambient Artificial Intelligence Scribe Use and Objective Documentation Effort Among Emergency Physicians. Annals of Emergency Medicine. 2026. doi:10.1016/j.annemergmed.2026.08.737.
- Date published: online 27 October 2026.
- URL: https://www.annemergmed.com/ (article not opened; abstract via PubMed PMID 42949694).
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract, Results: "Physicians spent less active time in AI-scribed notes (median 10.0 versus 12.5 min-2.4 minutes after adjustment)"
  2. Abstract, Results: "produced notes about 14% longer [median 5,220 versus 4,468 characters; within-physician +629 characters]"
- Key numbers: 275 attending physicians, 20 EDs (Mayo Clinic network); 31% of encounters AI-scribed; about 2.4 minutes less active time per note after adjustment; 72-hour return -0.8 percentage points (CI -1.5 to -0.1). Observational.

### S18. Ke et al. 2026 - scoping review of ambient digital scribes (Lancet Digital Health)

- Citation: Ke Y, Liew JCK, Yap C, et al. (Liu N senior author). Ambient digital scribes in health care: a scoping review and evaluation checklist. Lancet Digital Health. 2026:101109. doi:10.1016/j.landig.2026.101109.
- Date published: online 27 November 2026.
- URL: https://www.thelancet.com/journals/landig/ (abstract via PubMed PMID 43103916).
- Read 19 December 2026 (abstract).
- Quotes:
  1. "We identified 52 studies published between 2023 and 2026. Most studies were observational or pilot implementations; only four randomised controlled trials were identified."
  2. "Formal accuracy audits were uncommon, and when undertaken, reported substantial error rates, with omissions prominent in several evaluations."
  3. "Governance reporting was inconsistent, and patient perspectives were largely absent."
- Key numbers: 52 studies, 4 RCTs, searched to 10 February 2026; proposes REDI-ADS two-tier checklist across nine domains. Singapore authors (Duke-NUS, SGH).

---

## Session 6 - Safety, privacy and the go-live review

### S19. WHO 2021 - Ethics and governance of AI for health (six principles)

- Citation: World Health Organization. Ethics and governance of artificial intelligence for health: WHO guidance. Geneva: WHO; 2021. ISBN 9789240029200.
- Date published: 28 June 2021 (WHO publication page).
- URL: https://www.who.int/publications/i/item/9789240029200 (PDF via WHO IRIS bitstream f780d926-4ae3-42ce-a6d6-e898a5562621).
- Read 19 December 2026 (PDF).
- The six principles, as headed in the Executive Summary (pp. xii-xiv): Protecting human autonomy; Promoting human well-being and safety and the public interest; Ensuring transparency, explainability and intelligibility; Fostering responsibility and accountability; Ensuring inclusiveness and equity; Promoting AI that is responsive and sustainable.
- Quotes:
  1. p. xii: "In the context of health care, this means that humans should remain in control of health-care systems and medical decisions."
  2. p. xiii: "Preventing harm requires that AI not result in mental or physical harm that could be avoided by use of an alternative practice or approach."
  3. p. xiii: "Human warranty requires application of regulatory principles upstream and downstream of the algorithm by establishing points of human supervision."
  4. p. xiv: "Responsiveness requires that designers, developers and users continuously, systematically and transparently assess AI applications during actual use."
  5. pp. xi-xii: "Systems based primarily on data of individuals in high-income countries may not perform well for individuals in low- and middle-income settings."
- Key numbers: expert group of 20 experts.

### S20. WHO 2024 - Guidance on large multi-modal models

- Citation: World Health Organization. Ethics and governance of artificial intelligence for health. Guidance on large multi-modal models. Geneva: WHO; 2024. ISBN 9789240084759 (electronic).
- Date published: copyright 2024 in the PDF; WHO publication page metadata reads "datePublished": "25 March 2025" (likely an updated posting). Original January 2024 release date: NOT VERIFIED on a WHO page.
- URL: https://www.who.int/publications/i/item/9789240084759 (PDF via WHO IRIS bitstream e9e62c65-6045-481e-bd04-20e206bc5039).
- Read 19 December 2026 (PDF, 98 pages).
- Quotes:
  1. p. viii: "LMMs have been adopted faster than any consumer application in history."
  2. p. viii: "They are compelling because they facilitate human-computer interaction to mimic human communication and to generate responses to queries or data inputs that may appear human-like and authoritative."
  3. p. x, Table 1, Diagnosis and clinical care, benefits: "Reduce the communication workload of health-care providers ("keyboard liberation")"
  4. p. x, Table 1, risks: "Inaccurate, incomplete or false responses"
  5. p. ix: "the possibility that LMMs "hallucinate"."
- Key points: same six principles as 2021 (Figure 1); five application areas (diagnosis and clinical care; patient-centred applications; clerical and administrative tasks; medical and nursing education; scientific research and drug development).

### S21. FDA, Health Canada, MHRA 2021 - Good Machine Learning Practice guiding principles

- Citation: U.S. FDA, Health Canada, UK MHRA. Good Machine Learning Practice for Medical Device Development: Guiding Principles. October 2021.
- Date published: October 2021 (PDF cover); FDA web page "Content current as of 12/19/2025" (read through a fetch tool) notes IMDRF finalised a 10-principle document (N88) in January 2025.
- URL: https://www.fda.gov/medical-devices/software-medical-device-samd/good-machine-learning-practice-medical-device-development-guiding-principles ; PDF https://www.fda.gov/media/153486/download
- Read 19 December 2026 (PDF).
- Quotes:
  1. p1: "have jointly identified 10 guiding principles that can inform the development of Good Machine Learning Practice (GMLP)."
  2. Principle 7: "Focus Is Placed on the Performance of the Human-AI Team"
  3. Principle 7: "human factors considerations and the human interpretability of the model outputs are addressed with emphasis on the performance of the Human-AI team, rather than just the performance of the model in isolation."
  4. Principle 4: "All potential sources of dependence, including patient, data acquisition, and site factors, are considered and addressed to assure independence."
  5. Principle 10: "Deployed models have the capability to be monitored in "real world" use with a focus on maintained or improved safety and performance."
- The ten titles: 1 Multi-Disciplinary Expertise Is Leveraged Throughout the Total Product Life Cycle; 2 Good Software Engineering and Security Practices Are Implemented; 3 Clinical Study Participants and Data Sets Are Representative of the Intended Patient Population; 4 Training Data Sets Are Independent of Test Sets; 5 Selected Reference Datasets Are Based Upon Best Available Methods; 6 Model Design Is Tailored to the Available Data and Reflects the Intended Use of the Device; 7 Focus Is Placed on the Performance of the Human-AI Team; 8 Testing Demonstrates Device Performance During Clinically Relevant Conditions; 9 Users Are Provided Clear, Essential Information; 10 Deployed Models Are Monitored for Performance and Re-training Risks Are Managed.

### S22. FDA - Predetermined Change Control Plan (PCCP) final guidance

- Citation: U.S. FDA. Marketing Submission Recommendations for a Predetermined Change Control Plan for Artificial Intelligence-Enabled Device Software Functions. Guidance for Industry and FDA Staff. Docket FDA-2022-D-2628.
- Date published: originally issued 4 December 2024; the current PDF says "Document issued on August 18, 2025."
- URL: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence-enabled-device ; PDF https://www.fda.gov/media/166704/download
- Read 19 December 2026 (PDF, 49 pages).
- Quotes:
  1. p1: "Document issued on August 18, 2025. Document originally issued on December 4, 2024."
  2. p6: "FDA reviews the PCCP as part of a marketing submission for a device to ensure the continued safety and effectiveness of the device without necessitating additional marketing submissions for implementing each modification described in the PCCP."
  3. p7: three parts are the "Description of Modifications", the "Modification Protocol" and the "Impact Assessment" (each phrase quoted as printed).
- Key point: a PCCP lets a manufacturer pre-agree which model updates it will make and how it will validate them.

### S23. FDA, Health Canada, MHRA 2024 - Transparency for ML-enabled medical devices

- Citation: U.S. FDA, Health Canada, UK MHRA. Transparency for Machine Learning-Enabled Medical Devices: Guiding Principles.
- Date: FDA page "Content current as of 06/13/2024".
- URL: https://www.fda.gov/medical-devices/software-medical-device-samd/transparency-machine-learning-enabled-medical-devices-guiding-principles
- Read 19 December 2026 through a fetch tool that returns extracted text, not the raw page; the PDF download (https://www.fda.gov/media/179443/download) returned an image file. Wording below should be rechecked by a human before publishing.
- Quotes (as extracted; recheck):
  1. "In this document, "transparency" describes the degree to which appropriate information about a MLMD (including its intended use, development, performance and, when available, logic) is clearly communicated to relevant audiences."
  2. The principles consider: "who (relevant audiences)", "why (motivation)", "what (relevant information)", "where (placement of information)", "when (timing)", "how (methods used to support transparency)".

### S24. FDA - AI-enabled device list

- URL: https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-enabled-medical-devices
- Read 19 December 2026 through a fetch tool (extracted text, not raw page).
- Observed: page footer "Content current as of: 12/09/2026". The extracted page title read "List of Super Intelligence-Enabled Medical Devices" and the body said the agency now uses "super intelligence (SI, formerly known as artificial intelligence or AI)". This is unusual; a human should open the page and confirm before citing.
- Observed sentence (as extracted): "The list is not a comprehensive resource of SI-enabled medical devices." Also states FDA will explore tagging devices that incorporate foundation models, including LLM-based functionality.
- Device count and last list-update date: NOT VERIFIED. No total was printed in the text read, and the table could not be counted reliably. Do not state a number.

### S25. Singapore - AIHGle (2021) and AIHGle 2.0 (2026)

- Original: Ministry of Health, HSA and IHiS. Artificial Intelligence in Healthcare Guidelines (AIHGle). October 2021. NOT VERIFIED (old MOH URL returns an error; the 2021 PDF is no longer on the MOH page). Not quoted.
- Current: Ministry of Health and Health Sciences Authority. Artificial Intelligence in Healthcare Guidelines (AIHGle 2.0). Launched 10 March 2026. Circular MOH-MHC-0024-2026, 13 March 2026.
- URLs: https://www.moh.gov.sg/licensing-and-regulation/artificial-intelligence-in-healthcare ; guideline PDF https://isomer-user-content.by.gov.sg/3/2a43b2e0-1cec-4d35-af8a-da74bc2410e2/Updated%20AIHGle%202.0.pdf ; circular PDF https://isomer-user-content.by.gov.sg/7/f5b5f08c-4c34-499c-89d4-3368b5d93088/MOH%20MHC%20Cir%200024_2026%20Updated%20MOH%20Artificial%20Intelligence%20in%20Healthcare%20Guidelines%20(AIHGle%202.0).pdf
- Read 19 December 2026 (both PDFs).
- Quotes:
  1. Circular, para 2: "Building on the 2021 framework, AIHGle 2.0 (refer to Annex A) addresses developments in AI, such as Generative AI, and clarifies that AI should augment and empower our healthcare professionals"
  2. AIHGle 2.0, p12: "In this regard, human oversight is mandatory for all Clinical and Clinical-Ops use of AI."
  3. AIHGle 2.0, p23 (Table 4): "Deployers should not deploy AI solutions that make clinical decisions independently without human making the final decision."
  4. AIHGle 2.0, p10 (Explainability): "AI solutions should have appropriate levels of explainability tailored to user needs and associated risks."
  5. AIHGle 2.0, p19 (5.5.1): "Monitoring and evaluation of the AI solution's performance after deployment should be conducted periodically to detect any anomalies or unexpected behaviour."
  6. AIHGle 2.0, p13: deployers should "be ready to suspend AI deployment in the case of" (sentence continues on next page; quote only this fragment or recheck).
- Key points: seven principles (p8): safety, fairness, transparency, explainability, robustness, security and data protection, AI alignment to human values or goals. Human-oversight bands: human-in-the-loop, human-over-the-loop, human-out-of-the-loop (Table 4, pp23-24). Roles split into developers, deployers, users. Deployers keep a registry of AI solutions with risk classification (p21). Testing: names AI Verify as one testing toolkit (p25).

### S26. HSA - Regulatory Guidelines for Software Medical Devices (life cycle approach)

- Requested edition: Revision 2, April 2022 - superseded; old HSA URL now returns "Page not found". NOT VERIFIED.
- Current edition: Health Sciences Authority. Regulatory Guidelines for Software Medical Devices including Machine Learning-Enabled Medical Devices - A Life Cycle Approach. GL-04-R4, Revision 4, December 2025.
- URL: https://isomer-user-content.by.gov.sg/409/26808a93-6a7a-4551-8c66-13046c6124c5/gl-04-r4-regulatory-guidelines-for-software-medical-devices---a-life-cycle-approach-(2025-dec)-pub.pdf (linked from https://www.hsa.gov.sg/medical-devices/guidance-documents)
- Read 19 December 2026 (PDF, 42 pages).
- Quotes:
  1. p16 (3.5): "After deployment, collect real-world data to confirm that the software continues to remain safe and effective."
  2. p34 (Table 1): "Identify the degree of human intervention in the clinical workflow."
  3. p36 (9.2): "While this adaptability is advantageous, it also poses a risk: the system's performance may deteriorate over time without detection."
  4. p37 (9.3): "For all registered MLMD, companies must monitor the real-world performance post deployment."
  5. p35 (Table 1): risk assessment should cover "overfitting, unintended bias, degradation, model drift"
- Key points: section 9 is specific to machine-learning-enabled devices (MLMD), including continuous-learning devices and post-market monitoring; change notification flowcharts for MLMD (pp38-39).

### S27. EU AI Act - Regulation (EU) 2024/1689, and the 2026 Digital Omnibus amendment

- Citation: Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act). OJ L, 2024/1689, 12.7.2024.
- Date published: Official Journal 12 July 2024; signed 13 June 2024.
- URL: https://eur-lex.europa.eu/eli/reg/2024/1689/oj (EUR-Lex blocked by a bot check; read the official text from the EU Publications Office CELLAR: http://publications.europa.eu/resource/celex/32024R1689).
- Read 19 December 2026.
- Quotes:
  1. Art 6(1)(a): "the AI system is intended to be used as a safety component of a product, or the AI system is itself a product, covered by the Union harmonisation legislation listed in Annex I"
  2. Art 6(1)(b): the product "is required to undergo a third-party conformity assessment" (both (a) and (b) must be met).
  3. Art 14(1): "High-risk AI systems shall be designed and developed in such a way, including with appropriate human-machine interface tools, that they can be effectively overseen by natural persons during the period in which they are in use."
  4. Art 14(4)(b): "to remain aware of the possible tendency of automatically relying or over-relying on the output produced by a high-risk AI system (automation bias)"
  5. Art 14(4)(d): "to decide, in any particular situation, not to use the high-risk AI system or to otherwise disregard, override or reverse the output of the high-risk AI system"
  6. Art 113 (original): "It shall apply from 2 August 2026." and "(c) Article 6(1) and the corresponding obligations in this Regulation shall apply from 2 August 2027."
- Annex I, Section A lists Regulation (EU) 2017/745 on medical devices (item 11) and Regulation (EU) 2017/746 on in vitro diagnostic medical devices (item 12).
- AMENDMENT (important for dates): Regulation (EU) 2026/1744 of 8 July 2026 (Digital Omnibus on AI), OJ L 24.7.2026, in force on the third day after publication. URL: http://publications.europa.eu/resource/celex/32026R1744. Read 19 December 2026. New Article 113 point (c), Chapter III Sections 1-3 apply from: "(i) 2 December 2027 as regards AI systems classified as high-risk pursuant to Article 6(2) and Annex III" and "(ii) 2 August 2028 as regards AI systems classified as high-risk pursuant to Article 6(1) and Annex I"
- So for AI that is (or is a safety component of) a medical device needing notified-body assessment, high-risk obligations now apply from 2 August 2028, not 2 August 2027. Chapters I and II (incl. prohibited practices) still from 2 February 2025.

### S28. TRIPOD+AI (2024)

- Citation: Collins GS, Moons KGM, Dhiman P, Riley RD, Beam AL, Van Calster B, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ. 2024;385:e078378. doi:10.1136/bmj-2023-078378. Erratum BMJ 2024;385:q902.
- Date published: 16 April 2024.
- URL: https://www.bmj.com/content/385/bmj-2023-078378 (abstract via PubMed PMID 38626948; full text blocked).
- Read 19 December 2026 (abstract).
- Quotes:
  1. "TRIPOD+AI provides harmonised guidance for reporting prediction model studies, irrespective of whether regression modelling or machine learning methods have been used."
  2. "The new checklist supersedes the TRIPOD 2015 checklist, which should no longer be used."
- Key numbers: 27-item checklist, plus TRIPOD+AI for Abstracts checklist.

### S29. DECIDE-AI (2022)

- Citation: Vasey B, Nagendran M, Campbell B, et al.; DECIDE-AI expert group. Reporting guideline for the early-stage clinical evaluation of decision support systems driven by artificial intelligence: DECIDE-AI. Nature Medicine. 2022;28(5):924-933. doi:10.1038/s41591-022-01772-9. Also published in BMJ 2022;377:e070904.
- Date published: online 18 May 2022.
- URL: https://www.nature.com/articles/s41591-022-01772-9 (abstract via PubMed PMID 35585198; BMJ version blocked).
- Read 19 December 2026 (abstract).
- Quotes:
  1. "A growing number of artificial intelligence (AI)-based clinical decision support systems are showing promising performance in preclinical, in silico evaluation, but few have yet demonstrated real benefit to patient care."
  2. "The DECIDE-AI reporting guideline comprises 17 AI-specific reporting items (made of 28 subitems) and ten generic reporting items"
- Key numbers: Delphi with 123 experts (round 1), 138 (round 2), 16 at consensus meeting, 16 in qualitative evaluation; 20 stakeholder categories.

---

## Not opened - summary list

- Epic's public response to Wong 2021 (press quotes). NOT VERIFIED.
- Obermeyer 2019 full text (26.3%, 84%, 200 million figures). NOT VERIFIED.
- Samorani 2022 full text (sample size, exact wait minutes). NOT VERIFIED.
- NEJM Catalyst 2025 Tierney original (15,791 hours; 89% of activations by top third). NOT VERIFIED.
- Singapore AIHGle October 2021 PDF and HSA GL-04 Revision 2 (April 2022). NOT VERIFIED; both superseded (AIHGle 2.0 March 2026; GL-04-R4 December 2025) and the current versions are verified above.
- FDA AI-enabled device count. NOT VERIFIED.
- WHO LMM guidance original January 2024 release date. NOT VERIFIED.
- Altman and Bland 1994; StatPearls PPV chapter; Whitty Gresham slides. NOT VERIFIED.
- Vyas 2020 NEJM full text. NOT VERIFIED.

---

## Contested

1. Do ambient AI scribes save meaningful time?
   - Large savings side: Kaiser Permanente (TPMG) via its Division of Research release, 1 April 2025, says use "saved nearly 16,000 hours" across 2,576,627 encounters and 7,260 physicians (S12). Olson et al., JAMA Netw Open, 1 Oct 2025: burnout 51.9% to 38.8% after 30 days, self-reported (S16; vendor-affiliated authors, no control group).
   - Small or mixed side: Lukac et al., NEJM AI, 26 Nov 2025 (RCT, 238 physicians): Nabla -9.5% time-in-note, DAX no significant change (-1.7%, P=0.66) (S13). Afshar et al., NEJM AI, 26 Nov 2025 (RCT, 66 practitioners): -0.36 hours per day on notes; after-hours effect not robust (S14). Chowdhury et al., JAMIA, May 2026: difference between products 3.19 minutes per day; "pajama time" largely unaffected (S15). Martini et al., Ann Emerg Med, Oct 2026: about 2.4 minutes less per note and 14% longer notes (S17). Ke et al., Lancet Digit Health, Nov 2026: only 4 RCTs among 52 studies; accuracy audits rare and showed "substantial error rates" (S18).
   - Teaching line: large totals come from huge volumes; per-note savings in controlled studies are minutes. Burnout signals are more consistent than time savings.

2. Do clinical alerts help, given alert fatigue?
   - Fatigue side: van der Sijs et al., JAMIA 2006: drug alerts overridden in 49% to 96% of cases (S2). Poly et al., JMIR Med Inform, Jul 2020: overrides 46.2%-96.2%, many judged appropriate (S3). Wong et al., JAMA IM, Jun 2021: Epic model alerted on 18% of patients, missed 67% of sepsis, PPV 12% (S1).
   - Helps side: Adams et al., Nat Med, Jul 2022: TREWS alerts confirmed within 3 h associated with 3.3% absolute lower in-hospital mortality (observational; S1d).
   - Teaching line: an alert helps only if its PPV, timing and workflow make clinicians act on it; the same "sepsis alert" label covers very different models.

3. Vendor vs external validation of sepsis models.
   - Vendor side: Epic internal documentation AUC 0.76-0.83 (as reported in Wong 2021); Epic-coauthored Bennett et al. (AMIA 2018 / arXiv Feb 2019) AUC 0.73, PPV 0.44 at threshold 5, sepsis prevalence 18% (S1b). Epic's press rebuttal (June 2021) on tuning and thresholds: NOT VERIFIED.
   - External side: Wong et al. (Michigan), JAMA IM, Jun 2021: AUC 0.63 (S1). Kamran et al. (Michigan), NEJM AI, Feb 2024: 0.62, falling to 0.47 when counting only predictions before clinicians started treatment (S1c). Finlayson et al., NEJM, Jul 2021: Michigan switched the model off in April 2020 during COVID-19 dataset shift (S7).
   - The disagreement is partly about definitions: when sepsis "starts", and whether predictions made after clinicians already acted should count.

4. Should models or schedulers use race or group variables?
   - Use it to correct: Samorani et al., MSOM (online Aug 2021, issue Nov 2022): a race-aware objective removed the about 30% longer wait for Black patients at similar cost, while race-unaware methods failed to get both efficiency and fairness (S6).
   - Fix the label instead: Obermeyer et al., Science, Oct 2019: bias came from predicting cost rather than illness; changing the proxy matters more than the race variable (S5, abstract only).
   - Against race-based adjustment in clinical algorithms: Vyas, Eisenstein and Jones, NEJM, Aug 2020 (S6c; text NOT VERIFIED, cite by title only).
   - Legal frame: US 45 CFR 92.210 (2024) requires covered entities to identify tools that use race and other protected inputs and make reasonable efforts to mitigate discrimination risk (S6b). Using race inside a scheduler to equalise waits may sit awkwardly with this; a lawyer should advise.

5. How much human oversight, and is "explainability" required?
   - Singapore AIHGle 2.0, Mar 2026: human oversight "mandatory" for clinical use; explainability "tailored to user needs and associated risks" (S25).
   - EU AI Act Art 14 (2024): oversight by design, including the right to "disregard, override or reverse" output and awareness of automation bias (S27).
   - FDA GMLP 2021: judge "the performance of the Human-AI team", not the model alone (S21). Evidence that humans catch errors is thin: Lukac 2025 reports clinicians saw inaccuracies "occasionally" (S13); Koenecke 2024 shows errors that read fluently (S10).

6. When do EU high-risk rules bite for medical AI?
   - Original AI Act text (Jul 2024): Article 6(1)/Annex I obligations from 2 August 2027 (S27).
   - Digital Omnibus, Regulation (EU) 2026/1744 (OJ 24 Jul 2026): moved to 2 August 2028. Anything written before July 2026 that says "August 2027" is now out of date.
