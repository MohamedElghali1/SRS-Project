# All the text of the SRS. Edit here, then run build.py.
# DOC is the document from top to bottom. **double stars** make bold text.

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

GD = 'Generated Diagrams/'
DIAGRAMS = [  # (link text, drawio file)
    ('Use Case Diagram', GD + '01_use_case.drawio'),
    ('Context Diagram', GD + '02_context.drawio'),
    ('Sequence Diagram 1', GD + '03_sequence_booking.drawio'),
    ('Sequence Diagram 2', GD + '04_sequence_payment.drawio'),
    ('State-Machine Diagram', GD + '05_state_machine.drawio'),
    ('Data Flow Diagram', GD + '06_data_flow.drawio'),
    ('Activity Diagram', GD + '07_activity.drawio'),
    ('Class Diagram', GD + '08_class.drawio'),
]

# --- Original requirements (wording exactly as the group wrote it) -------------
E, M, A = 'Elrasheed', 'Mustafa', 'Esam'
ORIGINAL = [
    ('Log In and Log Out', 'The system shall let a registered user log in and log out.', 'Registered User', M),
    ('Create Service Request', 'The system shall let a customer create a service request with a category, description, address and preferred date.', 'Customer', A),
    ('Pay After Completion', 'The system shall only allow payment after the technician marks the job as completed.', 'Customer', E),
    ('Edit Profile', 'The system shall let a customer edit his profile information.', 'Customer', E),
    ('Accept Quotation', 'The system shall let a customer accept one quotation, which creates a booking.', 'Customer', M),
    ('Broadcast Request', 'The system shall send every new service request to all technicians registered in that category.', 'System', A),
    ('Mark Job Finished', 'The system shall let a technician mark the job as finished when the work is done.', 'Technician', A),
    ('Register Account', 'The system shall let a user register as a Customer or a Technician.', 'Guest', A),
    ('Restrict Cancellation', 'The system shall not let a customer cancel a booking after the technician has started traveling to the location.', 'Customer', E),
    ('Select Services', 'The system shall let a technician select the service categories he offers.', 'Technician', M),
    ('Enforce Role Access', 'The system shall limit each user to only the pages and actions allowed for his role.', 'System', E),
    ('Notify Each Event', 'The system shall send a separate notification to the user for each event that happens (for example a new quotation, an accepted booking or a status change).', 'System', M),
    ('View Quotations', 'The system shall let a customer view all quotations received for his request, sorted by price.', 'Customer', E),
    ('Manage Addresses', 'The system shall let a customer add, edit and delete his saved addresses.', 'Customer', A),
    ('Rate and Review', 'The system shall let a customer rate and write a review for the technician after the job is completed.', 'Customer', M),
    ('Upload ID', 'The system shall let a technician upload his ID for verification before he can accept jobs.', 'Technician', E),
    ('Cancel at Any Time', 'The system shall let a customer cancel a booking at any time with no restriction.', 'Customer', A),
    ('Check Unique Details', 'The system shall check that the email and phone number are unique before registration is completed.', 'System', M),
    ('Hourly Email Digest', 'The system shall group notifications and send them in one email digest every hour.', 'System', E),
    ('Match Request', 'The system shall send a service request only to technicians who serve the customer’s area and are free at that time.', 'System', M),
    ('Track Booking Status', 'The system shall let a customer track the status of his booking.', 'Customer', A),
    ('Attach Photos', 'The system shall let a customer attach photos to a service request.', 'Customer', E),
    ('Edit Services', 'The system shall let a technician edit the list of services he provides.', 'Technician', A),
    ('Pay Before Start', 'The system shall require full payment from the customer before the technician starts the job.', 'Customer', M),
    ('Block Suspended Account', 'The system shall block a suspended account from logging in and show the reason.', 'System', A),
    ('Compare Quotations', 'The system shall let a customer compare quotations by price and technician rating before choosing one.', 'Customer', A),
    ('Update Job Status', 'The system shall let a technician update the job status (On the Way, In Progress, Completed).', 'Technician', M),
    ('Reset Password', 'The system shall let a user reset a forgotten password using a link sent by email.', 'Registered User', E),
    ('Send Complaint', 'The system shall let a customer send a complaint about any booking.', 'Customer', E),
    ('Browse Categories', 'The system shall let a customer browse all service categories.', 'Customer', M),
]

NFR = [
    ('Performance', 'The system shall load any page in under 3 seconds under normal use.'),
    ('Security', 'The system shall store all passwords in an encrypted (hashed) form and use HTTPS for all pages and data transfer.'),
    ('Privacy', 'The system shall keep each user’s personal data private and visible only to that user and the admin.'),
    ('Availability', 'The system shall be online and working at least 99% of the time each month.'),
    ('Reliability', 'The system shall back up the database every day.'),
    ('Scalability', 'The system shall support at least 500 users using it at the same time.'),
    ('Usability', 'The system shall be simple enough for a new customer to create a request in under 3 minutes.'),
    ('Localization', 'The system shall support both Arabic and English.'),
    ('Portability', 'The system shall work correctly on the most common web browsers, on both desktop and mobile screens.'),
    ('Maintainability', 'The system shall be built in separate modules so new features can be added easily.'),
]

CONFLICT_PAIRS = [(3, 24), (6, 20), (9, 17), (12, 19)]
OVERLAP_PAIRS = [(4, 14), (7, 27), (8, 18), (10, 23), (13, 26), (21, 27)]

# --- Revised baseline ---------------------------------------------------------
REVISED = [
    ('Log In and Log Out', 'The system shall allow a registered user to log in with their credentials and to log out.', 'Registered User'),
    ('Create Service Request', 'The system shall allow a customer to create a service request with a category, description, address and preferred date.', 'Customer'),
    ('Pay After Completion', 'The system shall allow a customer to pay for a booking through the payment gateway only after its status is Completed.', 'Customer'),
    ('Manage Profile and Addresses', 'The system shall allow a customer to edit their profile information and to add, edit and delete saved addresses.', 'Customer'),
    ('Accept Quotation', 'The system shall allow a customer to accept one quotation for a service request, which creates a booking.', 'Customer'),
    ('Update Job Status', 'The system shall allow a technician to set the status of their booking to On the Way, In Progress or Completed.', 'Technician'),
    ('Register Account', 'The system shall allow a guest to register as a Customer or a Technician after checking that the email and phone number are unique.', 'Guest'),
    ('Cancel Booking', 'The system shall allow a customer to cancel a booking only before its status becomes On the Way.', 'Customer'),
    ('Manage Offered Services', 'The system shall allow a technician to select and edit the service categories they offer.', 'Technician'),
    ('Enforce Role Access', 'The system shall limit each user to the pages and actions allowed for their role.', 'System'),
    ('Send Notifications', 'The system shall send a separate notification to the affected user, in the platform and by email, as soon as each event happens (for example a new quotation, an accepted booking or a status change).', 'System'),
    ('Compare Quotations', 'The system shall allow a customer to view all quotations for their request, sorted by price, and to compare them by price and technician rating.', 'Customer'),
    ('Rate and Review Technician', 'The system shall allow a customer to rate and review the technician after the booking is Completed.', 'Customer'),
    ('Upload ID for Verification', 'The system shall require a technician to upload an identity document for verification before they can receive or accept jobs.', 'Technician'),
    ('Match Request to Technicians', 'The system shall send each service request only to approved technicians who offer its category, serve the customer’s area and are free at the preferred time.', 'System'),
    ('Track Booking Status', 'The system shall allow a customer to view the current status of their booking.', 'Customer'),
    ('Attach Photos', 'The system shall allow a customer to attach photos to a service request.', 'Customer'),
    ('Block Suspended Account', 'The system shall block a suspended account from logging in and show the reason.', 'System'),
    ('Reset Password', 'The system shall allow a registered user to reset a forgotten password using a link sent by email.', 'Registered User'),
    ('Send Complaint', 'The system shall allow a customer to send a complaint about one of their own bookings.', 'Customer'),
    ('Browse Service Categories', 'The system shall allow guests and customers to browse all service categories.', 'Guest / Customer'),
    ('Submit Quotation', 'The system shall allow an approved technician to submit a quotation with a price and a note for a service request they received.', 'Technician'),
    ('Set Service Areas and Availability', 'The system shall allow a technician to set the areas they serve and the times they are available.', 'Technician'),
    ('View Earnings and Reviews', 'The system shall allow a technician to view their earnings and the approved reviews they received.', 'Technician'),
    ('Verify Technician', 'The system shall allow an administrator to approve or reject a technician after reviewing the identity document, giving a reason for a rejection.', 'Administrator'),
    ('Manage User Accounts', 'The system shall allow an administrator to view, suspend and reactivate user accounts, recording the reason for a suspension.', 'Administrator'),
    ('Manage Service Categories', 'The system shall allow an administrator to add, edit and remove service categories.', 'Administrator'),
    ('Handle Complaints', 'The system shall allow an administrator to review each complaint, record a decision and close it.', 'Administrator'),
    ('Approve Review', 'The system shall publish a review only after an administrator approves it.', 'Administrator'),
    ('View Reports', 'The system shall allow an administrator to monitor bookings and view reports on requests, bookings, payments and complaints.', 'Administrator'),
    ('Raise Leak Service Request', 'The system shall, when a customer’s leak sensor confirms a leak, create a plumbing service request for the saved address, send it to matching technicians and notify the customer.', 'Leak Sensor Device / System'),
]

# original ID -> (revised ID or None, disposition)
MAPPING = {
    1: (1, 'Retained'), 2: (2, 'Retained'), 3: (3, 'Clarified (conflict with FR-24)'),
    4: (4, 'Consolidated with FR-14'), 5: (5, 'Retained'), 6: (None, 'Removed (conflict with FR-20)'),
    7: (6, 'Consolidated with FR-27'), 8: (7, 'Consolidated with FR-18'), 9: (8, 'Clarified (conflict with FR-17)'),
    10: (9, 'Consolidated with FR-23'), 11: (10, 'Retained'), 12: (11, 'Clarified (conflict with FR-19)'),
    13: (12, 'Consolidated with FR-26'), 14: (4, 'Consolidated with FR-04'), 15: (13, 'Retained'),
    16: (14, 'Retained'), 17: (None, 'Removed (conflict with FR-09)'), 18: (7, 'Consolidated with FR-08'),
    19: (None, 'Removed (conflict with FR-12)'), 20: (15, 'Clarified (replaces FR-06)'),
    21: (16, 'Clarified (boundary with FR-27)'), 22: (17, 'Retained'), 23: (9, 'Consolidated with FR-10'),
    24: (None, 'Removed (conflict with FR-03)'), 25: (18, 'Retained'), 26: (12, 'Consolidated with FR-13'),
    27: (6, 'Consolidated with FR-07'), 28: (19, 'Retained'), 29: (20, 'Clarified (own bookings only)'),
    30: (21, 'Clarified (guests can browse too)'),
}


def fr(n):
    return f'FR-{n:02d}'


assert len(ORIGINAL) == 30 and len(REVISED) == 31 and len(MAPPING) == 30
assert {v[0] for v in MAPPING.values() if v[0]} == set(range(1, 22))

# --- The document -------------------------------------------------------------
DOC = [
    ('cover',),
    ('break',),
    ('title', 'Table of Contents'),
    ('toc',),
    ('title', 'List of Tables and Figures'),
    ('p', '**Tables 1–2:** Original functional and non-functional requirements'),
    ('p', '**Table 3:** Original interaction matrix'),
    ('p', '**Tables 4–6:** Conflict resolution, overlap audit and change mapping'),
    ('p', '**Table 7:** Revised interaction matrix'),
    ('p', '**Table 8:** Updated functional requirements'),
    ('p', '**Figures 1–8:** Use case, context, sequence, state machine, data flow, activity and class diagrams'),
    ('break',),

    ('h1', 'Introduction'),
    ('p', 'The Home Maintenance Service Platform (HMSP) is a web-based marketplace, used from computers and mobile '
          'browsers, that connects customers with home maintenance technicians for work such as plumbing, electrical, '
          'air conditioning, appliances, carpentry, painting and cleaning. Customers describe a problem with photos, '
          'receive quotations from verified technicians, choose one, book, track the job, pay in the app and leave a '
          'rating. Technicians find new customers and manage their jobs and earnings in one place. The platform uses a '
          'client–server design with one central database.'),
    ('sub', 'Problem Statement'),
    ('p', 'Today people find technicians through relatives, neighbours or a number on a sticker, so they cannot compare '
          'prices, check quality or keep a record, while technicians depend on word of mouth and lose time on wasted '
          'visits. A single platform is needed that verifies technicians, sends each request to technicians who can '
          'actually serve it, makes prices comparable and keeps a traceable record of every job.'),
    ('sub', 'Project Scope'),
    ('p', 'In scope: accounts for customers, technicians and administrators; login and password reset; technician '
          'verification; profiles and saved addresses; service categories, areas and availability; service requests '
          'with photos; quotations; bookings and job status tracking; payment after completion; ratings and reviews '
          'with moderation; complaints; reports; notifications; and an optional leak sensor that raises a plumbing '
          'request automatically.'),
    ('p', 'Outside the baseline: native mobile applications, technician companies with several employees, selling spare '
          'parts or materials, in-app chat, live location tracking and building the leak sensor hardware. The Payment '
          'Gateway, Email Service and Leak Sensor Device are external systems used by the platform.'),
    ('sub', 'Goals'),
    ('p', 'Help customers find a trusted technician near them at a clear price; give technicians a steady source of jobs '
          'in their area; protect personal data in line with Egyptian Law No. 151 of 2020; and give the platform owner '
          'a trusted, growing marketplace.'),
    ('sub', 'Objectives'),
    ('p', 'Deliver a coherent and traceable set of requirements; remove the conflicts and overlaps found in the original '
          'lists; send requests only to approved and available technicians; take payment only for completed work; '
          'notify users of every important event; and model the system with consistent diagrams.'),
    ('sub', 'Document conventions'),
    ('p', 'Guest, Customer, Technician and Administrator are the standard role names, and Registered User means any '
          'signed-in user. A Service Request is a job posted by a customer, a Quotation is a technician’s price offer, '
          'and a Booking is created when a quotation is accepted. The original baseline keeps its original IDs and '
          'wording, with an actor added to each requirement. The revised baseline is numbered FR-01 to FR-31 and every '
          'requirement uses “shall”. Diagrams and sections after 1.4 refer to revised IDs.'),
    ('break',),

    ('h1', 'Stakeholders & End-Users'),
    ('p', 'A stakeholder is any person, group or organization that has an interest in the system or is affected by it.'),
    ('table', ['Stakeholder', 'Interest / role in the system'], [
        ['Customers (homeowners / tenants)', 'Want to find a trusted technician quickly with a clear price.'],
        ['Technicians / service providers', 'Want more customers in their area and an easy way to manage jobs and earnings.'],
        ['Platform Owner (business)', 'Funds the system and earns a commission from completed bookings. Cares about trust and growth.'],
        ['Administrators', 'Run the platform daily: verify technicians, manage categories, solve complaints.'],
        ['Government / regulators', 'Data protection law (Egyptian Law No. 151 of 2020) that the system has to follow.'],
    ], [3, 7]),
    ('sub', 'End-Users'),
    ('p', 'End-users are the people who directly interact with the system.'),
    ('table', ['End-user', 'Description', 'Main interactions', 'Restrictions'], [
        ['Guest', 'Visitor without an account.', 'View the landing page and service categories.',
         'Cannot create requests or see technician contact data.'],
        ['Customer', 'Registered person who needs a home service.',
         'Manage profile and addresses, create requests, compare quotations, book, cancel, pay, review, complain.',
         'Can only see their own requests, bookings and payments.'],
        ['Technician', 'Registered service provider (individual).',
         'Manage profile, services, areas and availability; quote; update job status; view earnings and reviews.',
         'Cannot receive requests until verified (Approved).'],
        ['Administrator', 'Employee of the platform.',
         'Manage users, verify technicians, manage categories, monitor bookings, handle complaints, moderate reviews, view reports.',
         'Cannot create requests or quotations for other users.'],
    ], [2, 2.5, 4, 2.8]),
    ('sub', 'Actor Relationships'),
    ('table', ['Actors', 'Relationship', 'Description'], [
        ['Customer, Technician, Administrator → Registered User', 'Generalization',
         'All three are registered users and inherit logging in, logging out and resetting the password.'],
        ['Guest → Customer or Technician', 'Becomes, by registering',
         'A guest gets an account by registering. This is a change of role, not a generalization.'],
        ['Customer ↔ Technician', 'Linked through the job',
         'The customer posts a request, the technician quotes, accepting creates a booking, then the customer pays and reviews.'],
        ['Administrator ↔ Technician', 'Supervision',
         'The administrator verifies the technician and can suspend the account.'],
        ['Administrator ↔ Customer', 'Support',
         'The customer sends complaints; the administrator handles them, approves reviews and manages accounts.'],
        ['Payment Gateway, Email Service, Leak Sensor Device', 'Secondary (system) actors',
         'The platform uses them to take payments, send email and receive leak events.'],
    ], [3.4, 2.2, 5]),
    ('break',),

    ('h1', '1.1 Original Functional Requirements'),
    ('p', 'Each group member wrote 10 of these 30 requirements on their own, before the group put the full list together.'),
    ('caption', 'Table 1. Functional requirements'),
    ('table', ['ID', 'Requirement', 'Original description', 'Actor', 'Written by'],
     [[fr(i), n, d, a, w] for i, (n, d, a, w) in enumerate(ORIGINAL, 1)], [1.1, 2, 4.8, 1.55, 1.5]),
    ('break',),

    ('h1', '1.2 Non-Functional Requirements'),
    ('caption', 'Table 2. Non-functional requirements'),
    ('table', ['ID', 'Requirement description'],
     [[f'NFR-{i:02d}', f'{c}: {d}'] for i, (c, d) in enumerate(NFR, 1)], [1, 8]),
    ('p', 'NFR-03 does not stop the booked technician from seeing the address needed to carry out an accepted job.'),

    ('section', 'landscape'),
    ('h1', '1.3 Interaction Matrix (Before Resolution)'),
    ('p', 'Table 3. 1 = conflict, 1000 = overlap, 0 = independent, — = self-intersection.'),
    ('matrix', 30, {**{p: '1' for p in CONFLICT_PAIRS}, **{p: '1000' for p in OVERLAP_PAIRS}}),
    ('break',),

    ('h1', '1.4 Resolution of Conflicts and Overlaps'),
    ('p', 'Each group member wrote their requirements separately. When the 30 requirements were combined, the interaction '
          'matrix showed 4 conflicts and 6 overlaps. Two requirements conflict when both cannot be satisfied as written; '
          'they overlap when they cover closely related or repeated functionality. Each case is resolved below.'),
    ('h3', '1.4.1 Conflicts'),
    ('caption', 'Table 4. Conflict resolution'),
    ('table', ['Original IDs', 'Conflict', 'Resolution'], [
        ['FR-03 / FR-24', 'Payment only after completion vs. full payment before the job starts.',
         'Keep payment after completion, so the customer pays only for work that was done. Remove FR-24.'],
        ['FR-06 / FR-20', 'Send to every technician in the category vs. only to those in the area who are free.',
         'Keep the filtered rule and require approved technicians. Remove FR-06.'],
        ['FR-09 / FR-17', 'No cancellation once the technician is traveling vs. cancellation at any time.',
         'Keep the limit: cancellation is allowed until the status becomes On the Way. Remove FR-17.'],
        ['FR-12 / FR-19', 'A separate notification for every event vs. one email digest every hour.',
         'Keep immediate notifications, because status changes are time-sensitive. Remove FR-19.'],
    ], [1.6, 3.6, 4.8]),
    ('sub', 'Resolution decisions'),
    ('p', 'A conflict keeps one requirement and retires the other. An overlap is merged under the lower ID. The remaining '
          'requirements are then renumbered in order. Matching only free technicians in the area avoids quotations that '
          'could never be fulfilled, and the cancellation limit protects technicians who are already on their way.'),
    ('break',),

    ('h3', '1.4.2 Overlap Audit'),
    ('caption', 'Table 5. Overlap and dependency resolutions'),
    ('table', ['Original IDs', 'Resolution and boundary'], [
        ['FR-04 / FR-14', 'Saved addresses are part of the customer profile: merged into one profile requirement.'],
        ['FR-07 / FR-27', '“Completed” is one of the job statuses: marking a job finished is merged into updating job status.'],
        ['FR-08 / FR-18', 'Checking that email and phone are unique is a step of registration: merged into registration.'],
        ['FR-10 / FR-23', 'Selecting and editing offered services is the same action: merged.'],
        ['FR-13 / FR-26', 'Viewing and comparing quotations is one screen: merged, sorted by price and compared with rating.'],
        ['FR-21 / FR-27', 'Kept separate: the technician writes the status and the customer reads it.'],
        ['FR-01 / FR-25', 'Reviewed dependency, not an overlap: blocking a suspended account is an exception to logging in.'],
        ['FR-02 / FR-22', 'Reviewed dependency, not an overlap: attaching photos is an optional extension of creating a request.'],
    ], [1.6, 8.4]),
    ('break',),

    ('h3', '1.4.3 Original-to-Revised Requirement Mapping'),
    ('caption', 'Table 6. Requirement traceability and disposition'),
    ('table', ['Original ID', 'Revised ID', 'Disposition'],
     [[fr(i), fr(MAPPING[i][0]) if MAPPING[i][0] else '—', MAPPING[i][1]] for i in range(1, 31)]
     + [['—', 'FR-22 to FR-31', 'Added: promised by the project description but not covered by any original requirement']],
     [1.6, 1.8, 6.6], 'TableSmall'),
    ('break',),

    ('h1', '1.5 Interaction Matrix (After Resolution)'),
    ('p', 'Table 7. Revised matrix. 1 = conflict, 1000 = overlap, 0 = no identified conflict or overlap, — = self-intersection.'),
    ('matrix', 31, {}),
    ('p', 'Audit result: 465 unique requirement pairs reviewed by functional responsibility.'),
    ('break',),

    ('h1', '1.6 Updated Functional Requirements'),
    ('p', 'Final functional baseline: 31 requirements (21 consolidated from the original list and 10 added).'),
    ('caption', 'Table 8. Updated functional requirements'),
    ('table', ['ID', 'Requirement', 'Revised description', 'Actor'],
     [[fr(i), n, d, a] for i, (n, d, a) in enumerate(REVISED, 1)], [0.9, 2.4, 6.4, 1.7]),

    ('section', 'portrait'),
    ('h1', '1.7 UML Diagrams'),
    ('p', 'Any diagram is clickable and will send you to the drawio file for it.'),
    ('h2', '1.7.1 Use Case Diagram'),
    ('figure', 0, 'Figure 1. Home Maintenance Service Platform - Use Case Diagram', 1.9),
    ('section', 'landscape'),
    ('h2', '1.7.2 Context Diagram'),
    ('figure', 1, 'Figure 2. Home Maintenance Service Platform - Context Diagram'),
    ('section', 'portrait'),
    ('h2', '1.7.3 Sequence Diagram 1'),
    ('figure', 2, 'Figure 3. Log In, Request a Service and Book a Technician - Sequence Diagram'),
    ('break',),
    ('h2', '1.7.4 Sequence Diagram 2'),
    ('figure', 3, 'Figure 4. Complete the Job and Pay - Sequence Diagram'),
    ('section', 'landscape'),
    ('h2', '1.7.5 State Machine Diagram'),
    ('figure', 4, 'Figure 5. Leak Sensor Device - State Machine Diagram'),
    ('section', 'portrait'),
    ('h2', '1.7.6 Data Flow Diagram (Not UML)'),
    ('figure', 5, 'Figure 6. Home Maintenance Service Platform - Level 1 Data Flow Diagram'),
    ('break',),
    ('h2', '1.7.7 Activity Diagram'),
    ('figure', 6, 'Figure 7. Register and Verify a Technician - Activity Diagram'),
    ('section', 'landscape'),
    ('h2', '1.7.8 Class Diagram'),
    ('figure', 7, 'Figure 8. Home Maintenance Service Platform - Class Diagram'),
    ('break',),

    ('h1', 'Conclusion'),
    ('p', 'The requirements engineering process consolidated the 30 original functional requirements into 21 and added 10 '
          'requirements that the project description promised but no requirement covered, giving a revised baseline of 31. '
          'The ten non-functional requirements are retained. The original interaction matrix, the resolution tables and '
          'the mapping table record every change, and the revised matrix shows no remaining conflict or overlap. The eight '
          'diagrams give complementary behavioral, structural, data and contextual views of the platform.'),
    ('sub', 'Source materials and modeling notes'),
    ('p', 'Requirements, stakeholders and end-users come from the group’s SRS draft (version 1.3). Diagram notation follows '
          'the section material of the course for each diagram type. FR-10 (role access) applies to every use case, so it '
          'is not drawn as a separate one. The Level 1 data flow diagram is balanced with the context diagram.'),
    ('sub', 'All Drawio Links Used For the Diagrams:'),
    ('links',),
]
