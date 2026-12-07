# HMSP team guide

Read this once and you can answer questions about any part of the project, not only your own.

Course: CSE3101 Software Requirements and Specifications, Eng. Anas Ahmed.
Team: MohamedElghali Elrasheed (241012821), Mohamed Mustafa (241017350), Ali Esam (241006993).

**Contents:** [1. The idea](#1-the-idea) · [2. What we submit](#2-what-we-submit) · [3. People](#3-actors-stakeholders-and-terms) ·
[4. Requirements](#4-the-requirements) · [5. Conflicts and overlaps](#5-conflicts-and-overlaps) · [6. Diagrams](#6-the-diagrams) ·
[7. The app](#7-the-app) · [8. Smell detection](#8-smell-detection-and-quality-checks) · [9. Files](#9-where-everything-is) ·
[10. Not finished](#10-what-is-not-finished) · [11. Questions](#11-questions-you-may-be-asked)

---

## 1. The idea

**Home Maintenance Service Platform (HMSP)** is a website that connects customers with home maintenance technicians.

**Problem:** people find a technician through friends or a sticker with a phone number. They cannot compare prices,
check who is coming or keep a record. Technicians find it hard to reach new customers.

**The main story** (learn this, almost everything hangs on it):

1. A customer posts a **service request** (category, description, address, date, optional photo).
2. The system sends it to **approved technicians of that category**.
3. Technicians send **quotations** (a price).
4. The customer compares them by price and rating and accepts one. This creates a **booking** with status **Booked**.
5. The technician moves it to **On the Way → In Progress → Completed**.
6. The customer **pays** by card and **rates and reviews** the technician.

Around the story: technician approval by ID, complaints, notifications, category and account management, and an
optional **leak sensor** that posts a plumbing request by itself.

**In scope:** the points above. **Out of scope:** mobile apps, cash payment, chat, live location tracking and building
the sensor hardware.

**Goal:** help customers find a trusted technician at a clear price, and give technicians steady work.

## 2. What we submit

The lecturer asks for five things, and says **each member must have a clear contribution**.

| Deliverable | State |
|---|---|
| SRS document | Done: `Generated SRS/v4/HMSP_SRS_v4.docx` and `.pdf` |
| Diagrams | Done: `Generated Diagrams/v4/`, also inside the SRS |
| Working UI/UX prototype | Done: `Generated App/`, shown in chapter 4.1 |
| Smell detection report | Done: chapter 4.2 |
| PPT presentation | Done: `Generated Presentation/v4/HMSP_Presentation_v4.pptx`, with the demo video |

The SRS has five chapters: 1 Introduction, 2 System Analysis, 3 System Design, 4 Implementation and Testing,
5 Conclusion.

## 3. Actors, stakeholders and terms

| Actor | What they do |
|---|---|
| Customer | Posts requests, accepts quotations, tracks, pays, rates, complains |
| Technician | Uploads an ID, sends quotations, updates the booking status |
| Administrator | Approves technicians, manages categories and accounts, resolves complaints |
| Payment Gateway | External system that approves or declines a card payment |
| Leak Sensor Device | External device that reports a leak |

**Stakeholders** (anyone with an interest, not only users): customers, technicians, platform owner, administrators,
government (personal data law).

There is **no Guest and no Time actor** in this version.

| Term | Meaning |
|---|---|
| Service Request | The work a customer asks for |
| Quotation | A technician's price for a request |
| Booking | Created when a quotation is accepted |
| Registered user | A customer, technician or administrator with an account |

Booking statuses: **Booked, On the Way, In Progress, Completed**. A booking can also be cancelled, only while Booked.

## 4. The requirements

We started with **30 functional requirements** (10 per member), found problems, and ended with **22**.
There are also **11 non-functional requirements**.

A **functional** requirement says what the system does. A **non-functional** one says how well it does it
(speed, security and so on). All of ours use the word **shall**.

### 4.1 Who wrote what (original IDs)

| Member | Original requirement IDs |
|---|---|
| MohamedElghali Elrasheed | 3, 6, 10, 17, 19, 20, 23, 24, 25, 26 |
| Mohamed Mustafa | 2, 4, 8, 9, 12, 13, 18, 21, 27, 30 |
| Ali Esam | 1, 5, 7, 11, 14, 15, 16, 22, 28, 29 |

### 4.2 The 22 final functional requirements

"Was" is the original ID. Use it to find which ones you wrote. Merged originals are shown with a plus.

| ID | Was | Name | The system shall… | App |
|---|---|---|---|---|
| FR-01 | 1 | Create Account | let a customer or technician create an account with a unique email | Sign up |
| FR-02 | 2 | Log In and Log Out | let a registered user log in and out | Log in |
| FR-03 | 3 | Edit Profile | let a customer edit name, phone and address | Profile |
| FR-04 | 4 | Browse Service Categories | let a customer browse the categories | Home |
| FR-05 | 5+6 | Create Service Request | let a customer create a request with category, description, address, date and optional photo | Post a request |
| FR-06 | 8 | Send Request to Technicians | send a request only to approved technicians of its category | Automatic |
| FR-07 | 9 | Submit Quotation | let an approved technician submit a quotation with a price | Request page |
| FR-08 | 10+11 | Compare Quotations | let a customer view quotations and compare them by price and rating | Request page |
| FR-09 | 12 | Accept Quotation | let a customer accept one quotation, and create a Booked booking from it | Request page |
| FR-10 | 13+14 | Update Booking Status | let the booking's technician set On the Way, In Progress, Completed, in that order | Booking page |
| FR-11 | 15 | Track Booking | let a customer see the booking status | Booking page |
| FR-12 | 17 | Cancel Booking | let a customer cancel only while the booking is Booked | Booking page |
| FR-13 | 19+20 | Pay for Booking | let a customer pay the quotation price by card through the Payment Gateway after Completed | Booking page |
| FR-14 | 21+22 | Rate and Review | let a customer rate 1 to 5 and review after Completed | Booking page |
| FR-15 | 23 | Send Notifications | notify both sides when a booking is created, cancelled or changes status | Notifications |
| FR-16 | 24 | Send Complaint | let a customer complain about a booking | Booking page |
| FR-17 | 25 | Upload ID | require a technician to choose a category and upload an ID before approval | Technician page |
| FR-18 | 26 | Approve Technician | let an administrator approve or reject after checking the ID | Admin dashboard |
| FR-19 | 27 | Manage Categories | let an administrator add, edit and remove categories | Admin dashboard |
| FR-20 | 28 | Manage User Accounts | let an administrator suspend and reactivate accounts; suspended accounts cannot log in | Admin dashboard |
| FR-21 | 29 | Handle Complaints | let an administrator view and resolve complaints | Admin dashboard |
| FR-22 | 30 | Report Leak | create a plumbing request for the customer's address, dated that day, when the sensor detects a leak | Leak button |

### 4.3 The 11 non-functional requirements

| ID | Quality | Requirement | In the demo? |
|---|---|---|---|
| NFR-01 | Performance | Each page loads within 3 s with 500 users at once | Not measured |
| NFR-02 | Availability | Available 99% of each month | Not measured |
| NFR-03 | Scalability | Supports 500 users at once | Not measured |
| NFR-04 | Security | Passwords hashed, all data over HTTPS | Security left out on purpose |
| NFR-05 | Usability | A new customer creates a request within 3 minutes | Not tested with users |
| NFR-06 | Reliability | Database backed up daily | Not built |
| NFR-07 | Privacy | Personal data handled under Egyptian Law 151 of 2020 | Not covered, use fake data |
| NFR-08 | Portability | Runs in Chrome, Edge, Firefox on phones and computers | Not tested on all of them |
| NFR-09 | Localization | Pages in Arabic and English | English only |
| NFR-10 | Maintainability | Payment code in a separate module | Yes, `market/payments.py` |
| NFR-11 | Interoperability | JSON with the Payment Gateway and leak sensor | Sensor accepts JSON; gateway is simulated |

## 5. Conflicts and overlaps

A **conflict** means two requirements cannot both be true. An **overlap** means they repeat the same thing.
In the **interaction matrix** every requirement is compared with every other one: `1` = conflict, `1000` = overlap,
`0` = independent.

**3 conflicts** (one requirement removed from each pair):

| Pair | Problem | Decision | Why it makes sense |
|---|---|---|---|
| 7 / 8 | Send to all technicians, or only matching ones | Keep 8 | Technicians only get work they can do |
| 16 / 17 | Cancel any time, or not after On the Way | Keep 17 | The technician is already travelling |
| 18 / 19 | Pay before the work, or after | Keep 19 | The customer pays for finished work |

The "why" column is a suggested explanation for questions; the SRS records the decision itself.

**6 overlaps:**

| Pair | Decision |
|---|---|
| 5 / 6 | Photo is an optional part of the request: merged |
| 9 / 10 | "Price" and "quotation" are the same thing: one term used, both kept |
| 10 / 11 | Viewing and comparing is one screen: merged |
| 13 / 14 | "Finished" and "Completed" are the same status: merged |
| 19 / 20 | When to pay and how to pay are one action: merged |
| 21 / 22 | Rating and review are given together: merged |

**The count:** 30 − 3 removed − 5 merged = **22**. Six overlaps give only five merges because 9/10 was solved by
wording. The 22 were checked again: 231 pairs, no conflict or overlap left.

## 6. The diagrams

All are `.drawio` files in `Generated Diagrams/v4/` (open at app.diagrams.net).

### 6.1 Use case diagram (`01_use_case`)

Shows **who can do what**. Stick figures are actors, ovals are use cases, the box is the system boundary.
Administrator is on the right side.

- **«include»** = always happens. Create Service Request and Report Leak include Send Request to Technicians.
  Accept Quotation, Update Booking Status and Cancel Booking include Send Notification.
- **«extend»** = optional. Attach Photo extends Create Service Request.

### 6.2 Sequence diagrams

Show **messages between participants in time order**, read top to bottom.

| File | Scenario |
|---|---|
| `04_sequence_full` | The whole main story in one diagram |
| `03_sequence_booking` (two pages) | The same story split: request to booking, then booking to review |
| `09_sequence_complaint` | Customer complains, administrator reads the booking and records a decision |
| `10_sequence_admin` | Administrator approves or rejects a technician, and may suspend an account |

Messages are not numbered and there are no phase title bars (our choice, to keep them simple).

### 6.3 Activity diagrams

Show **the workflow**: actions, decisions (diamonds) and parallel work (bars).

| File | Flow |
|---|---|
| `07_activity` | Normal route from log in to review; status updates and tracking happen in parallel |
| `11_activity_approval` | Technician registers, picks a category, uploads ID, is approved or rejected |
| `12_activity_booking` | Cancel while Booked, or go through the statuses, pay (repeat if declined), review |

### 6.4 State machine (`05_state_machine`)

Shows **the states of one object**, here the leak sensor.

Idle → (moisture detected) → Leak Detected, 3 s confirmation → (leak confirmed) → Valve Closed, alarm →
Request Sent → (quotation accepted) → Awaiting Technician → (job starts) → Maintenance Mode → (job completed) →
Resolved, valve opens → Idle.

Other paths: false alarm returns from Valve Closed to Idle; a lost connection leads to Offline / Fault, where the
local alarm still works.

The valve and alarm are **device behaviour**. The app only does the "create a plumbing request" part (FR-22).

### 6.5 Context diagram (`02_context`)

The **whole system as one process** with the five external entities and the data going in and out.
No data stores here.

### 6.6 Data flow diagram, level 1 (`06_data_flow`)

Opens that one process into four:

| Process | Handles |
|---|---|
| 1.0 Manage Accounts | Account details, ID documents |
| 2.0 Manage Requests | Requests, quotations, leak alerts |
| 3.0 Manage Bookings | Bookings, status, payment, review |
| 4.0 Administer Platform | Complaints, approvals, account status |

Data stores: D1 Users, D2 Requests, D3 Bookings (drawn twice to avoid crossing lines).
**Balancing rule:** every data flow of the context diagram must appear in the DFD. Ours do.

### 6.7 Class diagram (`08_class`)

The **structure**: classes with attributes, operations and relationships.

- Customer, Technician and Administrator **inherit** from User.
- A ServiceRequest receives many Quotations; an accepted one becomes a Booking.
- A Booking has at most one Payment and one Review.
- Other classes: ServiceCategory, Complaint, LeakSensor, and a «control» System class that receives the main operations.

## 7. The app

A Django website, styled after Upwork, showing all 22 functional requirements.
**It is a demo:** no real security, no real money. Do not type real personal data.

### 7.1 Run it on your computer

You need Python. In a terminal, go into the `Generated App` folder, then:

```powershell
pip install -r requirements.txt
```

```powershell
python manage.py runserver
```

Open http://127.0.0.1:8000. The database and demo data are created on first start.
To reset, stop the server and delete `db.sqlite3`.

### 7.2 Accounts

| Username | Password | Who |
|---|---|---|
| `admin` | `admin` | Administrator |
| `sara` | `demo` | Customer with an open request and two quotations |
| `omar`, `youssef` | `demo` | Plumbing technicians |
| `mona`, `karim` | `demo` | Electrical and air conditioning technicians |
| `hany` | `demo` | Technician waiting for approval |

The login page has one-click buttons for sara, omar and admin.

### 7.3 Demo script (about 5 minutes)

Logging in as another user logs you out of the first. Use a second private window to keep two open.

1. **Home page:** show the categories (FR-04).
2. **sara:** open the kitchen sink request, sort by price and rating, accept a quotation (FR-08, 09).
3. **That technician** (omar or youssef): open the booking, mark On the Way, In Progress, Completed (FR-10).
4. **sara:** open Notifications (FR-15). In the booking, pay with `4000 0000 0000 0002` to show a decline, then with
   `4242 4242 4242 4242` (FR-13). Rate and review (FR-14). Send a complaint under "Report a problem" (FR-16).
5. **admin:** approve hany, resolve the complaint, show categories and suspend/reactivate (FR-18 to 21).
6. **sara:** press "Simulate leak sensor" (FR-22).

### 7.4 How it is built

| File | What is in it |
|---|---|
| `market/models.py` | The data: User, Category, ServiceRequest, Quotation, Booking, Complaint, Notification |
| `market/views.py` | The logic; comments mark the main requirement numbers |
| `market/payments.py` | Simulated gateway: a card ending `0002` is declined |
| `market/seed.py` | The demo data |
| `market/tests.py` | Automated tests (`python manage.py test market`) |
| `templates/`, `static/style.css` | The pages and their look |
| `hmsp/` | Django settings and the list of addresses |

One difference from the class diagram: in the code, **Payment and Review are fields of Booking**, not separate classes,
because a booking has at most one of each.

### 7.5 Putting it online

It is live at **https://hmsp-demo.vercel.app** (public: do not type real data). A push to GitHub does not update it;
the owner of the Vercel account redeploys with `npx vercel deploy --prod` inside `Generated App`.
On Vercel, new data disappears when the server restarts; demo accounts come back.

## 8. Smell detection and quality checks

A **requirement smell** is wording that makes a requirement unclear or hard to test, such as vague words or
pronouns that could mean two things.

**Tools:** **ARTA** (made for requirements) and **Vale** with write-good rules (a general writing checker, used as a
second opinion).

**Verdicts:** *True Positive* = real problem. *False Positive* = tool is wrong. *Partially Accurate* = partly right.
*False Negative* = a real problem the tool missed.

| List checked | Requirements | ARTA findings | Vale findings |
|---|---|---|---|
| Original (30 + 11) | 41 | 14 | 44 |
| Revised (22 + 11) | 33 | 9 | 37 |
| After fixes | 33 | 7 | 40 |

Vale's count is higher after the fixes than before them. Every remaining finding of both tools was judged a false
positive.

**Examples to remember:**

- **Real (ARTA):** "accept one quotation, **which** creates a booking". "Which" could mean the quotation or the
  accepting. Fixed in FR-09. On the revised list this was ARTA's only correct finding out of 9.
- **False (ARTA):** "On the **Way**" flagged as vague, but it is the name of a status.
- **False (Vale):** "**shall**" flagged as too wordy, although it is the standard requirement word.
- **Missed by both:** no unique email (FR-01), no amount to pay (FR-13), technicians never chose a category
  (FR-17), no load condition on page speed (NFR-01).

**Conclusion we give:** the tools are only a first filter for wording. The serious problems (conflicts, overlaps,
missing conditions, diagram mismatches) were found by reading.

**Cross-diagram consistency** was also checked: requirements, use case, activity, sequence, class, context, DFD, state
machine and UI. Examples of fixes: notifications added to Accept Quotation and Cancel Booking, category added to
technician upload, a suspended attribute added to the class diagram, and email added to sign-up.

**Two points are still open for the team to decide:**

1. FR-09 does not say what happens to the quotations that were not accepted.
2. NFR-04 holds two obligations (hashing and HTTPS) in one requirement.

## 9. Where everything is

Repository: https://github.com/MohamedElghali1/SRS-Project

| Path | What |
|---|---|
| `Generated SRS/v4/` | **The current SRS** |
| `Generated Diagrams/v4/` | **The current diagrams** |
| `Generated App/` | **The app** |
| `Generated QA/v4/` | Tool results, reports and screenshots |
| `Generated SRS/v4/build/content.py` | The SRS text, if something must change |
| `Generated SRS/v4/build/extra.py` | Wording fixes, tool verdicts and chapter 4 |
| `Pre-finished SRS/`, `Final SRS/`, `Final Diagrams/`, `Section Docs/` | The team's own earlier work |
| `Generated Presentation/v4/` | **The current slides and demo video** |
| `v3` folders, `Generated Presentation/HMSP_Presentation.pptx`, `Generated Prototype/` | **Old 45-requirement version. Do not present these** |

Rebuild the SRS after a text or diagram change (needs Microsoft Word):

```powershell
python "Generated SRS\v4\build\build_v4.py"
```

If you edit the Word file by hand, the next rebuild overwrites it. Change `content.py` instead, or stop rebuilding.
After a requirement changes, also update the matrices, mapping table, diagrams and the smell detection run.

## 10. What is not finished

- [ ] Everyone knows which slides they present
- [ ] Decide the two open points in section 8
- [ ] Everyone has run the app and rehearsed the demo script
- [ ] Arabic pages and daily backups (listed in the SRS as not built; only needed if the team wants them)

## 11. Questions you may be asked

**Why 30 then 22?** Each member wrote 10. We removed 3 conflicting requirements and merged 5 overlapping ones.

**Difference between conflict and overlap?** Conflict: both cannot be true. Overlap: the same thing twice.

**Difference between «include» and «extend»?** Include always happens. Extend is optional.

**Difference between context diagram and DFD?** The context diagram shows the system as one process with outside
entities. The level 1 DFD splits it into processes and data stores.

**Difference between activity and sequence diagrams?** Activity shows the steps of a workflow. Sequence shows who
sends which message to whom, in time order.

**Why is the leak sensor an actor?** It is outside the system and starts a use case by itself.

**Is the payment real?** No. The Payment Gateway is external and simulated in the demo.

**Is the app secure?** No. It is a showcase of the functional requirements. NFR-04 describes what a real system needs.

**Did you trust the smell tool?** No. We judged every finding, and found by hand the problems it missed.
