# All the text of the SRS. Edit here, then run build.py.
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

GD = 'Generated Diagrams/'
DIAGRAMS = [  # (link text, drawio file[, page index inside the file])
    ('Use Case Diagram, part 1', GD + '01_use_case.drawio'),
    ('Use Case Diagram, part 2', GD + '01_use_case.drawio', 1),
    ('Context Diagram', GD + '02_context.drawio'),
    ('Sequence Diagram 1, part 1', GD + '03_sequence_booking.drawio'),
    ('Sequence Diagram 1, part 2', GD + '03_sequence_booking.drawio', 1),
    ('Sequence Diagram 2', GD + '09_sequence_complaint.drawio'),
    ('Sequence Diagram 3', GD + '10_sequence_admin.drawio'),
    ('State-Machine Diagram', GD + '05_state_machine.drawio'),
    ('Data Flow Diagram', GD + '06_data_flow.drawio'),
    ('Activity Diagram', GD + '07_activity.drawio'),
    ('Class Diagram', GD + '08_class.drawio'),
]

# revised FR number -> (use case, figures that show it)
TRACE = [
    ('Log In, Log Out', '1, 4'), ('Create Service Request', '1, 4, 9'), ('Pay for Booking', '1, 5'),
    ('Manage Profile and Addresses', '1, 11'), ('Accept Quotation', '1, 4'), ('Update Booking Status', '2, 5'),
    ('Register Account', '1, 10'), ('Cancel Booking', '1, 11'), ('Manage Offered Categories', '2, 10'),
    ('Applies to every use case', '7'), ('Send Notifications', '1, 2, 4–7'), ('Compare Quotations', '1, 4'),
    ('Rate and Review Technician', '1, 5'), ('Upload ID for Verification', '2, 10'),
    ('Send Request to Technicians', '1, 4'), ('Track Booking Status', '1, 3'), ('Attach Photos', '1, 4'),
    ('Log In (alternate flow)', '4'), ('Reset Password', '1, 11'), ('Send Complaint', '1, 6'),
    ('Browse Service Categories', '1, 3, 9'), ('Submit Quotation', '2, 4'), ('Withdraw Quotation', '2, 11'),
    ('Expire Quotation', '2, 11'), ('Set Areas and Availability', '2, 10, 11'), ('Record Payment Status', '1, 5'),
    ('Issue Receipt', '1, 5'), ('Deduct Commission', '1, 5'), ('Pay Out Earnings', '2, 5'), ('View Earnings', '2, 9'),
    ('View Received Reviews', '2, 9'), ('Handle Request After Cancellation', '1, 11'), ('View Notifications', '1, 11'),
    ('Confirm Completion', '1, 5'), ('Verify Technician', '2, 10'), ('Manage User Accounts', '2, 7'),
    ('Create Administrator Account', '2, 11'), ('Manage Service Categories', '2, 9'),
    ('Monitor Bookings and Reports', '2, 7'), ('Handle Complaints', '2, 6'), ('View Complaint Status', '1, 6'),
    ('Approve Review', '2, 5'), ('Delete Account', '1, 11'), ('Export Personal Data', '1, 11'),
    ('Raise Leak Service Request', '1, 8'),
]

# --- Original requirements (one need per statement, written separately) --------
E, M, A = 'Elrasheed', 'Mustafa', 'Esam'
ORIGINAL = [
    ('Log In and Log Out', 'The system shall allow a registered user to log in and log out.', 'Registered User', M),
    ('Create Service Request', 'The system shall allow a customer to create a service request with a category, description, address and preferred date.', 'Customer', A),
    ('Pay After Completion', 'The system shall allow payment only after the technician marks the booking as Completed.', 'Customer', E),
    ('Edit Customer Profile', 'The system shall allow a customer to edit their profile information.', 'Customer', E),
    ('Accept Quotation', 'The system shall allow a customer to accept one quotation, which creates a booking.', 'Customer', M),
    ('Broadcast Request', 'The system shall send every new service request to all technicians registered in its category.', 'System', A),
    ('Mark Booking Finished', 'The system shall allow a technician to mark a booking as finished when the work is done.', 'Technician', A),
    ('Register Account', 'The system shall allow a guest to register as a Customer or a Technician.', 'Guest', A),
    ('Restrict Cancellation', 'The system shall not allow a customer to cancel a booking after the technician has started traveling to the address.', 'Customer', E),
    ('Select Service Categories', 'The system shall allow a technician to select the service categories they offer.', 'Technician', M),
    ('Enforce Role Access', 'The system shall limit each user to the pages and actions allowed for their role.', 'System', E),
    ('Notify Each Event', 'The system shall send a separate notification to the affected user for each event (a new quotation, an accepted booking or a status change).', 'System', M),
    ('View Quotations', 'The system shall allow a customer to view all quotations received for their service request, sorted by price.', 'Customer', E),
    ('Manage Addresses', 'The system shall allow a customer to add, edit and delete their saved addresses.', 'Customer', A),
    ('Rate and Review', 'The system shall allow a customer to rate and review the technician after the booking is Completed.', 'Customer', M),
    ('Upload ID', 'The system shall require a technician to upload an identity document for verification before they can receive service requests.', 'Technician', E),
    ('Cancel at Any Time', 'The system shall allow a customer to cancel a booking at any time with no restriction.', 'Customer', A),
    ('Check Unique Details', 'The system shall check that the email and phone number are unique before registration is completed.', 'System', M),
    ('Hourly Email Digest', 'The system shall group notifications and send them in one email digest every hour.', 'System', E),
    ('Match Request', 'The system shall send a service request only to technicians who serve the customer’s area and are available at the preferred time.', 'System', M),
    ('Track Booking Status', 'The system shall allow a customer to track the status of their booking.', 'Customer', A),
    ('Attach Photos', 'The system shall allow a customer to attach photos to a service request.', 'Customer', E),
    ('Edit Service Categories', 'The system shall allow a technician to edit the list of service categories they offer.', 'Technician', A),
    ('Pay Before Start', 'The system shall require full payment from the customer before the technician starts the work.', 'Customer', M),
    ('Block Suspended Account', 'The system shall block a suspended account from logging in and show the reason.', 'System', A),
    ('Compare Quotations', 'The system shall allow a customer to compare quotations by price and technician rating.', 'Customer', A),
    ('Update Booking Status', 'The system shall allow a technician to set the booking status to On the Way, In Progress or Completed.', 'Technician', M),
    ('Reset Password', 'The system shall allow a registered user to reset a forgotten password using a link sent by email.', 'Registered User', E),
    ('Send Customer Complaint', 'The system shall allow a customer to send a complaint about a booking.', 'Customer', E),
    ('Browse Service Categories', 'The system shall allow a customer to browse all service categories.', 'Customer', M),
    # 31
    ('Submit Quotation', 'The system shall allow an approved technician to submit one quotation, with a price, an estimated arrival time and notes, for a service request sent to them.', 'Technician', M),
    ('Withdraw Quotation', 'The system shall allow a technician to withdraw their quotation before the customer accepts it.', 'Technician', A),
    ('Expire Quotation', 'The system shall expire a quotation that is not accepted within 48 hours of its submission.', 'System', E),
    ('Set Areas and Availability', 'The system shall allow a technician to set the areas they serve and the time windows in which they are available.', 'Technician', E),
    ('Set Preferred Time Window', 'The system shall require a customer to give a preferred date and time window for each service request.', 'Customer', M),
    ('Exclude Suspended Technicians', 'The system shall not send service requests to a suspended technician.', 'System', A),
    ('Pay Online', 'The system shall accept payment in Egyptian pounds (EGP) only by bank card or mobile wallet through the Payment Gateway.', 'Customer', E),
    ('Pay in Cash', 'The system shall allow a customer to pay the technician for a booking in cash.', 'Customer', A),
    ('Record Payment Status', 'The system shall record the payment status of each booking as Pending, Paid or Failed.', 'System', M),
    ('Issue Receipt', 'The system shall issue a receipt to the customer for each successful payment, showing the booking, amount, date and payment method.', 'System', A),
    # 41
    ('Deduct Commission', 'The system shall deduct the platform commission, at the percentage set by an administrator, from each payment.', 'System', E),
    ('Pay Out Earnings', 'The system shall transfer each technician’s earnings, after commission, to their bank account or mobile wallet once a week.', 'System', M),
    ('View Earnings', 'The system shall allow a technician to view their earnings, commission deductions and payouts.', 'Technician', A),
    ('View Received Reviews', 'The system shall allow a technician to view the published reviews and ratings they received.', 'Technician', M),
    ('Cancel by Technician', 'The system shall allow a technician to cancel a booking before its status becomes On the Way, giving a reason.', 'Technician', E),
    ('Reopen Service Request', 'The system shall reopen the service request and send it to matching technicians when its booking is cancelled.', 'System', A),
    ('Close Service Request', 'The system shall close the service request when its booking is cancelled.', 'System', M),
    ('Record Booked and Cancelled', 'The system shall set the status of a new booking to Booked and of a cancelled booking to Cancelled.', 'System', E),
    ('Notify Unsuccessful Technicians', 'The system shall notify the other quoting technicians when the customer accepts one quotation.', 'System', M),
    ('Notify Verification Result', 'The system shall notify a technician of the result of their identity verification.', 'System', A),
    # 51
    ('View Notifications', 'The system shall allow a registered user to view their notifications in the platform.', 'Registered User', E),
    ('Confirm Completion', 'The system shall allow a customer to confirm or dispute a Completed booking within 48 hours.', 'Customer', M),
    ('Verify Technician', 'The system shall allow an administrator to approve or reject a technician after reviewing the identity document, giving a reason for a rejection.', 'Administrator', E),
    ('Manage User Accounts', 'The system shall allow an administrator to view, suspend and reactivate user accounts, recording the reason for a suspension.', 'Administrator', M),
    ('Create Administrator Accounts', 'The system shall allow only an existing administrator to create an administrator account.', 'Administrator', A),
    ('Manage Service Categories', 'The system shall allow an administrator to add, edit and remove service categories.', 'Administrator', E),
    ('Monitor Bookings and Reports', 'The system shall allow an administrator to monitor bookings and view reports on service requests, bookings, payments, commission revenue and complaints.', 'Administrator', M),
    ('Send Technician Complaint', 'The system shall allow a technician to send a complaint about a booking, such as a customer who is not at the address.', 'Technician', A),
    ('Handle Complaints', 'The system shall allow an administrator to review each complaint, record a decision and mark it Resolved.', 'Administrator', E),
    ('View Complaint Status', 'The system shall allow a user to view the status and decision of each complaint they sent.', 'Registered User', M),
    # 61
    ('Approve Review', 'The system shall publish a review only after an administrator approves it.', 'Administrator', E),
    ('Publish Review Immediately', 'The system shall publish a customer’s review as soon as it is submitted.', 'System', A),
    ('One Review per Booking', 'The system shall allow only the customer of a booking to review it, and only once.', 'Customer', M),
    ('Verify Contact Details', 'The system shall verify the email and phone number with a one-time code before activating an account.', 'System', A),
    ('Edit Technician Profile', 'The system shall allow a technician to edit their profile information.', 'Technician', A),
    ('Delete Account', 'The system shall allow a customer or a technician to delete their account when they have no open or unpaid booking.', 'Registered User', A),
    ('Export Personal Data', 'The system shall allow a registered user to download a copy of their personal data.', 'Registered User', E),
    ('View Landing Page', 'The system shall allow a guest to view the landing page and the service categories.', 'Guest', E),
    ('Raise Leak Service Request', 'The system shall create a plumbing service request for the saved address when a customer’s leak sensor confirms a leak.', 'Leak Sensor Device', M),
]

NFR = [
    ('Performance', 'The system shall load 95% of pages in under 3 seconds with 500 users using it at the same time.'),
    ('Security', 'The system shall store all passwords in hashed form and use HTTPS for all pages and data transfer.'),
    ('Privacy', 'The system shall show a user’s personal data only to that user and administrators, except the name, phone number and address the booked technician needs for a booking.'),
    ('Availability', 'The system shall be available at least 99.5% of the time each month.'),
    ('Recoverability', 'The system shall back up the database every day and its transaction log every 15 minutes, so that after a failure it is restored within 4 hours with at most 15 minutes of data lost.'),
    ('Scalability', 'The system shall support at least 500 users using it at the same time.'),
    ('Usability', 'The system shall allow at least 9 of 10 new customers to create a service request in under 3 minutes without help.'),
    ('Localization', 'The system shall support Arabic, with a right-to-left layout, and English, and shall show all prices in Egyptian pounds (EGP).'),
    ('Portability', 'The system shall work on the latest two versions of Chrome, Edge, Firefox and Safari, on screens at least 360 pixels wide.'),
    ('Maintainability', 'The system shall be built in separate modules so that a new payment method can be added by changing only the payment module.'),
    ('Data protection', 'The system shall encrypt stored identity documents and allow only administrators to open them.'),
    ('Data retention', 'The system shall delete the identity document and personal data of a deleted account within 30 days, keeping payment records for 5 years.'),
    ('Auditability', 'The system shall log every administrator action with the administrator, time and reason, and keep the log for at least 1 year.'),
    ('Upload limits', 'The system shall accept at most 5 photos per service request (JPEG or PNG, 5 MB each) and one identity document per technician (JPEG, PNG or PDF, 5 MB).'),
    ('Account security', 'The system shall require passwords of at least 8 characters with letters and digits, and lock an account for 15 minutes after 5 failed logins.'),
]

CONFLICT_PAIRS = [(3, 24), (6, 20), (9, 17), (12, 19), (37, 38), (46, 47), (61, 62)]
OVERLAP_PAIRS = [(2, 35), (3, 37), (4, 14), (4, 65), (7, 27), (8, 18), (8, 64), (9, 45), (10, 23), (12, 49), (12, 50),
                 (13, 26), (15, 63), (20, 36), (21, 27), (27, 48), (29, 58), (30, 68), (59, 60)]

# --- Revised baseline: (original ID it keeps, name, description, actor) --------
KEPT = [
    (1, 'Log In and Log Out', 'The system shall allow a registered user to log in with their credentials and to log out.', 'Registered User'),
    (2, 'Create Service Request', 'The system shall allow a customer to create a service request with a category, description, address, preferred date and time window.', 'Customer'),
    (3, 'Pay for Booking', 'The system shall allow a customer to pay for a booking in Egyptian pounds (EGP), by bank card or mobile wallet through the Payment Gateway, only after the customer confirms completion or 48 hours pass without a dispute.', 'Customer'),
    (4, 'Manage Profile and Addresses', 'The system shall allow a customer or a technician to edit their profile information, and a customer to add, edit and delete saved addresses.', 'Customer / Technician'),
    (5, 'Accept Quotation', 'The system shall allow a customer to accept one quotation for a service request, which creates a booking.', 'Customer'),
    (7, 'Update Booking Status', 'The system shall set a new booking to Booked, allow its technician to set it to On the Way, In Progress or Completed, and set it to Cancelled when it is cancelled.', 'Technician / System'),
    (8, 'Register Account', 'The system shall allow a guest to register as a Customer or a Technician, and activate the account only after checking that the email and phone number are unique and verifying both with a one-time code.', 'Guest'),
    (9, 'Cancel Booking', 'The system shall allow a customer or a technician to cancel a booking only before its status becomes On the Way, and require a technician to give a reason.', 'Customer / Technician'),
    (10, 'Manage Offered Categories', 'The system shall allow a technician to select and edit the service categories they offer.', 'Technician'),
    (11, 'Enforce Role Access', 'The system shall limit each user to the pages and actions allowed for their role.', 'System'),
    (12, 'Send Notifications', 'The system shall notify the affected user, in the platform and by email, as soon as any of these happens: a new service request or quotation, an accepted or unsuccessful quotation, a booking status change or cancellation, a payment or payout, a verification, review or complaint decision, or an account suspension.', 'System'),
    (13, 'Compare Quotations', 'The system shall allow a customer to view all quotations for their service request, sorted by price, and to compare them by price and technician rating.', 'Customer'),
    (15, 'Rate and Review Technician', 'The system shall allow the customer of a Completed booking to rate and review its technician once.', 'Customer'),
    (16, 'Upload ID for Verification', 'The system shall require a technician to upload an identity document for verification before they can receive service requests.', 'Technician'),
    (20, 'Match Request to Technicians', 'The system shall send each service request only to approved, non-suspended technicians who offer its category, serve the customer’s area and are available in the preferred time window.', 'System'),
    (21, 'Track Booking Status', 'The system shall allow a customer to view the current status of their booking.', 'Customer'),
    (22, 'Attach Photos', 'The system shall allow a customer to attach photos to a service request.', 'Customer'),
    (25, 'Block Suspended Account', 'The system shall block a suspended account from logging in and show the reason.', 'System'),
    (28, 'Reset Password', 'The system shall allow a registered user to reset a forgotten password using a link sent by email.', 'Registered User'),
    (29, 'Send Complaint', 'The system shall allow a customer or a technician to send a complaint about one of their own bookings.', 'Customer / Technician'),
    (30, 'Browse Service Categories', 'The system shall allow a guest to view the landing page, and guests and customers to browse all service categories.', 'Guest / Customer'),
    (31, 'Submit Quotation', 'The system shall allow an approved technician to submit one quotation, with a price, an estimated arrival time and notes, for a service request sent to them.', 'Technician'),
    (32, 'Withdraw Quotation', 'The system shall allow a technician to withdraw their quotation before the customer accepts it.', 'Technician'),
    (33, 'Expire Quotation', 'The system shall expire a quotation that is not accepted within 48 hours of its submission.', 'System'),
    (34, 'Set Areas and Availability', 'The system shall allow a technician to set the areas they serve and the time windows in which they are available.', 'Technician'),
    (39, 'Record Payment Status', 'The system shall record the payment status of each booking as Pending, Paid or Failed.', 'System'),
    (40, 'Issue Receipt', 'The system shall issue a receipt to the customer for each successful payment, showing the booking, amount, date and payment method.', 'System'),
    (41, 'Deduct Commission', 'The system shall deduct the platform commission, at the percentage set by an administrator, from each payment.', 'System'),
    (42, 'Pay Out Earnings', 'The system shall transfer each technician’s earnings, after commission, to their bank account or mobile wallet once a week.', 'System'),
    (43, 'View Earnings', 'The system shall allow a technician to view their earnings, commission deductions and payouts.', 'Technician'),
    (44, 'View Received Reviews', 'The system shall allow a technician to view the published reviews and ratings they received.', 'Technician'),
    (46, 'Handle Request After Cancellation', 'The system shall reopen the service request and send it to matching technicians when the technician cancels the booking, and close it when the customer cancels.', 'System'),
    (51, 'View Notifications', 'The system shall allow a registered user to view their notifications in the platform.', 'Registered User'),
    (52, 'Confirm Completion', 'The system shall allow a customer to confirm or dispute a Completed booking within 48 hours, and handle a dispute as a complaint that holds the payment until an administrator decides.', 'Customer'),
    (53, 'Verify Technician', 'The system shall allow an administrator to approve or reject a technician after reviewing the identity document, giving a reason for a rejection.', 'Administrator'),
    (54, 'Manage User Accounts', 'The system shall allow an administrator to view, suspend and reactivate user accounts, recording the reason for a suspension; a suspension cancels the user’s open service requests and bookings and notifies the other party.', 'Administrator'),
    (55, 'Create Administrator Accounts', 'The system shall allow only an existing administrator to create an administrator account.', 'Administrator'),
    (56, 'Manage Service Categories', 'The system shall allow an administrator to add, edit and remove service categories.', 'Administrator'),
    (57, 'Monitor Bookings and Reports', 'The system shall allow an administrator to monitor bookings and view reports on service requests, bookings, payments, commission revenue and complaints.', 'Administrator'),
    (59, 'Handle Complaints', 'The system shall allow an administrator to review each Open complaint, record a decision and mark it Resolved.', 'Administrator'),
    (60, 'View Complaint Status', 'The system shall allow a customer or a technician to view the status and decision of each complaint they sent.', 'Customer / Technician'),
    (61, 'Approve Review', 'The system shall publish a review only after an administrator approves it, within 48 hours of submission, and require a recorded reason for each rejection.', 'Administrator'),
    (66, 'Delete Account', 'The system shall allow a customer or a technician to delete their account when they have no open or unpaid booking.', 'Customer / Technician'),
    (67, 'Export Personal Data', 'The system shall allow a registered user to download a copy of their personal data.', 'Registered User'),
    (69, 'Raise Leak Service Request', 'The system shall, when a customer’s leak sensor confirms a leak, create a plumbing service request for the saved address and the earliest time window, send it to matching technicians and notify the customer.', 'Leak Sensor Device / System'),
]

MERGED = {14: 4, 18: 8, 23: 10, 26: 13, 27: 7, 35: 2, 36: 20, 37: 3, 45: 9, 48: 7, 49: 12, 50: 12, 58: 29, 63: 15,
          64: 8, 65: 4, 68: 30}  # merged original ID -> original ID that keeps it
REMOVED = {6: 20, 17: 9, 19: 12, 24: 3, 38: 37, 47: 46, 62: 61}  # removed original ID -> the one it conflicted with
CLARIFIED = {3: 'conflict with FR-24', 9: 'conflict with FR-17', 12: 'conflict with FR-19', 20: 'replaces FR-06',
             21: 'boundary with FR-27', 46: 'conflict with FR-47', 52: 'dispute handling added',
             54: 'effect of suspension added', 59: 'boundary with FR-60', 60: 'boundary with FR-59',
             61: 'conflict with FR-62'}


def fr(n):
    return f'FR-{n:02d}'


REVISED = [row[1:] for row in KEPT]
NEW_ID = {row[0]: i for i, row in enumerate(KEPT, 1)}


def _disposition(i):
    if i in REMOVED:
        return None, f'Removed (conflict with {fr(REMOVED[i])})'
    if i in MERGED:
        return NEW_ID[MERGED[i]], f'Consolidated into original {fr(MERGED[i])}'
    notes = []
    if i in CLARIFIED:
        notes.append(f'Clarified ({CLARIFIED[i]})')
    joined = [fr(k) for k, v in sorted(MERGED.items()) if v == i]
    if joined:
        notes.append(('absorbs ' if notes else 'Absorbs ') + ', '.join(joined))
    return NEW_ID[i], '; '.join(notes) or 'Retained'


MAPPING = {i: _disposition(i) for i in range(1, len(ORIGINAL) + 1)}
N0, N1 = len(ORIGINAL), len(REVISED)
assert (N0, N1) == (69, 45) and len(TRACE) == N1 and N0 - len(MERGED) - len(REMOVED) == N1
assert [sum(r[3] == w for r in ORIGINAL) for w in (E, M, A)] == [23, 23, 23]
assert set(NEW_ID) | set(MERGED) | set(REMOVED) == set(range(1, N0 + 1))
PAIRS = {**{p: '1' for p in CONFLICT_PAIRS}, **{p: '1000' for p in OVERLAP_PAIRS}}

# --- Actors x functions, taken from the use case diagram ------------------------
ACTORS = ['Guest', 'Customer', 'Technician', 'Administrator', 'Payment Gateway', 'Email Service', 'SMS Service',
          'Leak Sensor Device', 'Time']


def _actor_links():
    direct, includes = {}, []
    path = Path(__file__).resolve().parents[2] / GD / '01_use_case.drawio'
    for page in ElementTree.parse(path).getroot().findall('diagram'):
        cells = {c.get('id'): c for c in page.iter('mxCell')}
        name = {i: (c.get('value') or '').replace('<br>', ' ') for i, c in cells.items()}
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
    for _ in range(3):
        for a, b in includes:
            indirect.setdefault(b, set()).update(direct.get(a, set()) | indirect.get(a, set()))
    return direct, indirect


def _actor_rows():
    direct, indirect = _actor_links()
    rows = []
    for i, (uc, _) in enumerate(TRACE, 1):
        if uc.startswith('Applies'):
            names = ['Log In']
        else:
            names = uc.replace(' (alternate flow)', '').split(', ')
        assert all(n in direct or n in indirect for n in names), uc
        used = set().union(*(direct.get(n, set()) for n in names))
        via = set().union(*(indirect.get(n, set()) for n in names))
        rows.append([fr(i), REVISED[i - 1][0]] + ['X' if a in used else 'i' if a in via else '' for a in ACTORS])
    return rows


ACTOR_HEADER = ['ID', 'Function', 'Guest', 'Customer', 'Technician', 'Admin', 'Payment Gateway', 'Email Service',
                'SMS Service', 'Leak Sensor', 'Time']
ACTOR_WIDTHS = [0.9, 3.2, 0.85, 1.15, 1.25, 0.95, 1.1, 0.95, 0.9, 0.95, 0.75]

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
    ('p', '**Table 8:** Actor and system function interaction matrix'),
    ('p', '**Table 9:** Updated functional requirements'),
    ('p', '**Table 10:** Requirement-to-diagram traceability'),
    ('p', '**Figures 1–11:** Use case, context, sequence, state machine, data flow, activity and class diagrams'),
    ('break',),

    ('h1', 'Introduction'),
    ('p', 'The Home Maintenance Service Platform (HMSP) is a web-based marketplace, used from computers and mobile '
          'browsers, that connects customers with home maintenance technicians for work such as plumbing, electrical, '
          'air conditioning, appliances, carpentry, painting and cleaning. Customers describe a problem with photos, '
          'receive quotations from approved technicians, accept one, track the booking, pay in the app and leave a '
          'rating. Technicians find new customers and manage their bookings and earnings in one place. The platform uses a '
          'client–server design with one central database.'),
    ('sub', 'Problem Statement'),
    ('p', 'Today people find technicians through relatives, neighbours or a number on a sticker, so they cannot compare '
          'prices, check quality or keep a record, while technicians depend on word of mouth and lose time on wasted '
          'visits. A single platform is needed that verifies technicians, sends each request to technicians who can '
          'actually serve it, makes prices comparable and keeps a traceable record of every booking.'),
    ('sub', 'Project Scope'),
    ('p', 'In scope: accounts for customers, technicians and administrators; contact verification, login and password '
          'reset; technician verification; profiles and saved addresses; service categories, areas and availability; '
          'service requests with photos; quotations; bookings, cancellation and status tracking; completion '
          'confirmation; payment in EGP by bank card or mobile wallet, commission, receipts and technician payouts; '
          'ratings and reviews with moderation; complaints; reports; notifications; account deletion and data export; '
          'and an optional leak sensor that raises a plumbing service request automatically.'),
    ('p', 'Outside the baseline: native mobile applications, technician companies with several employees, cash payments, '
          'cancellation penalties, selling spare parts or materials, in-app chat, live location tracking and building '
          'the leak sensor hardware. The Payment Gateway, Email Service, SMS Service and Leak Sensor Device are external '
          'systems used by the platform.'),
    ('sub', 'Main Features'),
    ('table', ['Feature', 'What it provides'], [
        ['Accounts and verification', 'Registration with one-time codes, login, password reset and identity checks for technicians.'],
        ['Service requests', 'A customer describes the work, with photos, and the system sends it to matching technicians.'],
        ['Quotations and bookings', 'Technicians quote, the customer compares and accepts, and both follow the booking status.'],
        ['Payments', 'Payment in EGP by card or mobile wallet, receipts, commission and weekly technician payouts.'],
        ['Reviews and complaints', 'Approved ratings and reviews, and complaints that administrators resolve.'],
        ['Administration', 'Management of users and service categories, monitoring and reports.'],
        ['Leak detection (optional)', 'A leak sensor raises a plumbing service request automatically.'],
    ], [3, 7]),
    ('sub', 'Goals'),
    ('p', 'Help customers find a trusted technician near them at a clear price; give technicians a steady source of bookings '
          'in their area; protect personal data in line with Egyptian Law No. 151 of 2020; and give the platform owner '
          'a trusted, growing marketplace.'),
    ('sub', 'Objectives'),
    ('p', 'Deliver a coherent and traceable set of requirements; remove the conflicts and overlaps found in the original '
          'lists; send service requests only to approved and available technicians; take payment only for completed work; '
          'notify users of every important event; and model the system with consistent diagrams.'),
    ('sub', 'Document conventions'),
    ('p', 'Every requirement uses “shall” and the terms in the glossary below. The original baseline is numbered FR-01 '
          'to FR-69, with an actor and an author for each requirement. The revised baseline is numbered FR-01 to FR-45. '
          'Sections 1.1 to 1.4 use original IDs; section 1.5 onwards uses revised IDs.'),
    ('sub', 'Glossary'),
    ('table', ['Term', 'Meaning'], [
        ['Guest', 'A visitor without an account.'],
        ['Customer, Technician, Administrator', 'The three roles that have an account.'],
        ['Registered User', 'Any signed-in Customer, Technician or Administrator.'],
        ['Service Request', 'A customer’s description of work needed, sent to matching technicians.'],
        ['Quotation', 'A technician’s price offer for a service request.'],
        ['Booking', 'The agreed work, created when a customer accepts a quotation. Its status is Booked, On the Way, In Progress, Completed or Cancelled.'],
        ['Approved technician', 'A technician whose identity document an administrator has accepted.'],
        ['Complaint', 'A problem with a booking reported to the administrators. Its status is Open or Resolved.'],
    ], [3, 7]),
    ('break',),

    ('h1', 'Stakeholders & End-Users'),
    ('p', 'A stakeholder is any person, group or organization that has an interest in the system or is affected by it.'),
    ('table', ['Stakeholder', 'Interest / role in the system'], [
        ['Customers (homeowners / tenants)', 'Want to find a trusted technician quickly with a clear price.'],
        ['Technicians / service providers', 'Want more customers in their area and an easy way to manage bookings and earnings.'],
        ['Platform Owner (business)', 'Funds the system and earns a commission from completed bookings. Cares about trust and growth.'],
        ['Administrators', 'Run the platform daily: verify technicians, manage service categories, handle complaints.'],
        ['Government / regulators', 'Data protection law (Egyptian Law No. 151 of 2020) that the system has to follow.'],
    ], [3, 7]),
    ('sub', 'End-Users'),
    ('p', 'End-users are the people who directly interact with the system.'),
    ('table', ['End-user', 'Description', 'Main interactions', 'Restrictions'], [
        ['Guest', 'Visitor without an account.', 'View the landing page and service categories; register.',
         'Cannot create service requests or see technician contact data.'],
        ['Customer', 'Registered person who needs a home service.',
         'Manage profile and addresses, create service requests, compare and accept quotations, cancel, confirm completion, pay, review, complain, delete the account.',
         'Can only see their own service requests, bookings and payments.'],
        ['Technician', 'Registered service provider (individual).',
         'Manage profile, service categories, areas and availability; submit quotations; update booking status; cancel; view earnings and reviews; complain.',
         'Cannot receive service requests until approved.'],
        ['Administrator', 'Employee of the platform.',
         'Manage user and administrator accounts, verify technicians, manage service categories, monitor bookings, handle complaints, approve reviews, view reports.',
         'Cannot create service requests or quotations for other users.'],
    ], [2, 2.5, 4, 2.8]),
    ('sub', 'Needs and Expectations'),
    ('table', ['End-user', 'Needs and expectations'], [
        ['Guest', 'To see which services are offered before registering, and to register quickly.'],
        ['Customer', 'A trusted technician at a clear price, to know the status of the work, to pay safely and to be heard when something goes wrong.'],
        ['Technician', 'Requests that match their skills, area and time, payment on a predictable day and protection from unfair complaints.'],
        ['Administrator', 'One place to verify, monitor and resolve, with a record of every action.'],
    ], [2, 8]),
    ('break',),
    ('sub', 'Actor Relationships'),
    ('table', ['Actors', 'Relationship', 'Description'], [
        ['Customer, Technician, Administrator', 'Shared functions',
         'All three log in, log out, reset the password, view notifications and export personal data. Together they are called Registered User.'],
        ['Guest → Customer or Technician', 'Becomes, by registering',
         'A guest gets an account by registering. This is a change of role, not a generalization.'],
        ['Customer ↔ Technician', 'Linked through the booking',
         'The customer creates a service request, the technician submits a quotation, accepting it creates a booking, then the customer confirms, pays and reviews.'],
        ['Administrator ↔ Technician', 'Supervision',
         'The administrator verifies the technician, handles their complaints and can suspend the account.'],
        ['Administrator ↔ Customer', 'Support',
         'The customer sends complaints; the administrator handles them, approves reviews and manages accounts.'],
        ['Payment Gateway, Email Service, SMS Service, Leak Sensor Device', 'Secondary (system) actors',
         'The platform uses them to take payments, send email and one-time codes, and receive leak events.'],
    ], [3.4, 2.2, 5]),
    ('break',),

    ('h1', '1.1 Original Functional Requirements'),
    ('p', 'Each group member wrote 23 of these 69 requirements, before the group put the full list together.'),
    ('caption', 'Table 1. Functional requirements'),
    ('table', ['ID', 'Requirement', 'Original description', 'Actor', 'Written by'],
     [[fr(i), n, d, a, w] for i, (n, d, a, w) in enumerate(ORIGINAL, 1)], [1.1, 2, 4.8, 1.55, 1.5]),
    ('break',),

    ('h1', '1.2 Non-Functional Requirements'),
    ('caption', 'Table 2. Non-functional requirements'),
    ('table', ['ID', 'Requirement description'],
     [[f'NFR-{i:02d}', f'{c}: {d}'] for i, (c, d) in enumerate(NFR, 1)], [1, 8]),

    ('section', 'landscape'),
    ('h1', '1.3 Interaction Matrix (Before Resolution)'),
    ('p', 'Table 3. 1 = conflict, 1000 = overlap, 0 = independent, — = self-intersection. The 69 × 69 matrix is shown in four parts.'),
    ('matrix', N0, PAIRS, range(1, 36), range(1, 36)),
    ('break',),
    ('caption', 'Table 3 (continued). Rows FR-01 to FR-35, columns FR-36 to FR-69'),
    ('matrix', N0, PAIRS, range(1, 36), range(36, 70)),
    ('break',),
    ('caption', 'Table 3 (continued). Rows FR-36 to FR-69, columns FR-01 to FR-35'),
    ('matrix', N0, PAIRS, range(36, 70), range(1, 36)),
    ('break',),
    ('caption', 'Table 3 (continued). Rows FR-36 to FR-69, columns FR-36 to FR-69'),
    ('matrix', N0, PAIRS, range(36, 70), range(36, 70)),
    ('break',),

    ('h1', '1.4 Resolution of Conflicts and Overlaps'),
    ('p', 'Each group member wrote their requirements separately. When the 69 requirements were combined, the interaction '
          'matrix showed 7 conflicts and 19 overlaps. Two requirements conflict when both cannot be satisfied as written; '
          'they overlap when they cover closely related or repeated functionality. Each case is resolved below.'),
    ('h3', '1.4.1 Conflicts'),
    ('caption', 'Table 4. Conflict resolution'),
    ('table', ['Original IDs', 'Conflict', 'Resolution'], [
        ['FR-03 / FR-24', 'Payment only after completion vs. full payment before the work starts.',
         'Keep payment after completion, so the customer pays only for work that was done. Remove FR-24.'],
        ['FR-06 / FR-20', 'Send to every technician in the category vs. only to those in the area who are free.',
         'Keep the filtered rule and require approved, non-suspended technicians. Remove FR-06.'],
        ['FR-09 / FR-17', 'No cancellation once the technician is traveling vs. cancellation at any time.',
         'Keep the limit: cancellation is allowed only before the status becomes On the Way. Remove FR-17.'],
        ['FR-12 / FR-19', 'A separate notification for every event vs. one email digest every hour.',
         'Keep immediate notifications, because status changes are time-sensitive. Remove FR-19.'],
        ['FR-37 / FR-38', 'Payment only through the Payment Gateway vs. cash paid to the technician.',
         'Keep online payment, so commission, receipts and payouts can be recorded. Remove FR-38.'],
        ['FR-46 / FR-47', 'Reopen the service request after a cancellation vs. close it.',
         'Reopen when the technician cancels and close when the customer cancels, as one rule. Remove FR-47.'],
        ['FR-61 / FR-62', 'Publish a review only after approval vs. as soon as it is submitted.',
         'Keep approval, with a 48-hour limit and a recorded reason for each rejection. Remove FR-62.'],
    ], [1.6, 3.6, 4.8]),
    ('sub', 'Resolution decisions'),
    ('p', 'A conflict keeps one requirement and retires the other. An overlap is merged into one requirement. The remaining '
          'requirements are then renumbered in order. Matching only free technicians in the area avoids quotations that '
          'could never be fulfilled, and the cancellation limit protects technicians who are already on their way.'),
    ('break',),
    ('sub', 'Inconsistent requirements'),
    ('p', 'Some requirements did not contradict each other but used different words, data or actors for the same thing.'),
    ('table', ['Original IDs', 'Inconsistency', 'Correction'], [
        ['FR-07 / FR-27', 'A booking is marked “finished” in one and “Completed” in the other.', 'Only the status Completed is used.'],
        ['FR-02 / FR-35', 'A service request has a preferred date in one and a date and time window in the other.', 'Both the date and the time window are required.'],
        ['FR-03 / FR-52', 'Payment follows the Completed status, although the customer still has 48 hours to dispute it.', 'Payment follows confirmation, or 48 hours without a dispute.'],
        ['FR-30 / FR-68', 'Categories are browsed by a customer in one and a guest in the other.', 'Guests and customers can both browse.'],
        ['FR-60', 'The actor is “a user”, although only customers and technicians send complaints.', 'The actor is a customer or a technician.'],
    ], [1.6, 4.6, 3.8]),
    ('break',),

    ('h3', '1.4.2 Overlap Audit'),
    ('caption', 'Table 5. Overlap and dependency resolutions'),
    ('table', ['Original IDs', 'Resolution and boundary'], [
        ['FR-02 / FR-35', 'The preferred date and time window are fields of the service request: merged.'],
        ['FR-03 / FR-37', 'When to pay and how to pay describe one payment action: merged.'],
        ['FR-04 / FR-14 / FR-65', 'Customer profile, saved addresses and technician profile are all profile editing: merged.'],
        ['FR-07 / FR-27 / FR-48', 'Finishing, Booked and Cancelled are all booking statuses: merged into one status requirement.'],
        ['FR-08 / FR-18 / FR-64', 'The uniqueness check and the one-time code are steps of registration: merged.'],
        ['FR-09 / FR-45', 'Customer and technician cancellation follow the same time limit: merged.'],
        ['FR-10 / FR-23', 'Selecting and editing offered service categories is the same action: merged.'],
        ['FR-12 / FR-49 / FR-50', 'Unsuccessful quotations and verification results are notification events: merged.'],
        ['FR-13 / FR-26', 'Viewing and comparing quotations is one screen: merged.'],
        ['FR-15 / FR-63', 'Who may review, and how often, is a rule of reviewing: merged.'],
        ['FR-20 / FR-36', 'Excluding suspended technicians is part of matching: merged.'],
        ['FR-21 / FR-27', 'Kept separate: the technician writes the status and the customer reads it.'],
        ['FR-29 / FR-58', 'Customer and technician complaints use the same process: merged.'],
        ['FR-30 / FR-68', 'The landing page and category browsing are the same public pages: merged.'],
        ['FR-59 / FR-60', 'Kept separate: the administrator writes the decision and the sender reads it.'],
        ['FR-01 / FR-25', 'Reviewed dependency, not an overlap: blocking a suspended account is an exception to logging in.'],
        ['FR-02 / FR-22', 'Reviewed dependency, not an overlap: attaching photos is optional when creating a service request.'],
        ['FR-16 / FR-53', 'Reviewed dependency, not an overlap: the technician uploads and the administrator decides.'],
    ], [1.6, 8.4]),
    ('break',),

    ('h3', '1.4.3 Original-to-Revised Requirement Mapping'),
    ('caption', 'Table 6. Requirement traceability and disposition'),
    ('table', ['Original ID', 'Revised ID', 'Disposition'],
     [[fr(i), fr(MAPPING[i][0]) if MAPPING[i][0] else '—', MAPPING[i][1]] for i in range(1, N0 + 1)],
     [1.6, 1.8, 6.6], 'TableSmall'),
    ('break',),

    ('h1', '1.5 Interaction Matrix (After Resolution)'),
    ('p', 'Table 7. Revised matrix. 1 = conflict, 1000 = overlap, 0 = no identified conflict or overlap, — = self-intersection.'),
    ('matrix', N1, {}, range(1, 24), range(1, N1 + 1)),
    ('break',),
    ('caption', 'Table 7 (continued). Rows FR-24 to FR-45'),
    ('matrix', N1, {}, range(24, N1 + 1), range(1, N1 + 1)),
    ('p', 'Audit result: 990 unique requirement pairs reviewed by functional responsibility.'),
    ('break',),

    ('h3', '1.5.1 Actors and System Functions'),
    ('p', 'X = the actor is linked to the function in the use case diagram. i = the actor takes part through an '
          '«include» or «extend» relationship. FR-10 and FR-18 apply wherever a user logs in.'),
    ('caption', 'Table 8. Actor and system function interaction matrix'),
    ('table', ACTOR_HEADER, _actor_rows()[:23], ACTOR_WIDTHS, 'TableSmall'),
    ('break',),
    ('caption', 'Table 8 (continued). FR-24 to FR-45'),
    ('table', ACTOR_HEADER, _actor_rows()[23:], ACTOR_WIDTHS, 'TableSmall'),
    ('break',),

    ('h1', '1.6 Updated Functional Requirements'),
    ('p', 'Final functional baseline: 45 requirements, consolidated from the 69 original requirements.'),
    ('caption', 'Table 9. Updated functional requirements'),
    ('table', ['ID', 'Requirement', 'Revised description', 'Actor'],
     [[fr(i), n, d, a] for i, (n, d, a) in enumerate(REVISED, 1)], [0.9, 2.4, 6.4, 1.7]),

    ('section', 'portrait'),
    ('h1', '1.7 UML Diagrams'),
    ('p', 'Any diagram is clickable and will send you to the drawio file for it.'),
    ('h2', '1.7.1 Use Case Diagram'),
    ('figure', 0, 'Figure 1. Use Case Diagram, part 1 - Accounts and Customer', 1.9),
    ('break',),
    ('figure', 1, 'Figure 2. Use Case Diagram, part 2 - Technician and Administrator'),
    ('section', 'landscape'),
    ('h2', '1.7.2 Context Diagram'),
    ('figure', 2, 'Figure 3. Home Maintenance Service Platform - Context Diagram'),
    ('section', 'portrait'),
    ('h2', '1.7.3 Sequence Diagram 1: Main Route'),
    ('figure', 3, 'Figure 4. Main route, part 1 - Log in to Booking'),
    ('break',),
    ('figure', 4, 'Figure 5. Main route, part 2 - Booking to Payment, Review and Payout'),
    ('break',),
    ('h2', '1.7.4 Sequence Diagram 2: Report a Problem'),
    ('figure', 5, 'Figure 6. Report and resolve a complaint - Sequence Diagram'),
    ('break',),
    ('h2', '1.7.5 Sequence Diagram 3: Reports and Suspension'),
    ('figure', 6, 'Figure 7. View reports and suspend an account - Sequence Diagram'),
    ('section', 'landscape'),
    ('h2', '1.7.6 State Machine Diagram'),
    ('figure', 7, 'Figure 8. Leak Sensor Device - State Machine Diagram'),
    ('section', 'portrait'),
    ('h2', '1.7.7 Data Flow Diagram (Not UML)'),
    ('figure', 8, 'Figure 9. Home Maintenance Service Platform - Level 1 Data Flow Diagram'),
    ('break',),
    ('h2', '1.7.8 Activity Diagram'),
    ('figure', 9, 'Figure 10. Register and Verify a Technician - Activity Diagram'),
    ('section', 'landscape'),
    ('h2', '1.7.9 Class Diagram'),
    ('figure', 10, 'Figure 11. Home Maintenance Service Platform - Class Diagram'),
    ('section', 'portrait'),
    ('h1', '1.8 Requirement Traceability'),
    ('caption', 'Table 10. Revised requirements and the diagrams that show them'),
    ('table', ['ID', 'Requirement', 'Use case', 'Figures'],
     [[fr(i), REVISED[i - 1][0], uc, figs] for i, (uc, figs) in enumerate(TRACE, 1)], [1, 3.6, 3.8, 1.4], 'TableSmall'),
    ('break',),

    ('h1', 'Conclusion'),
    ('p', 'The requirements engineering process consolidated the 69 original functional requirements into a revised '
          'baseline of 45, by removing 7 conflicting requirements and merging 17 overlapping ones. The non-functional '
          'requirements are stated as 15 testable targets. The original interaction matrix, the resolution tables and '
          'the mapping table record every change, and the revised matrix shows no remaining conflict or overlap. The '
          'diagrams give complementary behavioral, structural, data and contextual views of the platform.'),
    ('sub', 'Team Contributions'),
    ('p', 'Original functional requirements written by each member, before the group combined them.'),
    ('table', ['Member', 'Count', 'Original requirement IDs'], [
        [name, str(sum(r[3] == w for r in ORIGINAL)), ', '.join(str(i) for i, r in enumerate(ORIGINAL, 1) if r[3] == w)]
        for name, w in (('MohamedElghali Elrasheed', E), ('Mohamed Mustafa', M), ('Ali Esam', A))
    ], [3, 1, 6]),
    ('sub', 'Source materials and modeling notes'),
    ('p', 'Requirements, stakeholders and end-users come from the group’s SRS draft (version 1.3) and a later review of it. Diagram notation follows '
          'the section material of the course for each diagram type. FR-10 (role access) applies to every use case, so it '
          'is not drawn as a separate one. Blocking a suspended account (FR-18) is an alternate flow of Log In. The Level 1 '
          'data flow diagram is balanced with the context diagram. All diagrams are drawn in black and white.'),
    ('sub', 'All Drawio Links Used For the Diagrams:'),
    ('links',),
]
