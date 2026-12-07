# Diagrams the team already drew (`Final Diagrams/`, read-only for the assistant)

| File | Content | Used in SRS | Issues found |
|---|---|---|---|
| NewUseCase.drawio | Guest, Customer, Technician, Administrator and their use cases | Replaced by `Generated Diagrams/01_use_case.drawio` | No actor relationships; "Log In and Log Out" drawn three times; no Payment Gateway or Email Service; association lines stop short of the actors; no password reset, category browsing, complaint handling, earnings |
| context.drawio | HMSP with Guest, Customer, Technician, Administrator | Replaced by `Generated Diagrams/02_context.drawio` (same layout and labels) | No Payment Gateway, Email Service or leak sensor; Guest labels overlap the box; page tab is named "Leak Sensor Device - State Diagram" |
| SequenceDiagram1.drawio | Login, create request, notify technicians, quotations, accept quotation | Copy `Generated Diagrams/03_sequence_booking.drawio` (Figure 3): notifications solid, activation bars added, actor names moved below figures | Notification messages drawn dashed (reply style); course slides draw asynchronous messages solid with an open head |
| leak_sensor_state_diagram.drawio | idle, Leak Detected, Valve Closed, Request Sent, Awaiting Technician, Maintenance Mode, Resolved, Offline/Fault | Layout-only copy `Generated Diagrams/05_state_machine.drawio` (Figure 5) | "reconnected" line runs through the Leak Detected box |
