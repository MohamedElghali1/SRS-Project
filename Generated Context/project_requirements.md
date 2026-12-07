# 12th Project Requirements (lecturer's brief)

**This is the highest-priority source.** Where the sample SRS, the team notes or the draft disagree with it, this wins.
Converted from `12th Project Requirements.pdf` (8 pages).

## Objective

Each group selects a software system and prepares a complete SRS Project Document for it. The project should
demonstrate the practical application of **all topics and diagrams covered throughout the course**.

## Group

- 2 to 5 students.
- One software system, detailed enough to identify requirements, stakeholders, processes, interactions, data and behaviour.

## What is submitted

1. One complete **SRS Project Document**
2. The required **diagrams**
3. A **PPT presentation**
4. A **UI/UX implementation** (SW prototype)
5. A **report for the smell detection tool** (included in the final project documentation)

## Document sections

### 1. Introduction to the Software
Software/system name; purpose; problem it aims to solve; brief description of how it works; main features/services; scope.

### 2. Stakeholders & End-Users
Stakeholders; end-users; their roles and interaction with the system; their main needs or expectations.

### 3. Functional Requirements
What the system should do, including main functions and services to users. Written clearly and unambiguously.

### 4. Non-Functional Requirements
The NFRs relevant to the system (performance, security, usability, reliability, availability, scalability, maintainability, etc.).

### 5. Requirements Conflict & Overlap
Potential conflicts, overlapping or duplicated requirements, and inconsistent requirements. **Explain how they were resolved.**

### 6. Interaction Matrix
Relationships/interactions between the relevant **actors/users and system functions**.

### 7. System Diagrams
All diagrams covered in the course:

| # | Diagram | Must show |
|---|---|---|
| 7.1 | Context | The system as a whole and its interaction with external entities |
| 7.2 | Use Case | Actors, use cases, relationships, system boundary |
| 7.3 | Class | Classes, attributes, operations, relationships, multiplicity where applicable |
| 7.4 | Sequence | Interaction between system objects for selected scenarios/use cases |
| 7.5 | Activity | Workflow of selected system functions |
| 7.6 | State Machine | States and transitions of an important system object/entity |
| 7.7 | DFD | External entities, processes, data stores, data flows |

### 8. UI/UX Implementation
UI/UX for the main functions. It should:
- represent the main features in the Functional Requirements,
- include the main screens needed to demonstrate the system,
- give a clear and consistent user experience,
- be consistent with the identified end-users and their interactions,
- demonstrate the main user flows of the Use Case, Activity and Sequence diagrams.

Any suitable technology. Provide: screens for the main functions; navigation between them;
**a working prototype or implementation demonstrating the main functions** (underlined in red in the brief).

### 9. Requirements Documentation QA & Smell Detection (marked "New Project Requirement")

Assess the completed SRS with a **Requirements Smell Detection Tool (ARTA / Smells)**.

**9.1 Detection.** Run the tool on the documented functional and non-functional requirements. Issue types include
ambiguous, vague, incomplete, non-testable, inconsistent, redundant, and poorly structured (several functions in one).
Review each finding and decide whether it is a real problem.

**9.2 Evaluation.** Do not accept findings automatically. Classify each as **True Positive**, **False Positive** or
**Partially Accurate**. Also review manually for issues the tool missed (**False Negatives**). Use real examples from our documents.

**9.3 Cross-diagram consistency.** Verify that FRs, NFRs and diagrams describe the same concept, functionality and
business logic:
- FRs and Use Case diagram
- Requirements and Activity diagrams
- Use case scenarios and Sequence diagrams
- Class diagram and the objects/interactions in Sequence diagrams
- System processes and DFDs
- System states and State Machine diagrams
- Documented requirements and implemented UI/UX

Document any missing functionality, conflicting information, inconsistent terminology or differences.

**9.4 Corrective actions.** Review the smells; correct real issues; explain false positives; resolve requirement/diagram
inconsistencies; update the sections and diagrams. **Keep a record** of issues and actions.

**9.5 QA report** (dedicated report in the final documentation), containing:
1. Tool information: name and purpose
2. Analyzed documentation: what was submitted to the tool
3. Detection results: smells and categories
4. Results evaluation: True / False Positive / Partially Accurate
5. Missed issues
6. Inaccurate findings, with explanations
7. Corrective actions
8. Cross-diagram consistency results and resolutions
9. Overall tool evaluation: accuracy, usefulness, limitations, contribution

Must include **screenshots or other evidence** of the tool's execution and results, and real examples from the project
rather than general praise. The aim is to critically assess the tool and verify requirement quality independently.

## Important (closing notes of the brief)

- All requirements and diagrams describe the same software system.
- Diagrams are consistent with the requirements.
- The UI/UX reflects the FRs and the identified user interactions.
- Show the chain **Requirements → Diagrams → UI/UX**.
- **Each group member has a clear contribution.**
- Final submission: complete SRS Project Document, all required diagrams, and the SW prototype.
