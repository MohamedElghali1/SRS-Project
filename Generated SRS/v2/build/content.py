# All the text of the SRS, version 2 (follows the lecturer's brief). Edit here, then run build.py.
# DOC is the document from top to bottom. **double stars** make bold text.
# The smell-detection tables are read from "Generated QA/arta_results.json" (written by run_arta.py).
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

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

GD = 'Generated Diagrams/v2/'
DIAGRAMS = [  # (link text, drawio file)
    ('Context Diagram', GD + '02_context.drawio'),
    ('Use Case Diagram', GD + '01_use_case.drawio'),
    ('Class Diagram', GD + '08_class.drawio'),
    ('Sequence Diagram 1', GD + '03_sequence_booking.drawio'),
    ('Sequence Diagram 2', GD + '04_sequence_payment.drawio'),
    ('Activity Diagram', GD + '07_activity.drawio'),
    ('State Machine Diagram: Booking', GD + '09_state_booking.drawio'),
    ('State Machine Diagram: Leak Sensor Device', GD + '05_state_machine.drawio'),
    ('Data Flow Diagram', GD + '06_data_flow.drawio'),
    ('Screen Navigation', GD + '10_navigation.drawio'),
]
OTHER_LINKS = [('Working prototype (download the folder and open index.html)', 'Generated Prototype/index.html'),
               ('Smell detection script', 'Generated QA/run_arta.py'),
               ('Smell detection full results', 'Generated QA/arta_report.html')]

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

NFR = [  # as the group first wrote them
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

NFR_REVISED = [  # after the quality assessment of section 9
    ('Performance', 'The system shall load each page within 3 seconds while up to 500 users use it at the same time.'),
    ('Security', 'The system shall store passwords only as salted hashes.'),
    ('Privacy', 'The system shall show a user’s personal data only to that user, to administrators and, for the address and phone number of an accepted booking, to the booked technician.'),
    ('Availability', 'The system shall be available for at least 99% of each calendar month.'),
    ('Reliability', 'The system shall back up the database once every 24 hours and keep each backup for 30 days.'),
    ('Scalability', 'The system shall support at least 500 users at the same time while meeting NFR-01.'),
    ('Usability', 'The system shall enable at least 90% of first-time customers in a usability test to create a service request within 3 minutes without help.'),
    ('Localization', 'The system shall show every page and email in Arabic or English, as chosen by the user.'),
    ('Portability', 'The system shall support, at the time of release, the two latest major versions of Chrome, Edge, Firefox and Safari on screens 360 pixels wide or larger.'),
    ('Maintainability', 'The system shall be built as separate modules (accounts, requests, bookings, payments, reviews and administration) that use each other only through defined interfaces.'),
    ('Security', 'The system shall use HTTPS for every page and data transfer.'),
]

CONFLICT_PAIRS = [(3, 24), (6, 20), (9, 17), (12, 19)]
OVERLAP_PAIRS = [(4, 14), (7, 27), (8, 18), (10, 23), (13, 26), (21, 27)]

# --- Final baseline ------------------------------------------------------------
REVISED = [
    ('Log In and Log Out', 'The system shall allow a registered user to log in with their email and password and to log out.', 'Registered User'),
    ('Create Service Request', 'The system shall allow a customer to create a service request with a category, description, address, preferred date and preferred time.', 'Customer'),
    ('Pay After Completion', 'The system shall allow a customer to pay for a booking through the payment gateway only while its status is Completed, and shall set the status to Paid when the gateway approves the payment.', 'Customer'),
    ('Manage Profile and Addresses', 'The system shall allow a customer to edit their profile information and to add, edit and delete saved addresses.', 'Customer'),
    ('Accept Quotation', 'The system shall allow a customer to accept one quotation for a service request. On acceptance, the system shall create a booking with the status Confirmed.', 'Customer'),
    ('Update Booking Status', 'The system shall allow a technician to change the status of their booking from Confirmed to On the Way, then to In Progress, then to Completed.', 'Technician'),
    ('Register Account', 'The system shall allow a guest to register as a Customer or a Technician after checking that the email and phone number are unique.', 'Guest'),
    ('Cancel Booking', 'The system shall allow a customer to cancel a booking only while its status is Confirmed, and shall then set the status to Cancelled.', 'Customer'),
    ('Manage Offered Services', 'The system shall allow a technician to select and edit the service categories they offer.', 'Technician'),
    ('Enforce Role Access', 'The system shall allow each user to start only the functions that the actor interaction matrix (section 6) marks with I for their role.', 'System'),
    ('Send Notifications', 'The system shall notify the affected user, in the platform and by email, as soon as one of these events happens: a matching service request, a received quotation, an accepted quotation, a booking status change, a cancellation, a payment result, a verification decision, a complaint decision or an account suspension.', 'System'),
    ('Compare Quotations', 'The system shall allow a customer to view all quotations for their request, sorted by price, and to compare them by price and technician rating.', 'Customer'),
    ('Rate and Review Technician', 'The system shall allow a customer to rate and review the technician after the booking status is Completed.', 'Customer'),
    ('Upload ID for Verification', 'The system shall allow a technician to upload an identity document for verification, and to upload a replacement document if an administrator rejects the identity document.', 'Technician'),
    ('Match Request to Technicians', 'The system shall send each service request only to approved technicians who offer its category, serve the address area, are available at the preferred date and time and have no other booking then.', 'System'),
    ('Track Booking Status', 'The system shall allow a customer to view the current status of their booking.', 'Customer'),
    ('Attach Photos', 'The system shall allow a customer to attach photos to a service request.', 'Customer'),
    ('Block Suspended Account', 'The system shall block a suspended account from logging in and show the reason.', 'System'),
    ('Reset Password', 'The system shall allow a registered user to reset a forgotten password using a link sent by email.', 'Registered User'),
    ('Send Complaint', 'The system shall allow a customer to send a complaint about one of their own bookings.', 'Customer'),
    ('Browse Service Categories', 'The system shall allow guests and customers to browse all service categories.', 'Guest / Customer'),
    ('Submit Quotation', 'The system shall allow an approved technician to submit a quotation with a price and a note for a service request they received.', 'Technician'),
    ('Set Service Areas and Availability', 'The system shall allow a technician to set the areas they serve and the days and hours they are available.', 'Technician'),
    ('View Earnings and Reviews', 'The system shall allow a technician to view their earnings from Paid bookings and the approved reviews they received.', 'Technician'),
    ('Verify Technician', 'The system shall allow an administrator to approve or reject a technician after reviewing the identity document, giving a reason for a rejection.', 'Administrator'),
    ('Manage User Accounts', 'The system shall allow an administrator to view, suspend and reactivate user accounts, recording the reason for a suspension.', 'Administrator'),
    ('Manage Service Categories', 'The system shall allow an administrator to add, edit and remove service categories.', 'Administrator'),
    ('Handle Complaints', 'The system shall allow an administrator to review each complaint, record a decision and close it.', 'Administrator'),
    ('Approve Review', 'The system shall publish a review, and count its rating, only after an administrator approves it.', 'Administrator'),
    ('View Reports', 'The system shall allow an administrator to view all bookings with their status and reports on the numbers of requests, bookings, payments and complaints.', 'Administrator'),
    ('Raise Leak Service Request', 'The system shall create a plumbing service request for the customer’s saved address when the customer’s leak sensor reports a confirmed leak.', 'Leak Sensor Device'),
]

# original ID -> (revised ID or None, disposition)
MAPPING = {
    1: (1, 'Retained'), 2: (2, 'Retained'), 3: (3, 'Clarified (conflict with OFR-24)'),
    4: (4, 'Consolidated with OFR-14'), 5: (5, 'Retained'), 6: (None, 'Removed (conflict with OFR-20)'),
    7: (6, 'Consolidated with OFR-27'), 8: (7, 'Consolidated with OFR-18'), 9: (8, 'Clarified (conflict with OFR-17)'),
    10: (9, 'Consolidated with OFR-23'), 11: (10, 'Retained'), 12: (11, 'Clarified (conflict with OFR-19)'),
    13: (12, 'Consolidated with OFR-26'), 14: (4, 'Consolidated with OFR-04'), 15: (13, 'Retained'),
    16: (14, 'Retained'), 17: (None, 'Removed (conflict with OFR-09)'), 18: (7, 'Consolidated with OFR-08'),
    19: (None, 'Removed (conflict with OFR-12)'), 20: (15, 'Clarified (replaces OFR-06)'),
    21: (16, 'Clarified (boundary with OFR-27)'), 22: (17, 'Retained'), 23: (9, 'Consolidated with OFR-10'),
    24: (None, 'Removed (conflict with OFR-03)'), 25: (18, 'Retained'), 26: (12, 'Consolidated with OFR-13'),
    27: (6, 'Consolidated with OFR-07'), 28: (19, 'Retained'), 29: (20, 'Clarified (own bookings only)'),
    30: (21, 'Clarified (guests can browse too)'),
}

# --- Actor x function matrix. I = the actor starts it, R = the actor receives it or takes part -----
ACTORS = ['Guest', 'Customer', 'Technician', 'Administrator', 'Payment Gateway', 'Email Service', 'Leak Sensor']
INTERACT = [  # one string per FR, one character per actor above ('.' = no interaction)
    '.III...', '.IR....', '.IR.R..', '.I.....', '.IR....', '.RI....', 'I......', '.IR....', '..I....', 'RRRR...',
    '.RR..R.', '.I.....', '.IR....', '..IR...', '..R....', '.I.....', '.IR....', '.RR....', '.III.R.', '.I.R...',
    'II.....', '.RI....', '..I....', '..I....', '..RI...', '.RRI...', '...I...', '.R.I...', '..RI...', '...I...',
    '.RR...I',
]

# --- Traceability: use case, other diagrams, prototype screen -------------------
TRACE = [
    ('Log In and Log Out', 'Sequence 1', 'Log in'),
    ('Create Service Request', 'Sequence 1, DFD 2.0', 'New request'),
    ('Pay for Booking', 'Sequence 2, Booking states', 'My bookings'),
    ('Manage Profile and Addresses', 'Class', 'Profile'),
    ('Compare and Accept Quotation', 'Sequence 1, Booking states', 'Quotations'),
    ('Update Booking Status', 'Sequence 2, Booking states', 'Technician: My bookings'),
    ('Register Account', 'Activity', 'Register'),
    ('Cancel Booking', 'Booking states', 'My bookings'),
    ('Manage Services, Areas and Availability', 'Activity', 'Technician: Services'),
    ('(applies to all use cases)', 'Interaction matrix', 'Menu per role'),
    ('Send Notifications', 'Sequences 1 and 2, DFD 6.0', 'Notifications'),
    ('Compare and Accept Quotation', 'Sequence 1', 'Quotations'),
    ('Rate and Review Technician', 'Sequence 2', 'My bookings'),
    ('Upload ID for Verification', 'Activity', 'Verification'),
    ('Send Request to Technicians', 'Sequence 1, DFD 2.0', 'Technician: Requests'),
    ('Track Booking Status', 'Booking states', 'My bookings'),
    ('Attach Photos', 'Class (Photo)', 'New request'),
    ('Block Suspended Account', 'Sequence 1', 'Log in'),
    ('Reset Password', 'Context, DFD 1.0', 'Log in (simulated)'),
    ('Send Complaint', 'Class, DFD 5.0', 'My bookings'),
    ('Browse Service Categories', 'Context, DFD 1.0', 'Services'),
    ('Submit Quotation', 'Sequence 1, DFD 3.0', 'Technician: Requests'),
    ('Manage Services, Areas and Availability', 'Activity, Class', 'Technician: Services'),
    ('View Earnings and Reviews', 'DFD 4.0', 'Earnings'),
    ('Verify Technician', 'Activity', 'Admin: Verify'),
    ('Manage User Accounts', 'DFD 7.0', 'Admin: Users'),
    ('Manage Service Categories', 'DFD 7.0', 'Admin: Categories'),
    ('Handle Complaints', 'Class, DFD 7.0', 'Admin: Complaints & reviews'),
    ('Approve Review', 'Class, DFD 7.0', 'Admin: Complaints & reviews'),
    ('View Reports', 'DFD 7.0', 'Admin: Reports'),
    ('Raise Leak Service Request', 'Leak sensor states', 'New request (leak simulation)'),
]

SCREENSHOTS = [  # (file, caption)
    ('home', 'Guest: service categories (FR-21)'),
    ('register', 'Guest: create an account (FR-07)'),
    ('login', 'Log in, with a suspended account refused (FR-01, FR-18, FR-19)'),
    ('c-new', 'Customer: create a service request and simulate a leak (FR-02, FR-17, FR-31)'),
    ('c-quotes', 'Customer: compare and accept quotations (FR-12, FR-05)'),
    ('c-bookings', 'Customer: track, cancel, pay, review and complain (FR-16, FR-08, FR-03, FR-13, FR-20)'),
    ('c-profile', 'Customer: profile and addresses (FR-04)'),
    ('t-verify', 'Technician: upload identity document (FR-14)'),
    ('t-services', 'Technician: services, areas and availability (FR-09, FR-23)'),
    ('t-requests', 'Technician: matching requests and quotations (FR-15, FR-22)'),
    ('t-jobs', 'Technician: update booking status (FR-06)'),
    ('t-earnings', 'Technician: earnings and reviews (FR-24)'),
    ('a-verify', 'Administrator: verify technicians (FR-25)'),
    ('a-users', 'Administrator: user accounts (FR-26)'),
    ('a-categories', 'Administrator: service categories (FR-27)'),
    ('a-moderation', 'Administrator: complaints and reviews (FR-28, FR-29)'),
    ('a-reports', 'Administrator: reports and all bookings (FR-30)'),
]

# --- Smell detection: our judgement of every finding ARTA reported --------------
TP, FP, PA = 'True Positive', 'False Positive', 'Partially Accurate'
STATUS_NAME = (FP, 'It is the name of a booking status, a defined term.')
JUDGE = {  # (set, requirement, matched word) -> (verdict, reason)
    ('baseline', 'FR-03', 'Completed'): STATUS_NAME,
    ('baseline', 'FR-05', 'which'): (TP, '“which creates a booking” can refer to the request or to accepting it.'),
    ('baseline', 'FR-06', 'Way'): STATUS_NAME,
    ('baseline', 'FR-06', 'Completed'): STATUS_NAME,
    ('baseline', 'FR-08', 'Way'): STATUS_NAME,
    ('baseline', 'FR-10', 'limit'): (PA, '“limit” is clear, but the allowed pages and actions per role were never listed.'),
    ('baseline', 'FR-11', 'new'): (FP, '“a new quotation” means just created, not a judgement.'),
    ('baseline', 'FR-13', 'Completed'): STATUS_NAME,
    ('baseline', 'FR-14', 'require'): (FP, '“require” states an obligation precisely.'),
    ('baseline', 'FR-15', 'free'): (PA, 'Not subjective, but ambiguous: “free” could mean without charge or not booked.'),
    ('baseline', 'FR-23', 'available'): (FP, 'Availability is a value the technician sets, so it is objective.'),
    ('baseline', 'NFR-03', 'personal'): (FP, '“personal data” is a legal term (Law No. 151 of 2020).'),
    ('baseline', 'NFR-03', 'private'): (PA, '“private” adds nothing; the real fault is that it forbids the booked technician from seeing the address.'),
    ('baseline', 'NFR-04', 'least'): (FP, '“at least 99%” is a measurable lower limit.'),
    ('baseline', 'NFR-05', 'back'): (FP, '“back up” is a verb, not an unclear adverb.'),
    ('baseline', 'NFR-05', 'every'): (FP, '“every day” is a measurable frequency.'),
    ('baseline', 'NFR-06', 'least'): (FP, '“at least 500 users” is a measurable lower limit.'),
    ('baseline', 'NFR-07', 'simple'): (TP, '“simple enough” cannot be tested.'),
    ('baseline', 'NFR-07', 'new'): (PA, 'The test group should be defined (first-time customers), but “new” is not subjective.'),
    ('baseline', 'NFR-09', 'most'): (TP, '“most common web browsers” does not say which browsers.'),
    ('baseline', 'NFR-10', 'new'): (FP, '“new features” is clear. The vague word in this sentence is “easily”.'),
    ('original', 'FR-03', 'completed'): STATUS_NAME,
    ('original', 'FR-05', 'which'): (TP, 'Unclear what “which” refers to.'),
    ('original', 'FR-06', 'every'): (FP, '“every” is exact. The real fault is the conflict with OFR-20.'),
    ('original', 'FR-06', 'new'): (FP, 'Means just created.'),
    ('original', 'FR-09', 'not'): (TP, 'A negative statement; rewritten as a positive rule (FR-08).'),
    ('original', 'FR-11', 'limit'): (PA, 'The allowed pages and actions were never listed.'),
    ('original', 'FR-12', 'new'): (FP, 'Means just created.'),
    ('original', 'FR-15', 'completed'): STATUS_NAME,
    ('original', 'FR-18', 'completed'): (FP, 'Ordinary verb with a clear meaning.'),
    ('original', 'FR-19', 'every'): (FP, '“every hour” is measurable.'),
    ('original', 'FR-20', 'free'): (PA, 'Ambiguous rather than subjective.'),
    ('original', 'FR-24', 'require'): (FP, 'States an obligation.'),
    ('original', 'FR-24', 'full'): (FP, '“full payment” means the whole amount.'),
    ('original', 'FR-27', 'Way'): STATUS_NAME,
    ('original', 'NFR-03', 'personal'): (FP, 'Legal term.'),
    ('original', 'NFR-03', 'private'): (PA, 'The real fault is the missed contradiction.'),
    ('original', 'NFR-04', 'least'): (FP, 'Measurable limit.'),
    ('original', 'NFR-05', 'back'): (FP, 'Part of the verb “back up”.'),
    ('original', 'NFR-05', 'every'): (FP, 'Measurable frequency.'),
    ('original', 'NFR-06', 'least'): (FP, 'Measurable limit.'),
    ('original', 'NFR-07', 'simple'): (TP, 'Cannot be tested.'),
    ('original', 'NFR-07', 'new'): (PA, 'The test group should be defined.'),
    ('original', 'NFR-09', 'most'): (TP, 'Does not say which browsers.'),
    ('original', 'NFR-10', 'new'): (FP, 'Clear; “easily” was the vague word.'),
}

ARTA = json.loads((ROOT / 'Generated QA' / 'arta_results.json').read_text(encoding='utf-8'))


def label(set_name, req):
    return 'O' + req if set_name == 'original' and req.startswith('FR') else req


def judged(set_name):
    """Every finding of a run with our verdict. A finding without a verdict stops the build."""
    return [(f, *JUDGE[(set_name, f['req'], f['word'])]) for f in ARTA[set_name]['findings']]


def counts(set_name):
    verdicts = [v for _, v, _ in judged(set_name)]
    return [verdicts.count(v) for v in (TP, PA, FP)]


def fr(n):
    return f'FR-{n:02d}'


def ofr(n):
    return f'OFR-{n:02d}'


assert len(ORIGINAL) == 30 and len(REVISED) == 31 and len(MAPPING) == 30 == len(ORIGINAL)
assert {v[0] for v in MAPPING.values() if v[0]} == set(range(1, 22))
assert len(INTERACT) == len(TRACE) == len(REVISED) and all(len(s) == len(ACTORS) for s in INTERACT)

TABLES, FIGURES = [], []


def table(title, header, rows, weights, style='TableText'):
    TABLES.append(f'Table {len(TABLES) + 1}. {title}')
    return [('caption', TABLES[-1]), ('table', header, rows, weights, style)]


def figure(index, title, *reserve):
    FIGURES.append(f'Figure {len(FIGURES) + 1}. {title}')
    return [('figure', index, FIGURES[-1], *reserve)]


def shot(name, title, max_inches):
    FIGURES.append(f'Figure {len(FIGURES) + 1}. {title}')
    return [('image', f'Generated Prototype/screenshots/{name}.png', FIGURES[-1], max_inches)]


def scenario(title, rows):
    return table(title, ['Item', 'Description'], rows, [1.8, 8.2])


smell_names = sorted({f['smell'] for s in ('original', 'baseline', 'corrected') for f in ARTA[s]['findings']}
                     | {'Loopholes', 'Negative Statement', 'Vague Pronoun', 'Comparatives', 'Superlatives'})
base_tp, base_pa, base_fp = counts('baseline')
orig_tp, orig_pa, orig_fp = counts('original')
base_total = base_tp + base_pa + base_fp

# --- The document -------------------------------------------------------------
BODY = [
    ('h1', '1. Introduction to the Software'),
    ('sub', 'Software name'),
    ('p', 'Home Maintenance Service Platform (HMSP).'),
    ('sub', 'Purpose'),
    ('p', 'HMSP is a web-based marketplace, used from computers and mobile browsers, that connects customers with home '
          'maintenance technicians for work such as plumbing, electrical, air conditioning, appliances, carpentry, '
          'painting and cleaning. This document specifies what the platform must do and how it is modelled.'),
    ('sub', 'Problem it solves'),
    ('p', 'People usually find technicians through relatives, neighbours or a number on a sticker, so they cannot compare '
          'prices, check quality or keep a record, while technicians depend on word of mouth and lose time on wasted '
          'visits. HMSP verifies technicians, sends each request to technicians who can actually serve it, makes prices '
          'comparable and keeps a traceable record of every job.'),
    ('sub', 'How the system works'),
    ('p', 'A customer describes a problem with photos and a preferred date and time. The system sends the request to '
          'approved technicians who offer that service, serve the area and are available. They reply with quotations; the '
          'customer compares and accepts one, which creates a booking. The technician updates the booking status, the '
          'customer pays through the platform after completion and then rates the technician. The platform uses a '
          'client–server design with one central database.'),
    ('sub', 'Main features and services'),
    *table('Main features', ['Feature', 'What it offers', 'Requirements'], [
        ['Accounts and verification', 'Registration, log in, password reset, role access and identity verification.', 'FR-01, 07, 10, 14, 18, 19, 25'],
        ['Profiles and catalogue', 'Profiles, saved addresses, service categories, areas and availability.', 'FR-04, 09, 21, 23, 27'],
        ['Requests and quotations', 'Requests with photos, matching, quotations and comparison.', 'FR-02, 05, 12, 15, 17, 22'],
        ['Bookings and payment', 'Status tracking, cancellation and payment after completion.', 'FR-03, 06, 08, 16'],
        ['Trust and support', 'Ratings, reviews, complaints and account management.', 'FR-13, 20, 26, 28, 29'],
        ['Information', 'Notifications, earnings and reports.', 'FR-11, 24, 30'],
        ['Leak sensor', 'A confirmed leak raises a plumbing request automatically.', 'FR-31'],
    ], [2.6, 5.4, 2.6]),
    ('sub', 'Scope'),
    ('p', 'In scope: accounts for customers, technicians and administrators; technician verification; profiles and saved '
          'addresses; service categories, areas and availability; service requests with photos; quotations; bookings and '
          'status tracking; payment after completion; ratings and reviews with moderation; complaints; reports; '
          'notifications; and an optional leak sensor that raises a plumbing request.'),
    ('p', 'Outside the baseline: native mobile applications, technician companies with several employees, selling spare '
          'parts or materials, in-app chat, live location tracking, calculating the platform’s commission and building the '
          'leak sensor hardware. The Payment Gateway, Email Service and Leak Sensor Device are external systems.'),
    ('sub', 'Goals'),
    ('p', 'Help customers find a trusted technician near them at a clear price; give technicians a steady source of work in '
          'their area; protect personal data in line with Egyptian Law No. 151 of 2020; and give the platform owner a '
          'trusted, growing marketplace.'),
    ('sub', 'Document conventions'),
    ('p', 'Guest, Customer, Technician and Administrator are the role names; Registered User means any signed-in user. A '
          'Service Request is work posted by a customer, a Quotation is a technician’s price offer and a Booking is '
          'created when a quotation is accepted. A booking is Confirmed, On the Way, In Progress, Completed, Paid or '
          'Cancelled. The requirements as first written are numbered OFR-01 to OFR-30; the final baseline is numbered '
          'FR-01 to FR-31. Diagrams, screens and sections 6 to 8 refer to the final IDs.'),
    ('break',),

    ('h1', '2. Stakeholders & End-Users'),
    ('p', 'A stakeholder is any person, group or organization that has an interest in the system or is affected by it.'),
    *table('Stakeholders', ['Stakeholder', 'Role and interaction with the system', 'Needs and expectations'], [
        ['Customers (homeowners / tenants)', 'Post requests, choose quotations, pay and review.', 'A trusted technician quickly, at a clear price.'],
        ['Technicians / service providers', 'Receive requests, send quotations and carry out bookings.', 'More customers in their area and an easy way to manage work and earnings.'],
        ['Platform Owner (business)', 'Funds the system; follows activity through the administrator’s reports.', 'Trust, growth and income from completed bookings.'],
        ['Administrators', 'Run the platform daily: verify technicians, manage categories, solve complaints.', 'Clear queues and enough information to decide fairly.'],
        ['Government / regulators', 'Do not use the system; set rules it must follow.', 'Personal data handled under Law No. 151 of 2020.'],
    ], [2.6, 4, 3.6]),
    ('sub', 'End-Users'),
    ('p', 'End-users are the people who directly interact with the system.'),
    *table('End-users', ['End-user', 'Role and interaction', 'Needs and expectations', 'Restrictions'], [
        ['Guest', 'Visitor without an account. Views service categories and registers.',
         'To see what the platform offers before registering.', 'Cannot create requests or see technician contact data.'],
        ['Customer', 'Manages profile and addresses, creates requests, compares quotations, books, cancels, pays, reviews and complains.',
         'Fast matching, comparable prices, known status and safe payment.', 'Sees only their own requests, bookings and payments.'],
        ['Technician', 'Manages services, areas and availability, quotes, updates booking status and views earnings.',
         'Only relevant requests, a fair reputation and a record of income.', 'Receives no requests until approved.'],
        ['Administrator', 'Manages users and categories, verifies technicians, handles complaints, approves reviews and views reports.',
         'One place to supervise the platform.', 'Cannot create requests or quotations for other users.'],
    ], [1.8, 3.8, 2.8, 2.4]),
    ('sub', 'Actor relationships'),
    *table('Actor relationships', ['Actors', 'Relationship', 'Description'], [
        ['Customer, Technician, Administrator → Registered User', 'Generalization',
         'All three are registered users and inherit logging in, logging out and resetting the password.'],
        ['Guest → Customer or Technician', 'Becomes, by registering', 'A change of role, not a generalization.'],
        ['Customer ↔ Technician', 'Linked through the booking',
         'The customer posts a request, the technician quotes, accepting creates a booking, then the customer pays and reviews.'],
        ['Administrator ↔ Technician', 'Supervision', 'The administrator verifies the technician and can suspend the account.'],
        ['Administrator ↔ Customer', 'Support', 'The administrator handles complaints, approves reviews and manages accounts.'],
        ['Payment Gateway, Email Service, Leak Sensor Device', 'Secondary (system) actors',
         'Used to take payments, send email and receive leak events.'],
    ], [3.4, 2.2, 5]),
    ('break',),

    ('h1', '3. Functional Requirements'),
    ('h2', '3.1 Functional requirements (final baseline)'),
    ('p', 'These 31 requirements are the result of resolving conflicts and overlaps (section 5) and of the quality '
          'assessment (section 9).'),
    *table('Functional requirements', ['ID', 'Requirement', 'Description', 'Actor'],
           [[fr(i), n, d, a] for i, (n, d, a) in enumerate(REVISED, 1)], [0.9, 2.4, 6.4, 1.7]),
    ('break',),
    ('h2', '3.2 Requirements as first written'),
    ('p', 'Each group member wrote 10 of these 30 requirements on their own, before the group put the list together. They '
          'are kept unchanged as the record that sections 5 and 9 analyse.'),
    *table('Original functional requirements', ['ID', 'Requirement', 'Original description', 'Actor', 'Written by'],
           [[ofr(i), n, d, a, w] for i, (n, d, a, w) in enumerate(ORIGINAL, 1)], [1.2, 2, 4.8, 1.55, 1.5]),
    ('break',),

    ('h1', '4. Non-Functional Requirements'),
    *table('Non-functional requirements', ['ID', 'Category', 'Requirement'],
           [[f'NFR-{i:02d}', c, d] for i, (c, d) in enumerate(NFR_REVISED, 1)], [1.2, 1.8, 7]),
    ('p', 'The wording the group first used, and why it changed, is recorded in section 9.7.'),

    ('section', 'landscape'),
    ('h1', '5. Requirements Conflict & Overlap'),
    ('h2', '5.1 Requirement interaction matrix before resolution'),
    ('p', 'Rows and columns are OFR-01 to OFR-30. 1 = conflict, 1000 = overlap, 0 = independent, — = self-intersection.'),
    ('matrix', 30, {**{p: '1' for p in CONFLICT_PAIRS}, **{p: '1000' for p in OVERLAP_PAIRS}}),
    ('section', 'portrait'),
    ('p', 'Combining the separately written requirements showed 4 conflicts and 6 overlaps. Two requirements conflict when '
          'both cannot be satisfied as written; they overlap when they repeat or closely cover the same function.'),
    ('h2', '5.2 Conflicts'),
    *table('Conflict resolution', ['Original IDs', 'Conflict', 'Resolution'], [
        ['OFR-03 / OFR-24', 'Payment only after completion vs. full payment before the job starts.',
         'Keep payment after completion, so the customer pays only for work that was done. Remove OFR-24.'],
        ['OFR-06 / OFR-20', 'Send to every technician in the category vs. only to those in the area who are free.',
         'Keep the filtered rule and require approved technicians. Remove OFR-06.'],
        ['OFR-09 / OFR-17', 'No cancellation once the technician is traveling vs. cancellation at any time.',
         'Keep the limit: cancellation only while the booking is Confirmed. Remove OFR-17.'],
        ['OFR-12 / OFR-19', 'A separate notification for every event vs. one email digest every hour.',
         'Keep immediate notifications, because status changes are time-sensitive. Remove OFR-19.'],
    ], [1.8, 3.6, 4.8]),
    ('h2', '5.3 Overlapping and duplicated requirements'),
    *table('Overlap and dependency resolutions', ['Original IDs', 'Resolution and boundary'], [
        ['OFR-04 / OFR-14', 'Saved addresses are part of the customer profile: merged into one requirement.'],
        ['OFR-07 / OFR-27', '“Completed” is one of the booking statuses: marking a job finished is merged into updating the status.'],
        ['OFR-08 / OFR-18', 'Checking that email and phone are unique is a step of registration: merged.'],
        ['OFR-10 / OFR-23', 'Selecting and editing offered services is the same action: merged.'],
        ['OFR-13 / OFR-26', 'Viewing and comparing quotations is one screen: merged.'],
        ['OFR-21 / OFR-27', 'Kept separate: the technician writes the status and the customer reads it.'],
        ['OFR-01 / OFR-25', 'A dependency, not an overlap: blocking a suspended account is an exception to logging in.'],
        ['OFR-02 / OFR-22', 'A dependency, not an overlap: attaching photos is an optional extension of creating a request.'],
    ], [1.8, 8.2]),
    ('h2', '5.4 Inconsistent requirements'),
    *table('Inconsistencies and how they were resolved', ['Where', 'Inconsistency', 'Resolution'], [
        ['OFR-02, OFR-20', 'A request has a preferred date, but matching needs a time.', 'A request has a preferred date and time (FR-02, FR-15).'],
        ['OFR-07, OFR-27', '“Finished” and “Completed” name the same status.', 'Only “Completed” is used.'],
        ['OFR-16, OFR-05', 'A technician “accepts jobs”, but it is the customer who accepts a quotation.', 'Reworded: only approved technicians receive requests (FR-15).'],
        ['OFR-30, Guest role', 'Only customers could browse categories, although guests see them before registering.', 'Guests and customers browse (FR-21).'],
        ['OFR-29, role access', '“Any booking” would let a customer complain about someone else’s booking.', 'Own bookings only (FR-20).'],
        ['“job” and “booking”', 'Two words for the same thing across requirements and diagrams.', '“Booking” everywhere; “Service Request” before acceptance.'],
        ['NFR-03, FR-06', 'Data visible only to the user and administrator, yet the technician needs the address.', 'The booked technician may see the address and phone number.'],
    ], [2, 4.4, 3.8]),
    ('break',),
    ('h2', '5.5 Original-to-final mapping'),
    *table('Requirement traceability and disposition', ['Original ID', 'Final ID', 'Disposition'],
           [[ofr(i), fr(MAPPING[i][0]) if MAPPING[i][0] else '—', MAPPING[i][1]] for i in range(1, 31)]
           + [['—', 'FR-22 to FR-31', 'Added: promised by the project description but not covered by any original requirement']],
           [1.8, 1.8, 6.4], 'TableSmall'),
    ('section', 'landscape'),
    ('h2', '5.6 Requirement interaction matrix after resolution'),
    ('p', 'Rows and columns are FR-01 to FR-31. 1 = conflict, 1000 = overlap, 0 = none identified, — = self.'),
    ('matrix', 31, {}),
    ('p', 'Audit result: 465 unique requirement pairs reviewed; no conflict or overlap remains.'),
    ('section', 'portrait'),

    ('h1', '6. Interaction Matrix'),
    ('p', 'Interaction between actors and system functions. **I** = the actor starts the function, **R** = the actor '
          'receives its result or takes part, blank = no interaction. Functions with no I are started by the system.'),
    *table('Actor and function interaction matrix', ['Function', *ACTORS],
           [[f'{fr(i)} {n}', *['' if c == '.' else c for c in INTERACT[i - 1]]] for i, (n, _, _) in enumerate(REVISED, 1)],
           [3.9, 0.9, 1.25, 1.35, 1.45, 1.1, 0.95, 0.95], 'TableSmall'),
    ('section', 'landscape'),

    ('h1', '7. System Diagrams'),
    ('h2', '7.1 Context Diagram'),
    *figure(0, 'Context diagram of the platform', 1.9),
    ('section', 'portrait'),
    ('h2', '7.2 Use Case Diagram'),
    *figure(1, 'Use case diagram: actors, use cases, relationships and system boundary', 1.5),
    ('break',),
    ('sub', 'Use case scenarios'),
    *scenario('Scenario 1: log in, request a service and book (sequence diagram 1)', [
        ['Actors', 'Customer, Technician'],
        ['Precondition', 'Both have accounts and the technician is approved.'],
        ['Main flow', '1. Customer logs in (FR-01). 2. Creates a request with photos (FR-02, FR-17). 3. System sends it to matching '
                      'technicians and notifies them (FR-15, FR-11). 4. Technician sends a quotation (FR-22). 5. Customer compares '
                      'quotations (FR-12). 6. Customer accepts one (FR-05).'],
        ['Alternative', 'Wrong password, or suspended account: an error or the suspension reason is shown (FR-18).'],
        ['Postcondition', 'A booking with status Confirmed exists and the technician is notified.'],
    ]),
    *scenario('Scenario 2: complete the booking and pay (sequence diagram 2)', [
        ['Actors', 'Technician, Customer, Payment Gateway'],
        ['Precondition', 'The booking is Confirmed.'],
        ['Main flow', '1. Technician sets On the Way, In Progress, Completed (FR-06); the customer is notified each time. 2. Customer '
                      'pays (FR-03); the gateway approves and the booking becomes Paid. 3. Customer may rate and review (FR-13).'],
        ['Alternative', 'Payment declined: an error is shown and the booking stays Completed.'],
        ['Postcondition', 'The booking is Paid; any review waits for approval (FR-29).'],
    ]),
    *scenario('Scenario 3: register and verify a technician (activity diagram)', [
        ['Actors', 'Guest who becomes a Technician, Administrator'],
        ['Precondition', 'None.'],
        ['Main flow', '1. Registers as a technician (FR-07). 2. Uploads an identity document (FR-14). 3. Administrator approves it '
                      '(FR-25). 4. Technician selects services, areas and availability (FR-09, FR-23).'],
        ['Alternative', 'Email or phone already used: registration is refused. Rejected: the reason is sent and another document may be uploaded.'],
        ['Postcondition', 'The technician can receive service requests.'],
    ]),
    ('section', 'landscape'),
    ('h2', '7.3 Class Diagram'),
    *figure(2, 'Class diagram: classes, attributes, operations, relationships and multiplicity'),
    ('section', 'portrait'),
    ('h2', '7.4 Sequence Diagrams'),
    *figure(3, 'Sequence diagram 1: log in, request a service and book a technician'),
    ('break',),
    *figure(4, 'Sequence diagram 2: complete the booking and pay', 0.8),
    ('break',),
    ('h2', '7.5 Activity Diagram'),
    *figure(5, 'Activity diagram: register and verify a technician'),
    ('section', 'landscape'),
    ('h2', '7.6 State Machine Diagrams'),
    *figure(6, 'State machine of a Booking', 1.6),
    ('break',),
    *figure(7, 'State machine of the Leak Sensor Device', 0.8),
    ('section', 'portrait'),
    ('h2', '7.7 Data Flow Diagram'),
    *figure(8, 'Level 1 data flow diagram, balanced with the context diagram'),
    ('break',),

    ('h1', '8. UI/UX Implementation'),
    ('p', 'The prototype is a working web application written in HTML, CSS and JavaScript with no dependencies. Open '
          '**Generated Prototype/index.html** in a browser. It enforces the business rules of the requirements (matching, '
          'cancellation, payment after completion, approval of technicians and reviews, role access); data stays in the '
          'browser, and the Payment Gateway, Email Service and Leak Sensor are simulated. Each screen is labelled with the '
          'requirement IDs it demonstrates. It adapts to desktop and mobile widths and can be used with the keyboard.'),
    ('h2', '8.1 Navigation and user flow'),
    ('p', 'The menu shows only the screens of the current role (FR-10). Arrows show the usual order of work.'),
    *figure(9, 'Screen navigation by role', 2.5),
    *table('Main user flows in the prototype', ['Flow', 'Screens in order', 'Diagram'], [
        ['Request and book', 'Log in → New request → (technician) Requests → Quotations → My bookings', 'Sequence 1'],
        ['Complete and pay', '(technician) My bookings → (customer) My bookings → (admin) Complaints & reviews', 'Sequence 2'],
        ['Register and verify', 'Register → Verification → (admin) Verify → Services', 'Activity'],
        ['Leak', 'New request → Simulate a leak → Quotations', 'Leak sensor states'],
    ], [2.2, 6, 1.8]),
    ('break',),
    ('h2', '8.2 Screens'),
    *[b for name, title in SCREENSHOTS for b in shot(name, title, 3.9)],
    ('break',),
    ('h2', '8.3 Requirements → Diagrams → UI/UX'),
    *table('Traceability of every functional requirement', ['ID', 'Use case', 'Also shown in', 'Prototype screen'],
           [[fr(i), u, o, s] for i, (u, o, s) in enumerate(TRACE, 1)], [0.9, 3.5, 2.9, 2.9], 'TableSmall'),
    ('break',),

    ('h1', '9. Quality Assurance & Smell Detection Report'),
    ('h2', '9.1 Tool information'),
    ('p', '**ARTA (Automatic Requirement Testability Analyzer)**, an open-source research tool '
          '(github.com/m-zakeri/ARTA) that looks for requirement smells that make a requirement hard to test. It has '
          'eight detectors. Four search for words from a dictionary (Subjective Language, Ambiguous Adverbs and '
          'Adjectives, Loopholes, Open-ended terms) and four use part-of-speech tags (Superlatives, Comparatives, Vague '
          'Pronoun, Negative Statement).'),
    ('p', '**How it was run:** ARTA’s online demo was offline and its web application needs a MySQL server, so its '
          'detection code and published word list were run unchanged by a small script that replaces only the database '
          '(Generated QA/run_arta.py). One fault in ARTA had to be bridged: its Vague Pronoun detector passes two '
          'arguments to a function that accepts one. The published word list has no Loopholes words, so that detector '
          'cannot report anything.'),
    ('h2', '9.2 Analyzed documentation'),
    *table('What was submitted to the tool', ['Run', 'Requirements', 'Findings'], [
        [ARTA[k]['label'], str(ARTA[k]['analysed']), str(len(ARTA[k]['findings']))] for k in ('baseline', 'original', 'corrected')
    ], [6.5, 1.8, 1.7]),
    ('h2', '9.3 Detection results'),
    *table('Findings by smell category', ['Smell category', 'Baseline', 'Original', 'After fixes'], [
        [s, *[str(sum(f['smell'] == s for f in ARTA[k]['findings'])) for k in ('baseline', 'original', 'corrected')]]
        for s in smell_names
    ], [5.5, 1.5, 1.5, 1.5]),
    ('p', 'ARTA has no detector for incomplete, inconsistent, redundant or compound requirements, so those categories of '
          'the brief could only be checked by hand (9.5).'),
    ('sub', 'Evidence of execution'),
    ('p', 'Report produced by the run; matched words are highlighted. The full report is Generated QA/arta_report.html.'),
    ('image', 'Generated QA/arta_report.png', 'Evidence: ARTA findings on the baseline requirements', 6.5),
    ('break',),
    ('h2', '9.4 Results evaluation'),
    ('p', f'Baseline: {base_total} findings, of which **{base_tp} True Positive, {base_pa} Partially Accurate and '
          f'{base_fp} False Positive**.'),
    *table('Evaluation of every finding on the baseline', ['ID', 'Word', 'Smell', 'Verdict', 'Reason'],
           [[f['req'], f['word'], f['smell'], v, why] for f, v, why in judged('baseline')], [1, 1.2, 2.1, 1.5, 4.4], 'TableSmall'),
    ('p', f'Original list: {orig_tp + orig_pa + orig_fp} findings, of which **{orig_tp} True Positive, {orig_pa} '
          f'Partially Accurate and {orig_fp} False Positive**.'),
    *table('Evaluation of every finding on the original list', ['ID', 'Word', 'Smell', 'Verdict', 'Reason'],
           [[label('original', f['req']), f['word'], f['smell'], v, why] for f, v, why in judged('original')],
           [1.1, 1.2, 2.1, 1.5, 4.3], 'TableSmall'),
    ('h2', '9.5 Missed issues (False Negatives)'),
    *table('Real problems found by manual review that ARTA did not report', ['Where', 'Problem', 'Type'], [
        ['OFR-03/24, 06/20, 09/17, 12/19', 'Four pairs of requirements contradict each other.', 'Inconsistent'],
        ['OFR-04/14, 07/27, 08/18, 10/23, 13/26', 'The same function is specified twice.', 'Redundant'],
        ['NFR-10', '“features can be added easily” cannot be measured.', 'Vague, non-testable'],
        ['NFR-01, NFR-09', '“under normal use” and “work correctly” give no condition to test.', 'Vague, non-testable'],
        ['FR-11', '“for example” leaves the list of events open.', 'Incomplete'],
        ['FR-02 / FR-15', '“preferred date” in one, “preferred time” in the other.', 'Inconsistent'],
        ['FR-01', '“their credentials” does not say which.', 'Ambiguous'],
        ['FR-14', '“accept jobs” is not something a technician does in this system.', 'Inconsistent'],
        ['FR-05, FR-08', 'No requirement defined the Confirmed, Paid or Cancelled statuses.', 'Incomplete'],
        ['FR-31, NFR-02', 'Several obligations in one sentence.', 'Poorly structured'],
        ['NFR-05, NFR-08', 'No retention period for backups; no statement of what is translated.', 'Incomplete'],
    ], [3, 5.2, 1.8]),
    ('h2', '9.6 Inaccurate findings'),
    ('p', '**Defined names read as vague words.** “Completed” and “On the Way” are booking statuses, yet FR-03, FR-06, '
          'FR-08 and FR-13 were flagged for them.'),
    ('p', '**Measurable limits read as superlatives.** “at least 99%” (NFR-04) and “at least 500 users” (NFR-06) are exactly '
          'what makes those requirements testable.'),
    ('p', '**Words read without their phrase.** “back” in “back up the database” was reported as an ambiguous adverb, and '
          '“require” in FR-14 as subjective language.'),
    ('p', '**Everyday words in the dictionary.** “new” was reported in several requirements where it only means just created '
          'or first-time. In NFR-10 the tool flagged “new” and missed “easily”, the real problem in that sentence.'),
    ('h2', '9.7 Corrective actions'),
    *table('Record of issues and actions on requirements', ['Issue (source)', 'Before', 'After'], [
        ['FR-05 vague pronoun (ARTA)', '“…accept one quotation…, which creates a booking.”', 'Two sentences; the booking is created as Confirmed.'],
        ['FR-10 allowed actions unknown (ARTA, partly)', '“pages and actions allowed for their role”', 'Refers to the actor interaction matrix.'],
        ['FR-15 “free” (ARTA, partly)', '“are free at the preferred time”', '“are available at the preferred date and time and have no other booking then”'],
        ['NFR-07 not testable (ARTA)', NFR[6][1], NFR_REVISED[6][1]],
        ['NFR-09 which browsers (ARTA)', NFR[8][1], NFR_REVISED[8][1]],
        ['NFR-03 contradiction (manual)', NFR[2][1], NFR_REVISED[2][1]],
        ['NFR-10 vague (manual)', NFR[9][1], NFR_REVISED[9][1]],
        ['NFR-01 vague condition (manual)', NFR[0][1], NFR_REVISED[0][1]],
        ['NFR-02 two requirements in one (manual)', NFR[1][1], 'Split into NFR-02 (password hashes) and NFR-11 (HTTPS).'],
        ['NFR-05, NFR-08 incomplete (manual)', 'Daily backup; “support Arabic and English”', '30-day retention added; every page and email translated.'],
        ['FR-01, FR-11 (manual)', '“credentials”; “for example …”', '“email and password”; closed list of events.'],
        ['FR-02, FR-23 date vs time (manual)', '“preferred date”; “times they are available”', '“preferred date and preferred time”; “days and hours”.'],
        ['FR-03, FR-06, FR-08 statuses (manual)', 'Statuses only partly defined', 'Every status and transition stated; matches the Booking state machine.'],
        ['FR-14, FR-31 (manual)', 'Wrong actor wording; three functions in one', 'One function each; matching and notification stay in FR-15 and FR-11.'],
        ['FR-24, FR-29, FR-30 (manual)', 'Earnings and rating undefined; “monitor”', 'Earnings from Paid bookings; rating counts after approval; “view”.'],
        ['Shared numbering (manual)', 'First list and final list both used FR- numbers', 'First list renamed OFR-.'],
        ['Commission (manual)', 'Owner “earns a commission” but no requirement calculates it', 'Commission calculation declared outside the baseline.'],
    ], [2.6, 3.7, 3.7], 'TableSmall'),
    ('p', f'The corrected set was run again: {len(ARTA["corrected"]["findings"])} findings remain in '
          f'{ARTA["corrected"]["analysed"]} requirements, and **all of them are False Positives**: status names (FR-03, FR-06, '
          'FR-13), “available” as a defined or measured value (FR-15, FR-23, NFR-04), “at least” limits (NFR-04, 06, 07), '
          '“every” and “back up” (NFR-05, 08, 11), the browser versions and screen width (NFR-09), “personal data” (NFR-03), '
          'a reference to section 6 (FR-10) and the pronoun “that”, which clearly refers to the modules (NFR-10). '
          'Requirements were not reworded only to silence the tool.'),
    ('h2', '9.8 Cross-diagram consistency results'),
    *table('Consistency validation', ['Compared', 'Found', 'Resolution'], [
        ['Functional requirements ↔ Use case diagram', 'Comparing quotations and availability were missing from use case names; “job” used for booking. FR-10 is not a use case.',
         'Use cases renamed. FR-10 applies to all. Every other FR maps to a use case (8.3).'],
        ['Requirements ↔ Activity diagram', 'Uploading again after rejection was drawn but not required.', 'Added to FR-14. “job requests” renamed.'],
        ['Use case scenarios ↔ Sequence diagrams', 'No written scenarios; the time was missing; a review changed the rating before approval.',
         'Scenarios added (7.2); sequence diagrams corrected to match FR-02 and FR-29.'],
        ['Class diagram ↔ Sequence diagrams', 'No operation to get quotations or update a rating; preferred language only on Customer although every user needs it.',
         'getQuotations() and updateRating() added; preferredLanguage moved to User; preferred date became a date and time.'],
        ['System processes ↔ Data flow diagram', 'Different names for the same flows (“job requests”, “job updates”).', 'Renamed in both context diagram and DFD; the two stay balanced.'],
        ['System states ↔ State machines', 'No state machine for Booking although many requirements depend on its status.',
         'Booking state machine added. The sensor’s valve and alarm are device behaviour outside the platform.'],
        ['Requirements ↔ UI/UX', 'All 31 FRs have a screen. FR-19 and the external systems are simulated; NFR-01, 02, 04–06, 08, 10 and 11 need a real server and are not demonstrated.',
         'Stated here and in section 8. The prototype applies the corrected business rules.'],
    ], [2.4, 3.9, 3.7], 'TableSmall'),
    *table('Sequence diagram messages and the class operations that carry them out', ['Message', 'Class operation'], [
        ['Log in', 'User.login()'], ['Create service request', 'Customer.createRequest(), ServiceRequest.submit()'],
        ['Send request to technicians', 'ServiceRequest.sendToTechnicians()'], ['Send quotation', 'Technician.submitQuotation()'],
        ['View quotations', 'ServiceRequest.getQuotations()'], ['Accept one quotation', 'Quotation.accept(): Booking'],
        ['Set booking status', 'Technician.updateBookingStatus(), Booking.updateStatus()'], ['Pay for booking', 'Customer.payBooking(), Payment.process()'],
        ['Submit rating and review', 'Customer.submitReview()'], ['Notify …', 'Notification.send()'],
    ], [3.5, 6.5], 'TableSmall'),
    ('p', 'In the sequence diagrams, HMSP System and Database stand for the platform and its store, and Payment Gateway is '
          'an external system, so they are not domain classes.'),
    ('h2', '9.9 Overall tool evaluation'),
    ('p', f'**Accuracy.** On the baseline only {base_tp} of {base_total} findings were clearly correct and {base_pa} more '
          f'were partly correct; {base_fp} were false positives.'),
    ('p', '**Usefulness.** It is fast, repeatable and good at catching unmeasurable wording: “simple enough”, “most common” '
          'and an unclear “which” led to real improvements.'),
    ('p', '**Limitations.** It judges single words, not meaning, so it cannot see conflicts, duplicates, missing conditions '
          'or differences from the diagrams, which were the most serious problems in this project. It flags defined terms, '
          'its published dictionary has no loophole words, its code needed a workaround and the hosted demo no longer exists. The '
          'number of findings did not fall after real improvements, so it is not a measure of quality on its own.'),
    ('p', '**Contribution.** A useful first filter for wording. It does not replace review by people: most corrections in '
          '9.7 came from manual review and the consistency check.'),
    ('break',),

    ('h1', 'Team Contributions'),
    *table('Contribution of each member', ['Member', 'ID', 'Requirements written', 'Other contributions'], [
        [name, number, ', '.join(ofr(i) for i, r in enumerate(ORIGINAL, 1) if r[3] == key), '']
        for name, number, key in (('MohamedElghali Elrasheed', '241012821', E), ('Mohamed Mustafa', '241017350', M),
                                  ('Ali Esam', '241006993', A))
    ], [2.4, 1.4, 3.4, 3.2]),

    ('h1', 'Conclusion'),
    ('p', 'The 30 requirements as first written were consolidated into 21 and 10 were added, giving 31 functional '
          'requirements, with 11 non-functional requirements. Conflicts, overlaps and inconsistencies are recorded with '
          'their resolutions; the system is described by context, use case, class, sequence, activity, state machine and '
          'data flow diagrams; a working prototype demonstrates every functional requirement; and the requirements were '
          'checked with ARTA and by hand.'),
    ('sub', 'Source materials and modeling notes'),
    ('p', 'Requirements, stakeholders and end-users come from the group’s SRS draft (version 1.3). Diagram notation follows '
          'the section material of the course.'),
    ('sub', 'Links to diagrams, prototype and quality files'),
    ('links',),
]

DOC = [
    ('cover',),
    ('break',),
    ('title', 'Table of Contents'),
    ('toc',),
    ('break',),
    ('title', 'List of Tables'),
    *[('listing', t) for t in TABLES],
    ('title', 'List of Figures'),
    *[('listing', t) for t in FIGURES],
    ('break',),
    *BODY,
]
