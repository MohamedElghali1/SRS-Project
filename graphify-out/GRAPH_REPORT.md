# Graph Report - Project  (2026-12-07)

## Corpus Check
- Corpus is ~3,692 words - fits in a single context window. You may not need a graph.

## Summary
- 135 nodes · 181 edges · 12 communities
- Extraction: 80% EXTRACTED · 20% INFERRED · 0% AMBIGUOUS · INFERRED: 37 edges (avg confidence: 0.89)
- Token cost: 134,884 input · 0 output

## Community Hubs (Navigation)
- Project Guide and Course Rules
- Platform and Technician Role
- Revised Baseline and Customer
- Team Diagrams and Sequence
- Sample Structure and Matrices
- Team Draft SRS and NFRs
- Conflict Resolution Decisions
- Notifications and Leak Sensor
- Request Dispatch
- Use Case and Class Notation
- Login and Account Security
- Registration Overlap

## God Nodes (most connected - your core abstractions)
1. `HMSP SRS Project Guide (CLAUDE.md)` - 17 edges
2. `HMSP SRS v1.3 (Team Draft)` - 13 edges
3. `Revised Baseline FR-01 to FR-31` - 13 edges
4. `Customer` - 11 edges
5. `Home Maintenance Service Platform (HMSP)` - 8 edges
6. `Sample SRS Section Order` - 7 edges
7. `Technician` - 7 edges
8. `Course Rules for Requirements` - 7 edges
9. `context.drawio (Team Context Diagram)` - 6 edges
10. `leak_sensor_state_diagram.drawio` - 6 edges

## Surprising Connections (you probably didn't know these)
- `HMSP SRS Project Guide (CLAUDE.md)` --references--> `Home Maintenance Service Platform (HMSP)`  [EXTRACTED]
  CLAUDE.md → Generated Context/HMSP_SRS_v1.3.md
- `HMSP SRS Project Guide (CLAUDE.md)` --references--> `HMSP SRS v1.3 (Team Draft)`  [EXTRACTED]
  CLAUDE.md → Generated Context/HMSP_SRS_v1.3.md
- `HMSP SRS Project Guide (CLAUDE.md)` --references--> `Class Diagram Notation`  [EXTRACTED]
  CLAUDE.md → Generated Context/section_class_diagram.md
- `HMSP SRS Project Guide (CLAUDE.md)` --references--> `Sequence Diagram Notation`  [EXTRACTED]
  CLAUDE.md → Generated Context/section_sequence_diagram.md
- `HMSP SRS Project Guide (CLAUDE.md)` --references--> `State Machine Diagram Notation`  [EXTRACTED]
  CLAUDE.md → Generated Context/section_state_machine_diagram.md

## Hyperedges (group relationships)
- **Course Slide Notation Rules for the Eight SRS Diagrams** — generated_context_section_use_case_diagram_notation, generated_context_section_context_diagram_notation, generated_context_section_sequence_diagram_notation, generated_context_section_state_machine_diagram_notation, generated_context_section_data_flow_diagram_notation, generated_context_section_activity_diagram_notation, generated_context_section_class_diagram_notation [EXTRACTED 1.00]
- **Job Lifecycle from Service Request to Review** — generated_context_hmsp_srs_v1_3_fr_02, generated_context_hmsp_srs_v1_3_fr_20, generated_context_hmsp_srs_v1_3_fr_13, generated_context_hmsp_srs_v1_3_fr_05, generated_context_hmsp_srs_v1_3_fr_27, generated_context_hmsp_srs_v1_3_fr_03, generated_context_hmsp_srs_v1_3_fr_15 [INFERRED 0.85]
- **Requirements Conflict Resolution Pipeline** — generated_context_hmsp_srs_v1_3_interaction_matrix, generated_context_team_notes_resolution_decisions, generated_context_fitness_platform_final_srs_matrix_after_resolution, generated_context_team_notes_revised_baseline [INFERRED 0.95]

## Communities (12 total, 0 thin omitted)

### Community 0 - "Project Guide and Course Rules"
Cohesion: 0.13
Nodes (17): SRS Build Pipeline (build.py), CSE3101 Software Requirements and Specifications (AASTMT), Eng. Anas Ahmed (Course Supervisor), HMSP SRS Project Guide (CLAUDE.md), Sample Formatting Conventions, Fitness Platform Final SRS (Sample to Copy), Unfinished Sample Sections (Context Diagram, DFD, numbering gap), Decision Node (diamond) (+9 more)

### Community 1 - "Platform and Technician Role"
Cohesion: 0.12
Nodes (18): Administrator, FR-07 (v1.3) Mark job as finished, FR-10 (v1.3) Select offered service categories, FR-11 (v1.3) Role-based access restriction, FR-16 (v1.3) Upload ID for technician verification, FR-23 (v1.3) Edit provided services list, Government / Regulators, Guest (+10 more)

### Community 2 - "Revised Baseline and Customer"
Cohesion: 0.17
Nodes (17): Customer, FR-04 (v1.3) Edit customer profile, FR-05 (v1.3) Accept quotation to create booking, FR-13 (v1.3) View quotations sorted by price, FR-14 (v1.3) Manage saved addresses, FR-15 (v1.3) Rate and review technician, FR-26 (v1.3) Compare quotations by price and rating, FR-29 (v1.3) Send complaint about booking (+9 more)

### Community 3 - "Team Diagrams and Sequence"
Cohesion: 0.18
Nodes (13): External Entity (context diagram), Alt Frame with Guards, Asynchronous Message (solid line, open head), Sequence Diagram Notation, 01_use_case.drawio (Generated), 02_context.drawio (Generated), context.drawio (Team Context Diagram), Email Service (External Entity) (+5 more)

### Community 4 - "Sample Structure and Matrices"
Cohesion: 0.17
Nodes (10): Standard Terms (Guest, Customer, Technician, Booking, Quotation, Service Request), 1.4 Resolution of Conflicts and Overlaps, Interaction Matrix Coding (1 conflict, 1000 overlap, 0 independent), 1.5 Interaction Matrix After Resolution, Sample SRS Section Order, 1.7 UML Diagrams Section, 1.6 Updated Functional Requirements, Interaction Matrix 30x30 (Before Resolution) (+2 more)

### Community 5 - "Team Draft SRS and NFRs"
Cohesion: 0.18
Nodes (11): Ali Esam (241006993), Mohamed Mustafa (241017350), MohamedElghali Elrasheed (241012821), NFR-01 Page load under 3 seconds, NFR-04 99% monthly availability, NFR-05 Daily database backup, NFR-06 500 concurrent users, NFR-08 Arabic and English support (+3 more)

### Community 6 - "Conflict Resolution Decisions"
Cohesion: 0.24
Nodes (9): Conflict 3: Cancellation (FR-09 vs FR-17), Conflict 1: Payment Timing (FR-03 vs FR-24), FR-03 (v1.3) Payment only after job completed, FR-09 (v1.3) No cancel after technician starts traveling, FR-17 (v1.3) Cancel booking at any time, FR-21 (v1.3) Track booking status, FR-24 (v1.3) Full payment before job starts, FR-27 (v1.3) Update job status (On the Way, In Progress, Completed) (+1 more)

### Community 7 - "Notifications and Leak Sensor"
Cohesion: 0.22
Nodes (8): Conflict 4: Notification Delivery (FR-12 vs FR-19), FR-12 (v1.3) Separate notification per event, FR-19 (v1.3) Hourly notification email digest, State Machine Diagram Notation, State entry/do/exit Actions and Composite States, 05_state_machine.drawio (Generated, Figure 5), leak_sensor_state_diagram.drawio, Revised FR-11 Notifications

### Community 8 - "Request Dispatch"
Cohesion: 0.25
Nodes (8): Conflict 2: Request Dispatch (FR-06 vs FR-20), FR-02 (v1.3) Create service request, FR-06 (v1.3) Send request to all technicians in category, FR-20 (v1.3) Send request to free technicians in area, FR-22 (v1.3) Attach photos to service request, NFR-07 Create a request in under 3 minutes, Added Requirement: Leak Sensor Service Request, Added Requirement: Service Areas and Availability

### Community 9 - "Use Case and Class Notation"
Cohesion: 0.25
Nodes (8): Aggregation (part survives the whole), Composition (part dies with the whole), Class Generalization, Class Diagram Notation, Actor Generalization, Extend Relationship (optional step), Include Relationship (required step), Use Case Diagram Notation

### Community 10 - "Login and Account Security"
Cohesion: 0.40
Nodes (5): FR-01 (v1.3) Log in and log out, FR-25 (v1.3) Block suspended account login, FR-28 (v1.3) Reset password by email link, NFR-02 Hashed passwords and HTTPS, Added Requirement: Manage User Accounts

### Community 11 - "Registration Overlap"
Cohesion: 0.67
Nodes (3): FR-08 (v1.3) Register as Customer or Technician, FR-18 (v1.3) Unique email and phone check, Overlap 3: Registration Uniqueness (FR-08, FR-18)

## Knowledge Gaps
- **42 isolated node(s):** `Standard Terms (Guest, Customer, Technician, Booking, Quotation, Service Request)`, `SRS Build Pipeline (build.py)`, `Sample Formatting Conventions`, `1.4 Resolution of Conflicts and Overlaps`, `1.7 UML Diagrams Section` (+37 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 45 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `HMSP SRS Project Guide (CLAUDE.md)` connect `Project Guide and Course Rules` to `Platform and Technician Role`, `Team Diagrams and Sequence`, `Sample Structure and Matrices`, `Team Draft SRS and NFRs`, `Notifications and Leak Sensor`, `Use Case and Class Notation`?**
  _High betweenness centrality (0.526) - this node is a cross-community bridge._
- **What connects `Standard Terms (Guest, Customer, Technician, Booking, Quotation, Service Request)`, `SRS Build Pipeline (build.py)`, `Sample Formatting Conventions` to the rest of the system?**
  _42 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Project Guide and Course Rules` be split into smaller, more focused modules?**
  _Cohesion score 0.12631578947368421 - nodes in this community are weakly interconnected._
- **Why does `Home Maintenance Service Platform (HMSP)` connect `Platform and Technician Role` to `Project Guide and Course Rules`, `Revised Baseline and Customer`, `Team Draft SRS and NFRs`?**
  _High betweenness centrality (0.264) - this node is a cross-community bridge._
- **Should `Platform and Technician Role` be split into smaller, more focused modules?**
  _Cohesion score 0.12418300653594772 - nodes in this community are weakly interconnected._
- **Why does `Revised Baseline FR-01 to FR-31` connect `Revised Baseline and Customer` to `Platform and Technician Role`, `Sample Structure and Matrices`, `Notifications and Leak Sensor`, `Request Dispatch`, `Login and Account Security`?**
  _High betweenness centrality (0.181) - this node is a cross-community bridge._