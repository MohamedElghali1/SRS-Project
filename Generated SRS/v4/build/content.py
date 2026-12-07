# The simple version of the SRS (30 requirements before resolution, like the sample). Edit here, then run build_v4.py.
# DOC is the document from top to bottom. **double stars** make bold text.

from pathlib import Path
from xml.etree import ElementTree

TITLE = ['Home Maintenance', 'Service Platform']
HEADER = 'Home Maintenance Service Platform  |  Software Requirements Specification'
ACADEMY = ['Arab Academy for Science, Technology & Maritime Transport',
           'College of Computing and Information Technology',
           'Software Requirements Engineering']
TEAM = ['MohamedElghali Elrasheed SE4  |  241012821',
        'Mohamed Mustafa SE4  |  241017350',
        'Ali Esam SE4  |  241006993']
SUPERVISOR = 'Eng. Anas Ahmed'
AUTHORS = 'MohamedElghali Elrasheed, Mohamed Mustafa, Ali Esam'
REPO = 'https://github.com/MohamedElghali1/SRS-Project/blob/main/'

GD = 'Generated Diagrams/v4/'
DIAGRAMS = [  # (link text, drawio file)
    ('Use Case Diagram', GD + '01_use_case.drawio'),
    ('Full Sequence Diagram', GD + '04_sequence_full.drawio'),
    ('Sequence Diagram 1, part 1', GD + '03_sequence_booking.drawio'),
    ('Sequence Diagram 1, part 2', GD + '03_sequence_booking.drawio', 1),
    ('Sequence Diagram 2', GD + '09_sequence_complaint.drawio'),
    ('Sequence Diagram 3', GD + '10_sequence_admin.drawio'),
    ('Activity Diagram 1', GD + '07_activity.drawio'),
    ('Activity Diagram 2', GD + '11_activity_approval.drawio'),
    ('Activity Diagram 3', GD + '12_activity_booking.drawio'),
    ('State-Machine Diagram', GD + '05_state_machine.drawio'),
    ('Context Diagram', GD + '02_context.drawio'),
    ('Data Flow Diagram', GD + '06_data_flow.drawio'),
    ('Class Diagram', GD + '08_class.drawio'),
]

# --- Original requirements -----------------------------------------------------
E, M, A = 'Elrasheed', 'Mustafa', 'Esam'
CU, TE, AD = 'Customer', 'Technician', 'Administrator'
ORIGINAL = [
    ('Create Account', 'The system shall allow a customer or a technician to create an account.', 'Customer / Technician', A),
    ('Log In and Log Out', 'The system shall allow a registered user to log in and log out.', 'Customer / Technician / Administrator', M),
    ('Edit Profile', 'The system shall allow a customer to edit their name, phone number and address.', CU, E),
    ('Browse Categories', 'The system shall allow a customer to browse the service categories.', CU, M),
    ('Create Service Request', 'The system shall allow a customer to create a service request with a category, description, address and date.', CU, A),
    ('Attach Photo', 'The system shall allow a customer to attach a photo to a service request.', CU, E),
    ('Send to All Technicians', 'The system shall send every new service request to all technicians.', 'System', A),
    ('Send to Matching Technicians', 'The system shall send a service request only to approved technicians of its category.', 'System', M),
    ('Submit Quotation', 'The system shall allow a technician to send a price for a service request.', TE, M),
    ('View Quotations', 'The system shall allow a customer to view the quotations of their service request.', CU, E),
    ('Compare Quotations', 'The system shall allow a customer to compare quotations by price and technician rating.', CU, A),
    ('Accept Quotation', 'The system shall allow a customer to accept one quotation, which creates a booking.', CU, M),
    ('Update Booking Status', 'The system shall allow a technician to set the booking status to On the Way, In Progress or Completed.', TE, M),
    ('Mark Job Finished', 'The system shall allow a technician to mark a booking as finished.', TE, A),
    ('Track Booking', 'The system shall allow a customer to see the status of their booking.', CU, A),
    ('Cancel at Any Time', 'The system shall allow a customer to cancel a booking at any time.', CU, A),
    ('Limit Cancellation', 'The system shall not allow a customer to cancel a booking after the technician is On the Way.', CU, E),
    ('Pay Before Work', 'The system shall require the customer to pay before the work starts.', CU, M),
    ('Pay After Completion', 'The system shall allow a customer to pay only after the booking is Completed.', CU, E),
    ('Pay by Card', 'The system shall allow a customer to pay by bank card through the Payment Gateway.', CU, E),
    ('Rate Technician', 'The system shall allow a customer to rate the technician from 1 to 5 after a Completed booking.', CU, M),
    ('Write Review', 'The system shall allow a customer to write a review of a Completed booking.', CU, A),
    ('Notify Users', 'The system shall notify the customer and the technician when a booking changes.', 'System', E),
    ('Send Complaint', 'The system shall allow a customer to send a complaint about a booking.', CU, E),
    ('Upload ID', 'The system shall require a technician to upload an identity document.', TE, E),
    ('Approve Technician', 'The system shall allow an administrator to approve or reject a technician after checking the identity document.', AD, E),
    ('Manage Categories', 'The system shall allow an administrator to add, edit and remove service categories.', AD, M),
    ('Manage User Accounts', 'The system shall allow an administrator to suspend and reactivate user accounts.', AD, A),
    ('Handle Complaints', 'The system shall allow an administrator to view and resolve complaints.', AD, A),
    ('Report Leak', 'The system shall create a plumbing service request when the customer’s leak sensor detects a leak.', 'Leak Sensor Device', M),
]

NFR = [
    ('Performance', 'The system shall load each page within 3 seconds.'),
    ('Availability', 'The system shall be available 99% of the time in each month.'),
    ('Scalability', 'The system shall support 500 users at the same time.'),
    ('Security', 'The system shall store passwords in hashed form and send all data over HTTPS.'),
    ('Usability', 'The system shall allow a new customer to create a service request within 3 minutes.'),
    ('Reliability', 'The system shall back up the database once a day.'),
    ('Privacy', 'The system shall handle personal data according to Egyptian Law No. 151 of 2020.'),
    ('Portability', 'The system shall run in Chrome, Edge and Firefox on phones and computers.'),
    ('Localization', 'The system shall provide its pages in Arabic and English.'),
    ('Maintainability', 'The system shall keep payment code in a separate module.'),
    ('Interoperability', 'The system shall exchange data with the Payment Gateway and the Leak Sensor Device in JSON format.'),
]

CONFLICT_PAIRS = [(7, 8), (16, 17), (18, 19)]
OVERLAP_PAIRS = [(5, 6), (9, 10), (10, 11), (13, 14), (19, 20), (21, 22)]

# --- Revised baseline: (original ID it keeps, name, description, actor) --------
KEPT = [
    (1, 'Create Account', 'The system shall allow a customer or a technician to create an account.', 'Customer / Technician'),
    (2, 'Log In and Log Out', 'The system shall allow a registered user to log in and log out.', 'Customer / Technician / Administrator'),
    (3, 'Edit Profile', 'The system shall allow a customer to edit their name, phone number and address.', CU),
    (4, 'Browse Service Categories', 'The system shall allow a customer to browse the service categories.', CU),
    (5, 'Create Service Request', 'The system shall allow a customer to create a service request with a category, description, address, date and an optional photo.', CU),
    (8, 'Send Request to Technicians', 'The system shall send a service request only to approved technicians of its category.', 'System'),
    (9, 'Submit Quotation', 'The system shall allow an approved technician to submit a quotation with a price for a service request.', TE),
    (10, 'Compare Quotations', 'The system shall allow a customer to view the quotations of their service request and compare them by price and technician rating.', CU),
    (12, 'Accept Quotation', 'The system shall allow a customer to accept one quotation, which creates a booking with the status Booked.', CU),
    (13, 'Update Booking Status', 'The system shall allow a technician to set the booking status to On the Way, In Progress or Completed.', TE),
    (15, 'Track Booking', 'The system shall allow a customer to see the status of their booking.', CU),
    (17, 'Cancel Booking', 'The system shall allow a customer to cancel a booking only while its status is Booked.', CU),
    (19, 'Pay for Booking', 'The system shall allow a customer to pay by bank card, through the Payment Gateway, after the booking is Completed.', CU),
    (21, 'Rate and Review Technician', 'The system shall allow a customer to rate the technician from 1 to 5 and write a review after a Completed booking.', CU),
    (23, 'Send Notifications', 'The system shall notify the customer and the technician when a booking changes.', 'System'),
    (24, 'Send Complaint', 'The system shall allow a customer to send a complaint about a booking.', CU),
    (25, 'Upload ID', 'The system shall require a technician to upload an identity document before approval.', TE),
    (26, 'Approve Technician', 'The system shall allow an administrator to approve or reject a technician after checking the identity document.', AD),
    (27, 'Manage Service Categories', 'The system shall allow an administrator to add, edit and remove service categories.', AD),
    (28, 'Manage User Accounts', 'The system shall allow an administrator to suspend and reactivate user accounts.', AD),
    (29, 'Handle Complaints', 'The system shall allow an administrator to view and resolve complaints.', AD),
    (30, 'Report Leak', 'The system shall create a plumbing service request when the customer’s leak sensor detects a leak.', 'Leak Sensor Device'),
]
MERGED = {6: 5, 11: 10, 14: 13, 20: 19, 22: 21}   # merged original ID -> original ID that keeps it
REMOVED = {7: 8, 16: 17, 18: 19}                  # removed original ID -> the one it conflicted with

# revised FR number -> (use case, figures that show it)
TRACE = [
    ('Create Account', '1, 8, 13'), ('Log In, Log Out', '1, 2, 3, 7'), ('Edit Profile', '1, 13'), ('Browse Service Categories', '1'),
    ('Create Service Request', '1, 2, 3, 7'), ('Send Request to Technicians', '1, 2, 3, 7, 8'), ('Submit Quotation', '1, 2, 3, 7'),
    ('Compare Quotations', '1, 2, 3, 7'), ('Accept Quotation', '1, 2, 3, 7'), ('Update Booking Status', '1, 2, 4, 7, 9'),
    ('Track Booking', '1, 7, 11'), ('Cancel Booking', '1, 9, 13'), ('Pay for Booking', '1, 2, 4, 7, 9'),
    ('Rate and Review Technician', '1, 2, 4, 7, 9'), ('Send Notification', '1, 2, 3, 4, 9'), ('Send Complaint', '1, 5'),
    ('Upload ID', '1, 6, 8'), ('Approve Technician', '1, 6, 8'), ('Manage Service Categories', '1, 13'),
    ('Manage User Accounts', '1, 6'), ('Handle Complaints', '1, 5'), ('Report Leak', '1, 10'),
]


def fr(n):
    return f'FR-{n:02d}'


REVISED = [row[1:] for row in KEPT]
NEW_ID = {row[0]: i for i, row in enumerate(KEPT, 1)}


def _disposition(i):
    if i in REMOVED:
        return None, f'Removed (conflict with {fr(REMOVED[i])})'
    if i in MERGED:
        return NEW_ID[MERGED[i]], f'Merged into original {fr(MERGED[i])}'
    changed = i in MERGED.values() or i in REMOVED.values() or KEPT[NEW_ID[i] - 1][2] != ORIGINAL[i - 1][1]
    return NEW_ID[i], 'Clarified' if changed else 'Retained'


MAPPING = {i: _disposition(i) for i in range(1, len(ORIGINAL) + 1)}
N0, N1 = len(ORIGINAL), len(REVISED)
assert (N0, N1) == (30, 22) and len(TRACE) == N1 and len(NFR) == 11
assert [sum(r[3] == w for r in ORIGINAL) for w in (E, M, A)] == [10, 10, 10]
assert set(NEW_ID) | set(MERGED) | set(REMOVED) == set(range(1, N0 + 1))
PAIRS = {**{p: '1' for p in CONFLICT_PAIRS}, **{p: '1000' for p in OVERLAP_PAIRS}}

# --- Actors x functions, taken from the use case diagram ------------------------
ACTORS = [CU, TE, AD, 'Payment Gateway', 'Leak Sensor Device']


def _actor_rows():
    direct, includes = {}, []
    path = Path(__file__).resolve().parents[3] / GD / '01_use_case.drawio'
    cells = {c.get('id'): c for c in ElementTree.parse(path).getroot().iter('mxCell')}
    name = {i: c.get('value') or '' for i, c in cells.items()}
    for c in cells.values():
        if c.get('edge') != '1':
            continue
        a, b, label = name[c.get('source')], name[c.get('target')], c.get('value') or ''
        if 'include' in label:
            includes.append((a, b))
        elif 'extend' in label:
            includes.append((b, a))
        else:
            direct.setdefault(b, set()).add(a)
    indirect = {}
    for base, used in includes:
        indirect.setdefault(used, set()).update(direct.get(base, set()))
    rows = []
    for i, (uc, _) in enumerate(TRACE, 1):
        names = uc.split(', ')
        assert all(n in direct or n in indirect for n in names), uc
        linked = set().union(*(direct.get(n, set()) for n in names))
        via = set().union(*(indirect.get(n, set()) for n in names))
        rows.append([fr(i), REVISED[i - 1][0]] + ['X' if a in linked else 'i' if a in via else '' for a in ACTORS])
    return rows


# --- The document: the five chapters of the lecturer's outline ----------------
def figure(index, text, reserve=2.3):
    """diagram, caption and its short description"""
    name = FIGURES[index][0]
    return [('figure', index, f'Figure {index + 1}. {name}', reserve), ('p', text)]


FIGURES = [  # (caption, description of 3 to 4 lines)
    ('Use Case Diagram',
     'The use cases of the Customer, Technician and Administrator, with the Payment Gateway and the Leak Sensor Device '
     'as external actors. «include» marks a step that always happens and «extend» an optional one, such as attaching a photo.'),
    ('Request a Service to Review - Full Sequence Diagram',
     'The whole main scenario in one diagram: log in, service request, quotations, booking, status updates, payment and '
     'review. Figures 3 and 4 show the same messages in two larger parts.'),
    ('Request a Service and Book - Sequence Diagram, part 1',
     'The customer logs in and creates a service request, approved technicians of its category receive it and send '
     'quotations, and accepting one creates a booking with the status Booked.'),
    ('Booking to Review - Sequence Diagram, part 2',
     'The technician moves the booking through On the Way, In Progress and Completed. The customer then pays through the '
     'Payment Gateway, which approves or declines, and rates and reviews the technician.'),
    ('Send and Handle a Complaint - Sequence Diagram',
     'The customer sends a complaint about a booking. The administrator opens it, reads the booking details, records a '
     'decision and the complaint is saved as Resolved.'),
    ('Technician Approval and Account Suspension - Sequence Diagram',
     'The administrator checks the identity document of a waiting technician and approves or rejects them. When needed, '
     'the administrator also suspends an account.'),
    ('Request and Complete a Service - Activity Diagram',
     'The normal route through the platform, from log in to review. Status updates by the technician and tracking by '
     'the customer happen in parallel.'),
    ('Register and Approve a Technician - Activity Diagram',
     'A technician creates an account, selects a service category and uploads an identity document. Only an approved '
     'technician receives requests.'),
    ('Carry Out and Pay for a Booking - Activity Diagram',
     'A booking can be cancelled only while it is Booked. Otherwise it goes through the three statuses, is paid by bank '
     'card, repeating the step when a payment is declined, and is reviewed.'),
    ('Leak Sensor Device - State Machine Diagram',
     'The states of the leak sensor: it confirms a leak, closes the valve, sends the leak event that creates a plumbing '
     'request, and returns to idle when the job is done. A lost connection puts it Offline.'),
    ('Context Diagram',
     'HMSP as one process with the five external entities around it: Customer, Technician, Administrator, Payment Gateway '
     'and Leak Sensor Device. Each arrow carries one data item.'),
    ('Level 1 Data Flow Diagram',
     'The platform divided into four processes (accounts, requests, bookings and administration) and the data stores '
     'Users, Requests and Bookings. It keeps the data flows of the context diagram.'),
    ('Class Diagram',
     'Customer, Technician and Administrator inherit from User. A ServiceRequest receives Quotations, an accepted one '
     'becomes a Booking, and a Booking has at most one Payment and one Review.'),
]
assert len(FIGURES) == len(DIAGRAMS)

DOC = [
    ('cover',),
    ('break',),
    ('title', 'Table of Contents'),
    ('toc',),
    ('break',),
    ('title', 'List of Tables and Figures'),
    ('p', '**Tables 1–2:** Original functional and non-functional requirements'),
    ('p', '**Table 3:** Interaction matrix with conflicts and overlaps'),
    ('p', '**Tables 4–6:** Conflict resolution, overlap audit and change mapping'),
    ('p', '**Table 7:** New functional requirements'),
    ('p', '**Table 8:** Interaction matrix after the solution'),
    ('p', '**Table 9:** Actor and system function interaction matrix'),
    ('p', '**Table 10:** Requirement-to-diagram traceability'),
    ('p', '**Figures 1–13:** Use case, sequence, activity, state machine, context, data flow and class diagrams'),
    ('break',),

    # ------------------------------------------------------------ chapter 1
    ('h1', 'Chapter 1: Introduction'),
    ('h2', '1.1 Introduction'),
    ('p', 'The Home Maintenance Service Platform (HMSP) is a website that connects customers with home maintenance '
          'technicians. A customer creates a service request, technicians send quotations, the customer accepts one, '
          'follows the booking, pays and rates the technician. Its main features are service requests, quotations, '
          'booking tracking, online payment, ratings, complaints and an optional leak sensor.'),
    ('sub', 'Document conventions'),
    ('p', 'Every requirement uses “shall”. A **Service Request** is the work a customer asks for, a **Quotation** is a '
          'technician’s price for it, and a **Booking** is created when a quotation is accepted. A **registered user** '
          'is a customer, technician or administrator who has an account. The original requirements are numbered FR-01 '
          'to FR-30 and the new ones FR-01 to FR-22.'),
    ('h2', '1.2 Problem Statement'),
    ('p', 'People usually find a technician through friends or a phone number on a sticker. They cannot compare prices, '
          'check who is coming or keep a record of the work, and technicians find it hard to reach new customers.'),
    ('h2', '1.3 Scope'),
    ('p', 'In scope: accounts, service categories, service requests, quotations, bookings, payment by bank card, ratings '
          'and reviews, complaints, notifications, technician approval and leak reports.'),
    ('p', 'Outside the baseline: mobile applications, cash payment, chat, live location tracking and building the leak '
          'sensor hardware. The Payment Gateway and the Leak Sensor Device are external systems.'),
    ('h2', '1.4 Goal'),
    ('p', 'Help customers find a trusted technician at a clear price and give technicians a steady source of work.'),
    ('h2', '1.5 Objectives'),
    ('p', '1. Let a customer request a service and compare quotations from approved technicians.'),
    ('p', '2. Let both sides follow a booking from Booked to Completed and pay for it online.'),
    ('p', '3. Build trust with identity checks, ratings, reviews and complaint handling.'),
    ('p', '4. Specify these functions as clear, traceable requirements with consistent diagrams.'),
    ('h2', '1.6 Purpose of the System'),
    ('p', 'The system gives customers and technicians one place to agree on home maintenance work, follow it and pay for '
          'it, and gives administrators the tools to keep that place safe. This document specifies what the system shall '
          'do, for the development team and the course supervisor.'),
    ('h2', '1.7 Stakeholders & End-Users'),
    ('table', ['Stakeholder', 'Interest in the system'], [
        ['Customers', 'Find a trusted technician quickly at a clear price.'],
        ['Technicians', 'Get more work and manage their bookings.'],
        ['Platform owner', 'A trusted marketplace that grows.'],
        ['Administrators', 'Keep the platform safe and solve problems.'],
        ['Government', 'Personal data is protected by law.'],
    ], [3, 7]),
    ('sub', 'End-Users'),
    ('table', ['End-user', 'What they do', 'What they expect'], [
        ['Customer', 'Creates service requests, accepts quotations, tracks bookings, pays, rates and complains.', 'A clear price and safe payment.'],
        ['Technician', 'Uploads an ID, sends quotations and updates the booking status.', 'Requests that match their work.'],
        ['Administrator', 'Approves technicians, manages categories and accounts, resolves complaints.', 'One place to manage the platform.'],
    ], [2, 5, 3]),
    ('break',),

    # ------------------------------------------------------------ chapter 2
    ('h1', 'Chapter 2: System Analysis'),
    ('h2', '2.1 Functional Requirements'),
    ('p', 'Each group member wrote 10 of these 30 requirements.'),
    ('caption', 'Table 1. Functional requirements'),
    ('table', ['ID', 'Requirement', 'Original description', 'Actor', 'Written by'],
     [[fr(i), n, d, a, w] for i, (n, d, a, w) in enumerate(ORIGINAL, 1)], [1.1, 2, 4.8, 1.55, 1.5]),
    ('break',),

    ('h2', '2.2 Non-Functional Requirements (Quality Attributes)'),
    ('caption', 'Table 2. Non-functional requirements'),
    ('table', ['ID', 'Requirement description'],
     [[f'NFR-{i:02d}', f'{c}: {d}'] for i, (c, d) in enumerate(NFR, 1)], [1, 8]),

    ('section', 'landscape'),
    ('h2', '2.3 Interaction Matrix with Conflicts and Overlaps'),
    ('p', 'Table 3. 1 = conflict, 1000 = overlap, 0 = independent, — = self-intersection.'),
    ('matrix', N0, PAIRS),

    ('section', 'portrait'),
    ('h2', '2.4 Solution of Conflicts and Overlaps'),
    ('p', 'The interaction matrix showed 3 conflicts and 6 overlaps. Two requirements conflict when both cannot be true, '
          'and overlap when they repeat the same function or content.'),
    ('h3', '2.4.1 Conflicts'),
    ('caption', 'Table 4. Conflict resolution'),
    ('table', ['Original IDs', 'Conflict', 'Resolution'], [
        ['FR-07 / FR-08', 'Send to all technicians vs. only to matching ones.', 'Keep matching technicians. Remove FR-07.'],
        ['FR-16 / FR-17', 'Cancel at any time vs. not after On the Way.', 'Keep the limit. Remove FR-16.'],
        ['FR-18 / FR-19', 'Pay before the work vs. after it.', 'Keep payment after completion. Remove FR-18.'],
    ], [2, 4, 4]),
    ('h3', '2.4.2 Overlap Audit'),
    ('caption', 'Table 5. Overlap resolutions'),
    ('table', ['Original IDs', 'Resolution'], [
        ['FR-05 / FR-06', 'The photo is an optional part of the service request: merged.'],
        ['FR-09 / FR-10', 'Both describe the same offer, as a “price” and as a “quotation”: one term, quotation, is used.'],
        ['FR-10 / FR-11', 'Viewing and comparing quotations is one screen: merged.'],
        ['FR-13 / FR-14', '“Finished” and “Completed” are the same status update: merged.'],
        ['FR-19 / FR-20', 'When to pay and how to pay are one action: merged.'],
        ['FR-21 / FR-22', 'Rating and review are given together: merged.'],
    ], [2, 8]),
    ('break',),
    ('h3', '2.4.3 Original-to-New Requirement Mapping'),
    ('caption', 'Table 6. Requirement traceability and disposition'),
    ('table', ['Original ID', 'New ID', 'Disposition'],
     [[fr(i), fr(MAPPING[i][0]) if MAPPING[i][0] else '—', MAPPING[i][1]] for i in range(1, N0 + 1)],
     [2, 2, 6]),
    ('break',),

    ('h2', '2.5 New Functional Requirements'),
    ('p', 'Final functional baseline: 22 requirements.'),
    ('caption', 'Table 7. New functional requirements'),
    ('table', ['ID', 'Requirement', 'Revised description', 'Actor'],
     [[fr(i), n, d, a] for i, (n, d, a) in enumerate(REVISED, 1)], [1.1, 2.4, 5, 1.7]),

    ('section', 'landscape'),
    ('h2', '2.6 Interaction Matrix after the Solution'),
    ('p', 'Table 8. 1 = conflict, 1000 = overlap, 0 = none, — = self-intersection.'),
    ('matrix', N1, {}),
    ('p', 'Audit result: 231 requirement pairs reviewed, with no conflict or overlap left.'),

    ('section', 'portrait'),
    ('h2', '2.7 Actors and System Functions'),
    ('p', 'X = the actor uses the function. i = the actor takes part through «include» or «extend».'),
    ('caption', 'Table 9. Actor and system function interaction matrix'),
    ('table', ['ID', 'Function', 'Customer', 'Technician', 'Admin', 'Payment Gateway', 'Leak Sensor'], _actor_rows(),
     [1.1, 3.4, 1.2, 1.35, 1, 1.2, 1.1]),

    # ------------------------------------------------------------ chapter 3
    ('section', 'landscape'),
    ('h1', 'Chapter 3: System Design'),
    ('h2', '3.1 Use Case Diagram'),
    *figure(0, FIGURES[0][1], 2.3),
    ('section', 'portrait'),
    ('h2', '3.2 Sequence Diagrams'),
    ('h3', '3.2.1 Full Sequence Diagram'),
    *figure(1, FIGURES[1][1], 1.9),
    ('break',),
    ('h3', '3.2.2 Divided Sequence Diagrams'),
    *figure(2, FIGURES[2][1]),
    ('section', 'landscape'),
    *figure(3, FIGURES[3][1], 1.7),
    ('break',),
    *figure(4, FIGURES[4][1], 1.7),
    ('break',),
    *figure(5, FIGURES[5][1], 1.7),
    ('section', 'portrait'),
    ('h2', '3.3 Activity Diagrams'),
    *figure(6, FIGURES[6][1]),
    ('break',),
    *figure(7, FIGURES[7][1], 1.7),
    ('break',),
    *figure(8, FIGURES[8][1], 1.7),
    ('section', 'landscape'),
    ('h2', '3.4 State Machine Diagram'),
    *figure(9, FIGURES[9][1]),
    ('break',),
    ('h2', '3.5 Context Diagram'),
    *figure(10, FIGURES[10][1]),
    ('break',),
    ('h2', '3.6 Data Flow Diagram'),
    *figure(11, FIGURES[11][1]),
    ('break',),
    ('h2', '3.7 Class Diagram'),
    *figure(12, FIGURES[12][1]),
    ('section', 'portrait'),
    ('h2', '3.8 Requirement Traceability'),
    ('caption', 'Table 10. Requirements and the diagrams that show them'),
    ('table', ['ID', 'Requirement', 'Use case', 'Figures'],
     [[fr(i), REVISED[i - 1][0], uc, figs] for i, (uc, figs) in enumerate(TRACE, 1)], [1.1, 3.5, 3.9, 1.2]),
    ('break',),

    # ------------------------------------------------------------ chapter 4 is added here by extra.py

    # ------------------------------------------------------------ chapter 5
    ('h1', 'Chapter 5: Conclusion'),
    ('p', 'The 30 original functional requirements were reduced to 22 by removing 3 conflicting requirements and merging '
          '5 overlapping ones; one more overlap was settled by using one term. The diagrams show the behaviour, structure, data and context of the platform.'),
    ('sub', 'Team Contributions'),
    ('table', ['Member', 'Count', 'Original requirement IDs'], [
        [name, str(sum(r[3] == w for r in ORIGINAL)), ', '.join(str(i) for i, r in enumerate(ORIGINAL, 1) if r[3] == w)]
        for name, w in (('MohamedElghali Elrasheed', E), ('Mohamed Mustafa', M), ('Ali Esam', A))
    ], [3, 1, 6]),
    ('sub', 'All Drawio Links Used For the Diagrams:'),
    ('links',),
]
