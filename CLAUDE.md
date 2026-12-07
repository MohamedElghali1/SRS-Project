# HMSP SRS project

University project (AASTMT, CSE3101 Software Requirements and Specifications, Eng. Anas Ahmed).
Deliverable: an SRS document with diagrams for the **Home Maintenance Service Platform (HMSP)**,
a web marketplace connecting customers with home maintenance technicians.

Team: MohamedElghali Elrasheed 241012821, Mohamed Mustafa 241017350, Ali Esam 241006993.

**The lecturer's brief, `Generated Context/project_requirements.md`, is the most important file.** It also asks for a
PPT presentation, a UI/UX prototype and a smell-detection report inside the document.

## How to work here

- Ponytail mode (level full) in every session and subagent until the user says "stop ponytail".
- The team's `Generated SRS/build/` is the base: do not overwrite their changes; additions are layered on top in `v3/`.
- Add new work in "Generated" folders and keep the old versions so the team can compare.
- The prototype comes last, after the SRS is final. Draft for 45 requirements: `Generated Prototype/draft_45fr.html`;
  then replace the placeholder in section 1.9 and the Prototype slide.
- Never invent smells or results.

## Folder rules

| Folder | Owner | Assistant may |
|---|---|---|
| `Pre-finished SRS/`, `Final Diagrams/`, `Final SRS/`, `Inspirational SRS/`, `Section Docs/` | Team | read only |
| Every `Generated …/` folder and the project root | Assistant | write |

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

## v4: the simple version (team's latest instruction)

The team asked to simplify the project to the level of the sample: 30 original requirements (10 per member), 22 revised,
11 NFRs, no Guest or Time actor, Administrator on the right of the use case diagram, three sequence diagrams without phase title bars (the first in two parts), the activity
diagram showing the normal route plus two detailed ones (technician approval, booking and payment), unnumbered messages, and the team's leak sensor state diagram.
Text: `Generated SRS/v4/build/content.py`; diagrams: `Generated Diagrams/v4/`. It replaces the counts and the Guest term
above. The document follows the lecturer's five chapters (Introduction, System Analysis, System Design, Implementation and
Testing, Conclusion), with a 3-4 line description after each diagram and the main sequence both full and divided.
The Django showcase of the 22 requirements is `Generated App/` (see its README; no security, for
Vercel). Chapter 4.1 describes it with screenshots (`Generated SRS/v4/build/shots.py` retakes them). The v4 deck follows the lecturer's slide order
(`Generated Presentation/v4/record_demo.py`, then `build_deck_v4.py`). v3, the old deck and the
prototypes still describe 45. Wording fixes and tool verdicts: `Generated SRS/v4/build/extra.py`. After a requirement
change, run `run_arta.py v4` and `run_vale.py v4` (results in `Generated QA/v4/`) and retake the two `*_report.png`.

```powershell
python "Generated SRS\v4\build\build_v4.py"
```

## Rebuild

```powershell
python "Generated SRS\build\build.py"
```

Re-renders changed diagrams into `Generated Diagrams/png/` (draw.io viewer in headless Edge, needs internet), writes
`Generated SRS/HMSP_SRS_Final.docx`, then updates the contents page and exports the PDF with Word.
Diagrams are edited directly in `Generated Diagrams/*.drawio`; the text lives in `Generated SRS/build/content.py`.
No pip packages needed.

### v3: team's 45-requirement document plus the quality report

Run in this order after a requirement changes (the first two only then; they need `Generated QA/.venv`, `arta/` and
`vale/`, which are not in git):

```powershell
& "Generated QA\.venv\Scripts\python.exe" -I "Generated QA\run_arta.py"
```

```powershell
& "Generated QA\.venv\Scripts\python.exe" -I "Generated QA\run_vale.py"
```

```powershell
python "Generated SRS\v3\build\build_v3.py"
```

```powershell
python "Generated Presentation\build_deck.py"
```

- Wording fixes and the True/False Positive verdicts live in `Generated SRS/v3/build/extra.py`.
- `Generated Diagrams/v3/` holds corrected copies of the class and two sequence diagrams. They do **not** follow later
  edits to the team's originals; repeat the edit or delete the copy.
- The tool-report screenshots (`Generated QA/*_report.png`) are not retaken by these scripts.
