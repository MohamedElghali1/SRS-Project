FIXES = {
    'FR-01': 'The system shall allow a customer or a technician to create an account with a unique email address.',
    'FR-09': 'The system shall allow a customer to accept one quotation for a service request, and shall create a booking with the status Booked from the accepted quotation.',
    'FR-10': 'The system shall allow the technician of a booking to set its status to On the Way, In Progress and Completed, in that order.',
    'FR-13': 'The system shall allow a customer to pay the quotation price by bank card, through the Payment Gateway, after the booking is Completed.',
    'FR-15': 'The system shall notify the customer and the technician when a booking is created, cancelled or changes status.',
    'FR-17': 'The system shall require a technician to select a service category and upload an identity document before approval.',
    'FR-20': 'The system shall allow an administrator to suspend and reactivate user accounts, and shall block a suspended account from logging in.',
    'FR-22': 'The system shall create a plumbing service request for the customer’s address, dated the day of the alert, when the customer’s leak sensor detects a leak.',
    'NFR-01': 'The system shall load each page within 3 seconds with 500 users at the same time.',
}

# --- Everything below adds chapter 4 (implementation, requirements testing) to content.py ----------
# Imported by build_v4.py only. run_arta.py reads FIXES above without running this file.
import html
import json
import re
from pathlib import Path
from xml.etree import ElementTree

import content as C

ROOT = Path(__file__).resolve().parents[3]
QA = ROOT / 'Generated QA' / 'v4'

SOURCE = {'FR-01': 'Manual', 'FR-09': 'ARTA', 'FR-10': 'Manual', 'FR-13': 'Manual',
          'FR-15': 'Manual', 'FR-17': 'Manual (class diagram)', 'FR-20': 'Manual', 'FR-22': 'Manual', 'NFR-01': 'Manual'}
assert set(SOURCE) == set(FIXES)

# our judgement of the tool findings
TP, PA, FP = 'True Positive', 'Partially Accurate', 'False Positive'
WHICH = (TP, '“which creates a booking” can refer to the quotation or to accepting it.')
REAL = {  # (tool, run, requirement, matched word): every finding that is not a false positive
    ('arta', 'baseline', 'FR-09', 'which'): WHICH,
    ('arta', 'original', 'FR-12', 'which'): WHICH,
    ('arta', 'original', 'FR-17', 'not'): (TP, 'A negative statement, which ISO/IEC/IEEE 29148 advises against; the revised FR-12 is positive.'),
}
STATUS = 'A booking status, which is a defined term.'
NOISE = {  # why the other findings are false positives, by matched word
    'Way': STATUS, 'Completed': STATUS, 'is Completed': STATUS, 'is Booked': STATUS,
    'require': 'States an obligation precisely.',
    'available': 'Measured as a percentage of each month.',
    'new': 'Means just created or first-time, not a judgement.',
    'back': 'Part of the verb “back up”.',
    'personal': '“personal data” is the term of Law No. 151 of 2020.',
    'every': 'Names a complete set.',
    'shall': '“shall” is the standard keyword of a requirement.',
    'only': 'States an exact restriction that can be tested.',
    'is created': 'The event is the trigger, whoever causes it.',
}

TOOLS = {'arta': 'ARTA', 'vale': 'Vale'}
RESULTS = {t: json.loads((QA / f'{t}_results.json').read_text(encoding='utf-8')) for t in TOOLS}
RUNS = [('baseline', 'Revised'), ('original', 'Original'), ('corrected', 'After fixes')]


def judged(tool, run):
    for f in RESULTS[tool][run]['findings']:
        yield (f, *REAL.get((tool, run, f['req'], f['word']), (FP, NOISE.get(f['word']))))


assert all(why for t in TOOLS for r, _ in RUNS for _, _, why in judged(t, r)), 'a finding has not been judged'


def count(tool, run):
    verdicts = [v for _, v, _ in judged(tool, run)]
    return [len(verdicts), verdicts.count(TP), verdicts.count(PA), verdicts.count(FP)]


def grouped(tool, run):
    groups = {}
    for f, verdict, why in judged(tool, run):
        g = groups.setdefault((verdict, why), {'ids': {}, 'words': {}, 'n': 0})
        g['ids'][f['req']] = g['words'][f['word']] = None
        g['n'] += 1
    return [[', '.join(g['ids']) if len(g['ids']) <= 6 else f'{len(g["ids"])} requirements', ', '.join(g['words']),
             str(g['n']), verdict, why]
            for (verdict, why), g in sorted(groups.items(), key=lambda kv: [TP, PA, FP].index(kv[0][0]))]


def flows(name):
    cells = ElementTree.parse(ROOT / C.GD / name).getroot().iter('mxCell')
    text = lambda v: [html.unescape(p).strip() for p in re.split(r'<br>', v)]
    return {t for c in cells if c.get('edge') == '1' and c.get('value') for t in text(c.get('value'))}


CONTEXT = flows('02_context.drawio')
assert CONTEXT <= flows('06_data_flow.drawio'), 'context and data flow diagrams differ'

C.DIAGRAMS += [('ARTA smell detection report', 'Generated QA/v4/arta_report.html'),
               ('Vale smell detection report', 'Generated QA/v4/vale_report.html')]


def table(number, title, header, rows, weights, style='TableSmall'):
    return [('caption', f'Table {number}. {title}'), ('table', header, rows, weights, style)]


def old_text(req):
    kind, number = req.split('-')
    return C.NFR[int(number) - 1][1] if kind == 'NFR' else C.REVISED[int(number) - 1][1]


a, v = count('arta', 'baseline'), count('vale', 'baseline')
assert v[1] == v[2] == 0
n_shall = sum(f['word'] == 'shall' for f in RESULTS['vale']['baseline']['findings'])
DETAIL = ['Requirements', 'Word', 'No.', 'Verdict', 'Reason']

SHOTS = [  # (file in Generated App/screenshots, caption, description); retake with shots.py
    ('home', 'Home page', 'A visitor browses the service categories with the number of approved technicians in each, and '
             'chooses to hire or to work (FR-04).'),
    ('login', 'Log in', 'Registered users log in here (FR-02). The three buttons open the demonstration accounts of a '
              'customer, a technician and the administrator.'),
    ('new_request', 'Create a service request', 'The customer chooses a category, describes the problem and gives the '
                    'address, date and an optional photo (FR-05).'),
    ('quotations', 'Compare and accept quotations', 'The customer sorts the quotations by price or rating and accepts '
                   'one, which creates a booking (FR-08, FR-09).'),
    ('technician', 'Technician page', 'An approved technician sees the open requests of their category, where they send '
                   'quotations, and their own bookings (FR-06, FR-07).'),
    ('booking', 'Booking status, payment and review', 'The booking shows its status. After it is Completed the customer '
                'pays through the simulated Payment Gateway and rates the technician (FR-11, FR-13, FR-14).'),
    ('admin', 'Administrator dashboard', 'The administrator sees the platform totals and recent bookings, approves '
              'technicians, resolves complaints and manages categories and user accounts (FR-18 to FR-21).'),
]
PICTURES = len(C.DIAGRAMS) - 2  # index of the first tool report
FIRST_SHOT = len(C.DIAGRAMS)
C.DIAGRAMS += [('Application source code', 'Generated App/README.md')] * len(SHOTS)
APP_IMAGES = [ROOT / 'Generated App' / 'screenshots' / f'{name}.png' for name, _, _ in SHOTS]

UI = [
    ('h1', 'Chapter 4: Implementation and Testing'),
    ('h2', '4.1 Implementation'),
    ('h3', '4.1.1 Method of Development'),
    ('p', 'The platform was built as a demonstration web application that covers the 22 functional requirements of '
          'Table 7. Its page layout follows the style of the Upwork marketplace.'),
    ('table', ['Part', 'Choice'], [
        ['Language', 'Python; HTML and CSS for the pages, with no JavaScript framework'],
        ['Framework', 'Django'],
        ['Database', 'SQLite, filled with demonstration data on first start'],
        ['External systems', 'The Payment Gateway is simulated; a button or a JSON message stands for the Leak Sensor Device'],
        ['Hosting', 'Prepared for Vercel'],
        ['Tools', 'Git and GitHub for versions, draw.io for the diagrams'],
    ], [3, 7]),
    ('p', 'Automated tests cover the route from service request to review, the declined payment, the leak report, '
          'registration, technician approval and suspension.'),
    ('p', '**Limits of the demonstration.** It is not a production system: security was left out on purpose, no real '
          'money moves, and on Vercel new data is lost when the server restarts. Arabic pages (NFR-09) and daily '
          'backups (NFR-06) are not built, and performance, availability and load (NFR-01 to NFR-03) were not measured.'),
    ('h3', '4.1.2 Screenshots from the App'),
]
for i, (_, title, text) in enumerate(SHOTS):
    UI += [('figure', FIRST_SHOT + i, f'Figure {14 + i}. {title}', 1.7 if title == 'Administrator dashboard' else 5.2), ('p', text)]
UI.append(('break',))

REPORT = [
    ('h2', '4.2 Requirements Testing (Smell Detection)'),
    ('h3', '4.2.1 Tool Information'),
    ('p', '**ARTA** (Automatic Requirement Testability Analyzer, github.com/m-zakeri/ARTA) looks for words and sentence '
          'forms that make a requirement hard to test. Its web application needs a MySQL server, so its detection code and '
          'word list were run unchanged by a script that replaces only the database (Generated QA/run_arta.py). One fault '
          'had to be bridged: the vague pronoun detector passes two arguments to a function that accepts one.'),
    ('p', '**Vale 3.30.0** (vale.sh) with the **write-good** rules 0.5.1 is a general writing checker, used as a second '
          'opinion (Generated QA/run_vale.py). Its E-Prime rule, which flags every form of “to be”, is off.'),
    ('h3', '4.2.2 Analyzed Documentation'),
    *table(11, 'What was submitted to both tools', ['List', 'Requirements', 'ARTA findings', 'Vale findings'],
           [[RESULTS['arta'][r]['label'], str(RESULTS['arta'][r]['analysed']), str(count('arta', r)[0]), str(count('vale', r)[0])]
            for r, _ in RUNS], [5.5, 1.6, 1.5, 1.5], 'TableText'),
    ('h3', '4.2.3 Detection Results'),
    *table(12, 'Findings by smell category', ['Tool', 'Category', *[label for _, label in RUNS]],
           [[TOOLS[t], kind, *[str(sum(f[key] == kind for f in RESULTS[t][r]['findings'])) for r, _ in RUNS]]
            for t, key in (('arta', 'smell'), ('vale', 'rule'))
            for kind in sorted({f[key] for r, _ in RUNS for f in RESULTS[t][r]['findings']})],
           [1.2, 4.8, 1.3, 1.3, 1.4]),
    ('break',),
    ('sub', 'Evidence of execution'),
    ('figure', PICTURES, f'Figure {14 + len(SHOTS)}. ARTA report on the revised list', 1.6),
    ('figure', PICTURES + 1, f'Figure {15 + len(SHOTS)}. Vale report on the revised list', 5.5),
    ('break',),
    ('h3', '4.2.4 Results Evaluation'),
    *table(13, 'Verdicts for every run', ['Tool', 'List', 'Findings', TP, PA, FP],
           [[TOOLS[t], label, *map(str, count(t, r))] for t in TOOLS for r, label in RUNS], [1.2, 2, 1.3, 1.6, 1.9, 1.6]),
    *table(14, 'ARTA findings on the revised list', DETAIL, grouped('arta', 'baseline'), [2.2, 1.4, 0.6, 1.6, 4.2]),
    *table(15, 'Vale findings on the revised list', DETAIL, grouped('vale', 'baseline'), [2.2, 1.4, 0.6, 1.6, 4.2]),
    *table(16, 'Correct findings on the original list', ['Tool', 'Original ID', 'Word', 'Verdict', 'Reason'],
           [[TOOLS[t], f['req'], f['word'], verdict, why] for t in TOOLS for f, verdict, why in judged(t, 'original') if verdict != FP],
           [0.9, 1.3, 1.2, 1.6, 5]),
    ('p', 'All other findings on the original list are false positives of the same kinds as above.'),
    ('h3', '4.2.5 Missed Issues (False Negatives)'),
    *table(17, 'Real problems that the tools did not report', ['Requirement', 'Problem found by hand', 'Action'], [
        ['FR-01', 'No requirement stopped two accounts from using one email address.', 'Fixed'],
        ['FR-10', 'Does not say which technician, or in what order the statuses go.', 'Fixed'],
        ['FR-13', 'Does not say what amount is paid.', 'Fixed'],
        ['FR-15', '“when a booking changes” does not say which changes.', 'Fixed'],
        ['FR-06, FR-17', 'Requests go to technicians of a category, but no technician ever chose one.', 'Fixed in FR-17'],
        ['FR-20', 'Does not say what suspending an account does.', 'Fixed'],
        ['FR-22', 'The leak request has no address or date.', 'Fixed'],
        ['NFR-01', 'The page time has no load condition.', 'Fixed'],
        ['FR-09', 'Nothing says what happens to the quotations that were not accepted.', 'Open: team decision'],
        ['NFR-04', 'Two obligations in one requirement.', 'Open: team decision'],
        ['Original list', '3 conflicts and 6 overlaps: neither tool compares requirements with each other.', 'Resolved in 2.4'],
    ], [2, 6.2, 1.8]),
    ('h3', '4.2.6 Inaccurate Findings'),
    ('p', '**Defined names read as vague words.** “On the Way” and “Completed” are booking statuses, yet ARTA flagged them.'),
    ('p', '**Words read without their phrase.** “back” in “back up the database” was reported as an ambiguous adverb.'),
    ('p', f'**Requirement wording read as bad style.** Vale reported “shall” as too wordy {n_shall} times, which is '
          f'{n_shall} of its {v[0]} findings on the revised list.'),
    ('h3', '4.2.7 Corrective Actions'),
    *table(18, 'Record of fixes', ['ID', 'Found by', 'Before', 'After'],
           [[req, SOURCE[req], old_text(req), FIXES[req]] for req in FIXES], [0.9, 1.3, 3.9, 3.9]),
    ('p', f'After the fixes both tools were run again: ARTA reports {count("arta", "corrected")[0]} findings and Vale '
          f'{count("vale", "corrected")[0]}, all false positives. The fixes are included in Tables 2 and 7.'),
    ('h3', '4.2.8 Cross-Diagram Consistency'),
    *table(19, 'Consistency validation', ['Compared', 'Found', 'Resolution'], [
        ['Requirements ↔ Use case diagram', 'Every requirement maps to a use case. Notifications were drawn only for status updates.', 'Added to Accept Quotation and Cancel Booking.'],
        ['Requirements ↔ Activity diagram', 'The technician did not choose a service category.', 'Added to the upload step and FR-17.'],
        ['Requirements ↔ Sequence diagrams', 'The full and divided diagrams follow the requirements they show.', 'Consistent.'],
        ['Class diagram ↔ Sequence diagrams', 'The four operations sent to System are in the System class. Web Application and Database are not modelled as classes.', 'Consistent; the two are infrastructure.'],
        ['Class diagram ↔ Requirements', 'Technician had no service category, and no account could be marked suspended.', 'Association and attribute added.'],
        ['Context diagram ↔ Data flow diagram', f'All {len(CONTEXT)} flow names of the context diagram appear in the data flow diagram.', 'Consistent.'],
        ['State machine ↔ Requirements', 'The leak alert leads to the service request of FR-22.', 'Consistent. The alarm is device behaviour.'],
        ['Requirements ↔ UI/UX', 'All 22 functional requirements have a page or action. Sign-up first asked for no email address (FR-01).', 'Unique email added to sign-up.'],
    ], [2.4, 4.8, 2.8]),
    ('h3', '4.2.9 Overall Tool Evaluation'),
    ('p', f'**ARTA** is built for requirements: on the revised list {a[1]} of its {a[0]} findings was correct and led to '
          'a fix. It judges single words, flags defined terms and needed a workaround to run.'),
    ('p', f'**Vale** is quick and explains each finding, but none of its {v[0]} findings on the revised list was '
          'a real problem, because it checks writing style rather than requirements.'),
    ('p', '**Contribution.** The tools are only a first filter for wording. The missing conditions, conflicts, overlaps '
          'and diagram differences, the most serious problems here, were all found by manual review.'),
    ('break',),
]

end = C.DOC.index(('h1', 'Chapter 5: Conclusion'))
C.DOC[end:end] = UI + REPORT

for i, block in enumerate(C.DOC):
    if block[0] == 'table' and block[1] == ['ID', 'Requirement', 'Revised description', 'Actor']:
        C.DOC[i] = ('table', block[1], [[r[0], r[1], FIXES.get(r[0], r[2]), r[3]] for r in block[2]], *block[3:])
    elif block[0] == 'table' and block[1] == ['ID', 'Requirement description']:
        C.DOC[i] = ('table', block[1], [[r[0], r[1] if r[0] not in FIXES else r[1].split(': ')[0] + ': ' + FIXES[r[0]]]
                                        for r in block[2]], *block[3:])
    elif block[0] == 'p' and block[1].startswith('**Table 10:**'):
        C.DOC[i] = ('p', block[1] + '; **Tables 11–19:** quality assurance and smell detection')
    elif block[0] == 'p' and block[1].startswith('**Figures 1–13:**'):
        C.DOC[i] = ('p', block[1] + f'; **Figures 14–{13 + len(SHOTS)}:** screenshots of the application; '
                    f'**Figures {14 + len(SHOTS)}–{15 + len(SHOTS)}:** evidence of the tool runs')
    elif block[0] == 'p' and block[1].startswith('Final functional baseline'):
        C.DOC[i] = ('p', block[1] + ' The wording fixes of section 4.2.7 are included.')
