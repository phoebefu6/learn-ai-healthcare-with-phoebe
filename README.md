> 📚 Part of **[Learn with Phoebe](https://phoebefu6.github.io/learn-with-phoebe/)**, free hands-on courses on data and AI.

# AI in Healthcare

Six hands-on sessions, 45 minutes each, for clinic and hospital operations leads, the analysts who work with them, and clinicians handed an AI tool. Learn to judge an AI tool before it touches patients. It teaches judgement about tools, not diagnosis or treatment; nothing here is medical advice.

**Start here:** https://phoebefu6.github.io/learn-ai-healthcare-with-phoebe/

| Session | You leave with |
|---|---|
| 1. Where AI helps in a clinic, and where it must not decide | A map of your service's tasks: what a model suggests, who decides, what happens when it is wrong |
| 2. Triage alerts and the base rate | Why an accurate alert can be wrong most times it fires, and what one threshold costs the nurses |
| 3. When the model moves to a new clinic | A local check: ranking, calibration and alert load at your own site |
| 4. Documentation and AI scribes | An audit of a drafted note against the visit, and a sign-off rule |
| 5. Scheduling and no-shows | Who waits when a no-show model decides where extra patients go |
| 6. Safety, privacy and the go-live review | A one-page go-live review |

## The exercise and the starter

Sessions 2 to 6 each run a live exercise on Larkspur, a constructed network of walk-in clinics. A separate Python program (`materials/compare_model.py`) checks every number the page computes. [`starter/`](starter/) holds the constructed visits, the drafted note, a clinic day and the go-live template. See [`starter/README.md`](starter/README.md).

## What is real

Larkspur and every result are constructed. The WHO, US FDA, Singapore and EU guidance, the studies and the cases were read at the original source on 19 December 2026.

By Phoebe Fu
