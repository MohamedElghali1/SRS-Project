# Team notes and open work

Source: `Pre-finished SRS/notes.txt`

1. still need actors relationship
2. solution for conflict+overlapping + new functional req + interaction matrix after

## How each note is closed

| Note | Closed by |
|---|---|
| Actors relationship | Actor Relationships table in the SRS, plus Figure 1, where Administrator, Customer and Technician each link to the shared account use cases (no Registered User actor, team's instruction) |
| Solution for conflicts and overlaps | SRS 1.4 |
| New functional requirements | SRS 1.1 and 1.6 |
| Interaction matrix after | SRS 1.5 |

## Baseline

Original: FR-01 to FR-69, 23 per member (equal before the matrix; no authors after it).
Revised: FR-01 to FR-45 (7 conflicting removed, 17 overlapping merged). NFR-01 to NFR-15.
The data lives in `Generated SRS/build/content.py`; revised IDs and the mapping table are computed from it.

## Conflict decisions (original IDs)

| Pair | Decision |
|---|---|
| FR-03 / FR-24 | Pay after completion. FR-24 removed. |
| FR-06 / FR-20 | Only approved, non-suspended, available technicians in the area. FR-06 removed. |
| FR-09 / FR-17 | Cancel only before On the Way. FR-17 removed. |
| FR-12 / FR-19 | Immediate notification per event. FR-19 removed. |
| FR-37 / FR-38 | Online payment only, no cash. FR-38 removed. |
| FR-46 / FR-47 | Reopen if the technician cancels, close if the customer cancels. FR-47 removed. |
| FR-61 / FR-62 | Reviews need approval within 48 hours, rejections need a reason. FR-62 removed. |

## Choices made by the assistant (team should confirm)

48-hour quotation expiry and completion dispute window, weekly payouts, card and mobile wallet only,
no cancellation penalty, 99.5% availability, 4-hour restore and 15-minute data loss, 30-day deletion and
5-year payment records, password and upload limits.

## Diagrams

Updated to the new baseline. SRS 1.8 (Table 10) traces each revised FR to its use case and figures.
Diagrams are black and white only (team's instruction).
Added by the assistant (team should confirm): SMS Service and Time actors; the topic of Sequence Diagram 3
(administrator reports and account suspension); blocking a suspended account as an alternate flow of Log In.

## Open work

- Team review of the requirements and diagrams.
- Course brief: `12th Project Requirements.pdf` (project root). Still missing from it: working UI/UX prototype,
  PPT presentation, and the section 9 quality assurance report (needs a real ARTA / Smells run with screenshots).
- Team Contributions (Conclusion) lists only requirement authorship; add the other work each member did.
