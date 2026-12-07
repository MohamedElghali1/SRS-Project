# HMSP SRS project

University project (AASTMT, CSE3101 Software Requirements and Specifications, Eng. Anas Ahmed).
Deliverable: an SRS document with diagrams for the **Home Maintenance Service Platform (HMSP)**,
a web marketplace connecting customers with home maintenance technicians.

Team: MohamedElghali Elrasheed 241012821, Mohamed Mustafa 241017350, Ali Esam 241006993.

## Folder rules

| Folder | Owner | Assistant may |
|---|---|---|
| `Pre-finished SRS/`, `Final Diagrams/`, `Final SRS/`, `Inspirational SRS/`, `Section Docs/` | Team | read only |
| `Generated SRS/`, `Generated Diagrams/`, `Generated Context/`, project root | Assistant | write |

## Read these first (cheaper than the binaries)

All in `Generated Context/`:
- `HMSP_SRS_v1.3.md`: the team's existing SRS text
- `team_notes.md`: open work, resolution decisions, added requirements
- `Fitness_Platform_Final_SRS.md`: the sample whose structure and look we copy exactly
- `team_diagrams.md`: what the team drew and what is wrong with it
- `section_*.md`: notation rules from the course slides, one per diagram

Knowledge graph: `graphify-out/` (`graphify query "<question>"`).

## Rules for content

- Follow the sample's section order; fill what it left unfinished (context diagram, DFD).
- Diagrams follow the course slide notation. Use the team's own labels where they exist.
- Terms: Guest, Customer, Technician, Administrator, Registered User, Booking, Quotation, Service Request.
- Requirements use "shall". Original IDs are FR-01 to FR-69, revised IDs FR-01 to FR-45.
- A change to requirements must be carried into the matrices, mapping table and diagrams.

## Rebuild

```powershell
python "Generated SRS\build\build.py"
```

Re-renders changed diagrams into `Generated Diagrams/png/` (draw.io viewer in headless Edge, needs internet), writes
`Generated SRS/HMSP_SRS_Final.docx`, then updates the contents page and exports the PDF with Word.
Diagrams are edited directly in `Generated Diagrams/*.drawio`; the text lives in `Generated SRS/build/content.py`.
No pip packages needed.
