# Starter: Larkspur Clinic

Larkspur is a constructed network of walk-in clinics, made up for teaching. No real patient is in these files.
Nothing here is medical advice. The files open in any spreadsheet app or text editor; nothing needs code.

| File | What it is | Sessions |
|---|---|---|
| `larkspur-visits-north.csv` | 6,000 visits at Larkspur North: the alert's risk score (0 to 1) and whether the visit needed urgent hospital care (1) or not (0). Filter by score to count alerts, urgent cases caught and missed at any threshold. | 2 |
| `larkspur-visits-harbour.csv` | 3,000 visits at Larkspur Harbour, scored by the same alert. Compare with North. | 3 |
| `larkspur-scribe-visit.md` | A constructed visit, the note an AI scribe drafted from it, and a table for your audit. | 4 |
| `larkspur-clinic-day.csv` | One clinic day: 20 booked slots with each patient's group and predicted chance of not coming, and a waiting list of 4. | 5 |
| `go-live-review-template.md` | A one-page review to fill in before any AI tool touches patients. | 6 |

The counts you get from these files match the exercises on the course pages: for example, at North with a 5% threshold,
567 visits score 0.05 or more and 83 of them were urgent.

Course: https://phoebefu6.github.io/learn-ai-healthcare-with-phoebe/
