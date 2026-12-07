# Diagrams the team already drew (`Final Diagrams/`, read-only for the assistant)

| File | Content | Used in SRS | Issues found |
|---|---|---|---|
| NewUseCase.drawio | Guest, Customer, Technician, Administrator and their use cases | Replaced by `01_use_case.drawio`, two tabs (Figures 1, 2) | No actor relationships; "Log In and Log Out" drawn three times; no Payment Gateway or Email Service; association lines stop short of the actors; no password reset, category browsing, complaint handling, earnings |
| context.drawio | HMSP with Guest, Customer, Technician, Administrator | Replaced by `02_context.drawio` (Figure 3) | No Payment Gateway, Email Service or leak sensor; Guest labels overlap the box; page tab is named "Leak Sensor Device - State Diagram" |
| SequenceDiagram1.drawio | Login, create request, notify technicians, quotations, accept quotation | Redrawn and extended to the whole main route in `03_sequence_booking.drawio`, two tabs (Figures 4, 5) | Notification messages drawn dashed (reply style); course slides draw asynchronous messages solid with an open head |
| leak_sensor_state_diagram.drawio | idle, Leak Detected, Valve Closed, Request Sent, Awaiting Technician, Maintenance Mode, Resolved, Offline/Fault | `05_state_machine.drawio` (Figure 8): same states, "idle" capitalised, wording matched to the SRS | "reconnected" line runs through the Leak Detected box |

All generated files are in `Generated Diagrams/` and are black and white only.
Made by the assistant with no team original: `09_sequence_complaint` (Figure 6), `10_sequence_admin` (Figure 7),
`06_data_flow` (Figure 9), `07_activity` (Figure 10), `08_class` (Figure 11).
`11_state_booking.drawio` is kept but left out of the SRS (team's instruction).
