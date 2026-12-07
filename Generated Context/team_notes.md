# Team notes and open work

Source: `Pre-finished SRS/notes.txt`

1. still need actors relationship
2. solution for conflict+overlapping + new functional req + interaction matrix after

## How each note is closed

| Note | Closed by |
|---|---|
| Actors relationship | Actor Relationships table in the SRS, plus actor generalization in Figure 1 (Registered User generalizes Customer, Technician, Administrator) |
| Solution for conflicts and overlaps | SRS 1.4 |
| New functional requirements | SRS 1.6 |
| Interaction matrix after | SRS 1.5 |

## Resolution decisions

| Pair | Decision |
|---|---|
| FR-03 / FR-24 | Pay only after Completed. FR-24 removed. |
| FR-06 / FR-20 | Only approved technicians in the area who are free. FR-06 removed. |
| FR-09 / FR-17 | Cancel allowed until On the Way. FR-17 removed. |
| FR-12 / FR-19 | Immediate notification per event. FR-19 removed. |
| FR-04+14, FR-07+27, FR-08+18, FR-10+23, FR-13+26 | Merged under the lower ID. |
| FR-21 / FR-27 | Kept separate: technician writes status, customer reads it. |

Numbering rule: a conflict keeps the winning requirement, an overlap is merged under the lower ID, then renumber in order. Result: notifications = revised FR-11, which matches the reference inside the team's leak sensor state diagram.

## Gaps found in v1.3 and added to the revised baseline (team should confirm)

The project overview and end-user table promise these, but no requirement covered them:
submit quotation, service areas and availability, earnings and reviews, verify technician,
manage user accounts, manage categories, handle complaints, approve review, view reports,
and the leak sensor request (drawn in the team's state diagram, absent from v1.3).
Revised baseline: 21 consolidated + 10 added = 31.
