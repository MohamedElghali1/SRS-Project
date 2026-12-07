"""What v3 adds to the team's SRS (Generated SRS/build/content.py, which is not edited):
wording fixes, corrected copies of three diagrams, the UI/UX placeholder and the quality assurance report.
"""
import html
import json
import re
from pathlib import Path
from xml.etree import ElementTree

import content as C

ROOT = Path(__file__).resolve().parents[3]

# Wording fixes found by the quality assessment: revised ID -> new description.
FIXES = {
    'FR-01': 'The system shall allow a registered user to log in with their email and password, and to log out.',
    'FR-05': 'The system shall allow a customer to accept one quotation for a service request, and shall create a booking from the accepted quotation.',
    'FR-06': 'The system shall set a new booking to Booked, allow its technician to set it to On the Way, In Progress or Completed, and set it to Cancelled when the customer, the technician or an account suspension cancels the booking.',
    'FR-10': 'The system shall limit each user to the functions that the actor and system function interaction matrix (Table 8) marks for their role.',
    'FR-14': 'The system shall require a technician to upload an identity document for verification before they can receive service requests, and shall allow a replacement document after a rejection.',
    'FR-34': 'The system shall allow a customer to confirm or dispute a Completed booking within 48 hours of the status becoming Completed, and handle a dispute as a complaint that holds the payment until an administrator decides.',
    'FR-36': 'The system shall allow an administrator to view, suspend and reactivate user accounts, recording the reason for a suspension; on a suspension, the system shall cancel the user’s open service requests and bookings and notify the other party.',
    'FR-39': 'The system shall allow an administrator to view all bookings with their status, and reports on service requests, bookings, payments, commission revenue and complaints.',
    'FR-45': 'The system shall, when a customer’s leak sensor confirms a leak, create a plumbing service request for the sensor’s saved address with the next time window after the confirmation, send it to matching technicians and notify the customer.',
    'NFR-05': 'The system shall back up the database every day and its transaction log every 15 minutes, so that after a failure the database is restored within 4 hours with at most 15 minutes of data lost.',
    'NFR-09': 'The system shall work on the two latest versions, at the time of release, of Chrome, Edge, Firefox and Safari, on screens at least 360 pixels wide.',
}

SOURCE = {'FR-01': 'Manual', 'FR-05': 'ARTA', 'FR-06': 'Vale', 'FR-10': 'ARTA (partly)', 'FR-14': 'Manual (activity diagram)',
          'FR-34': 'Manual', 'FR-36': 'Manual', 'FR-39': 'Vale (partly)', 'FR-45': 'ARTA', 'NFR-05': 'Vale (partly)',
          'NFR-09': 'ARTA (partly)'}
assert set(SOURCE) == set(FIXES)

# --- our judgement of the tool findings ----------------------------------------
TP, PA, FP = 'True Positive', 'Partially Accurate', 'False Positive'
UNCLEAR_WHICH = (TP, '“which creates a booking” can refer to the request or to the quotation.')
UNLISTED = (PA, 'The word is clear, but the allowed pages and actions are not listed.')
MOVING = (PA, 'The browsers are named, but “latest” moves with time.')
NEGATIVE = (TP, 'A negative statement, which ISO/IEC/IEEE 29148 advises against; later rewritten positively.')
MONITOR = (PA, 'Reported as too wordy; the real fault is that “monitor” names no testable action.')
WHICH_IT = (PA, 'Reported as too wordy; the real fault is that “it” can mean the database or its log.')
HIDDEN = (TP, 'Hides who cancels, which is why FR-46 and FR-47 conflicted.')

REAL = {  # (tool, run, requirement, matched text): every finding that is not a false positive
    ('arta', 'baseline', 'FR-05', 'which'): UNCLEAR_WHICH,
    ('arta', 'baseline', 'FR-10', 'limit'): UNLISTED,
    ('arta', 'baseline', 'FR-45', 'earliest'): (TP, 'Does not say earliest of which time windows, counted from when.'),
    ('arta', 'baseline', 'NFR-09', 'latest'): MOVING,
    ('arta', 'original', 'FR-05', 'which'): UNCLEAR_WHICH,
    ('arta', 'original', 'FR-09', 'not'): NEGATIVE,
    ('arta', 'original', 'FR-36', 'not'): NEGATIVE,
    ('arta', 'original', 'FR-11', 'limit'): UNLISTED,
    ('arta', 'original', 'NFR-09', 'latest'): MOVING,
    ('vale', 'baseline', 'FR-06', 'is cancelled'): (TP, '“set it to Cancelled when it is cancelled” is circular and names nobody who cancels.'),
    ('vale', 'baseline', 'FR-06', 'it is'): (PA, 'Reported as too wordy; the real fault is the circular wording.'),
    ('vale', 'baseline', 'FR-39', 'monitor'): MONITOR,
    ('vale', 'baseline', 'NFR-05', 'it is'): WHICH_IT,
    ('vale', 'original', 'FR-46', 'is cancelled'): HIDDEN,
    ('vale', 'original', 'FR-47', 'is cancelled'): HIDDEN,
    ('vale', 'original', 'FR-07', 'is done'): (PA, 'The system cannot tell when the work “is done”.'),
    ('vale', 'original', 'FR-57', 'monitor'): MONITOR,
    ('vale', 'original', 'NFR-05', 'it is'): WHICH_IT,
}
STATUS = 'A booking status, which is a defined term, or a verb with one clear meaning.'
DEVELOPERS = 'The actor is clear and the sentence states how to test it.'
NOISE = {  # why the other findings are false positives
    'arta': {
        'Way': STATUS, 'Completed': STATUS, 'completed': STATUS,
        'new': 'Means just created or first-time, not a judgement.',
        'require': 'States an obligation precisely.',
        'available': 'A value the technician sets, or a measured percentage (NFR-04).',
        'that': 'Clearly refers to the noun before it.', 'which': '“time windows in which” is clear.',
        'not': 'A condition inside the sentence, not a negative requirement.',
        'amount': 'A named data field or part of the system.', 'method': 'A named data field or part of the system.',
        'personal': '“personal data” is the term of Law No. 151 of 2020.',
        'every': 'A measurable frequency or a complete set.',
        'least': '“at least” / “at most” give a measurable limit.', 'most': '“at least” / “at most” give a measurable limit.',
        'back': 'Part of the verb “back up”.', 'wide': '“360 pixels wide” is measurable.',
        'full': '“full payment” means the whole amount.',
    },
    'vale': {
        'shall': '“shall” is the standard keyword of a requirement.',
        'only': 'States an exact restriction that can be tested.',
        'is Completed': STATUS, 'is completed': STATUS,
        'be built': DEVELOPERS, 'be added': DEVELOPERS, 'is restored': DEVELOPERS,
        'it is': 'Clear in its sentence.', 'is submitted': 'Clear in its sentence.',
    },
}
AFTER_FIX = {'limit': 'The allowed functions are now defined by Table 8.', 'latest': 'Now fixed to the time of release.',
             'next': '“the next time window after the confirmation” is exact.'}

QA = ROOT / 'Generated QA'
RESULTS = {t: json.loads((QA / f'{t}_results.json').read_text(encoding='utf-8')) for t in ('arta', 'vale')}
NAME = {'arta': 'ARTA', 'vale': 'Vale'}
RUNS = [('baseline', 'Revised'), ('original', 'Original'), ('corrected', 'After fixes')]


def judged(tool, run):
    """Every finding with our verdict. A finding we have not judged stops the build."""
    for f in RESULTS[tool][run]['findings']:
        key = (tool, run, f['req'], f['word'])
        if key in REAL:
            yield (f, *REAL[key])
        else:
            yield f, FP, (run == 'corrected' and AFTER_FIX.get(f['word'])) or NOISE[tool][f['word']]


def count(tool, run):
    verdicts = [v for _, v, _ in judged(tool, run)]
    return [len(verdicts), verdicts.count(TP), verdicts.count(PA), verdicts.count(FP)]


used = {(t, r, f['req'], f['word']) for t in NAME for r, _ in RUNS for f in RESULTS[t][r]['findings']}
assert set(REAL) <= used, set(REAL) - used
assert all(count(t, 'corrected')[1:3] == [0, 0] for t in NAME)


def grouped(tool, run):
    groups = {}
    for f, verdict, why in judged(tool, run):
        g = groups.setdefault((verdict, why), {'ids': {}, 'words': {}, 'n': 0})
        g['ids'][f['req']] = g['words'][f['word']] = None
        g['n'] += 1
    return [[', '.join(g['ids']) if len(g['ids']) <= 7 else f'{len(g["ids"])} requirements', ', '.join(g['words']),
             str(g['n']), verdict, why]
            for (verdict, why), g in sorted(groups.items(), key=lambda kv: [TP, PA, FP].index(kv[0][0]))]


def labels(path):
    root = ElementTree.parse(ROOT / path).getroot()
    clean = lambda v: ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', v)).split())
    return [(c.get('edge') == '1', clean(c.get('value'))) for c in root.iter('mxCell') if c.get('value')]


FLOWS = {name for is_edge, name in labels(C.GD + '02_context.drawio') if is_edge}
assert FLOWS <= {name for _, name in labels(C.GD + '06_data_flow.drawio')}, 'context and data flow diagrams differ'

# --- corrected diagram copies and the tool report pictures ---------------------
for i, (title, source, *tab) in enumerate(C.DIAGRAMS):
    copy = C.GD + 'v3/' + Path(source).name
    if (ROOT / copy).exists():
        C.DIAGRAMS[i] = (title, copy, *tab)
ARTA_PICTURE = len(C.DIAGRAMS)
C.DIAGRAMS += [('ARTA smell detection report', 'Generated QA/arta_report.html'),
               ('Vale smell detection report', 'Generated QA/vale_report.html')]


def table(number, title, header, rows, weights, style='TableSmall'):
    return [('caption', f'Table {number}. {title}'), ('table', header, rows, weights, style)]


def old_text(req):
    kind, number = req.split('-')
    return C.NFR[int(number) - 1][1] if kind == 'NFR' else C.REVISED[int(number) - 1][1]


n_shall = sum(f['word'] == 'shall' for f in RESULTS['vale']['baseline']['findings'])
a, v = count('arta', 'baseline'), count('vale', 'baseline')

UI = [
    ('h1', '1.9 UI/UX Implementation'),
    ('p', 'To be completed after this specification is final: the working prototype, its screens and navigation, and the '
          'traceability from requirements to diagrams to screens.'),
]

REPORT = [
    ('h1', '1.10 Quality Assurance & Smell Detection Report'),
    ('h3', '1.10.1 Tool Information'),
    ('p', '**ARTA (Automatic Requirement Testability Analyzer)** is an open-source research tool '
          '(github.com/m-zakeri/ARTA) that looks for requirement smells that make a requirement hard to test. Four of its '
          'detectors search for words from a dictionary (subjective language, ambiguous adverbs and adjectives, loopholes, '
          'open-ended terms) and four use part-of-speech tags (superlatives, comparatives, vague pronouns, negative statements).'),
    ('p', 'ARTA’s online demo was offline and its web application needs a MySQL server, so its detection code and word list '
          'were run unchanged by a script that replaces only the database (Generated QA/run_arta.py). One fault had to be '
          'bridged: the vague pronoun detector passes two arguments to a function that accepts one. The published word list '
          'has no loophole words.'),
    ('p', '**Vale 3.30.0** (vale.sh) with the **write-good** rules 0.5.1 is an open-source writing linter that companies such '
          'as GitLab run on their documentation. It was added as a second opinion (Generated QA/run_vale.py). Its E-Prime '
          'check, which flags every form of “to be”, is off, as in the original write-good tool.'),
    ('h3', '1.10.2 Analyzed Documentation'),
    *table(11, 'What was submitted to both tools', ['List', 'Requirements', 'ARTA findings', 'Vale findings'],
           [[RESULTS['arta'][r]['label'], str(RESULTS['arta'][r]['analysed']), str(count('arta', r)[0]), str(count('vale', r)[0])]
            for r, _ in RUNS], [5.5, 1.6, 1.5, 1.5], 'TableText'),
    ('h3', '1.10.3 Detection Results'),
    *table(12, 'Findings by smell category', ['Tool', 'Category', *[label for _, label in RUNS]],
           [[NAME[t], kind, *[str(sum(f[key] == kind for f in RESULTS[t][r]['findings'])) for r, _ in RUNS]]
            for t, key in (('arta', 'smell'), ('vale', 'rule'))
            for kind in sorted({f[key] for r, _ in RUNS for f in RESULTS[t][r]['findings']})],
           [1.2, 4.8, 1.3, 1.3, 1.4]),
    ('p', 'Neither tool checks for inconsistent, redundant, incomplete or compound requirements, so those were reviewed by '
          'hand (1.10.5).'),
    ('break',),
    ('sub', 'Evidence of execution'),
    ('figure', ARTA_PICTURE, 'Figure 12. ARTA report on the revised list (first rows)'),
    ('break',),
    ('figure', ARTA_PICTURE + 1, 'Figure 13. Vale report on the revised list'),
    ('break',),
    ('h3', '1.10.4 Results Evaluation'),
    *table(13, 'Verdicts for every run', ['Tool', 'List', 'Findings', TP, PA, FP],
           [[NAME[t], label, *map(str, count(t, r))] for t in NAME for r, label in RUNS], [1.2, 2, 1.3, 1.6, 1.9, 1.6]),
    *table(14, 'ARTA findings on the revised list, grouped by verdict and reason',
           ['Requirements', 'Word', 'No.', 'Verdict', 'Reason'], grouped('arta', 'baseline'), [2.4, 1.4, 0.6, 1.5, 4.1]),
    *table(15, 'Vale findings on the revised list, grouped by verdict and reason',
           ['Requirements', 'Word', 'No.', 'Verdict', 'Reason'], grouped('vale', 'baseline'), [2.4, 1.4, 0.6, 1.5, 4.1]),
    *table(16, 'Correct and partly correct findings on the original list', ['Tool', 'Original ID', 'Word', 'Verdict', 'Reason'],
           [[NAME[t], f['req'], f['word'], verdict, why] for t in NAME for f, verdict, why in judged(t, 'original') if verdict != FP],
           [0.9, 1.3, 1.4, 1.6, 4.8]),
    ('p', 'All other findings on the original list are false positives of the same kinds as above.'),
    ('h3', '1.10.5 Missed Issues (False Negatives)'),
    *table(17, 'Real problems that the tools did not report', ['Requirements', 'Problem found by hand', 'Action'], [
        ['FR-01', '“their credentials” does not say which.', 'Fixed'],
        ['FR-14', 'The activity diagram allows another upload after a rejection; no requirement did.', 'Fixed'],
        ['FR-34', '“within 48 hours” gives no starting point.', 'Fixed'],
        ['FR-36', 'The sentence about suspension had no “shall”.', 'Fixed'],
        ['FR-32, FR-36', 'When a technician is suspended, it is not said whether the customer’s service request reopens.', 'Open: team decision'],
        ['FR-42', 'Nothing says what happens if no administrator decides within 48 hours.', 'Open: team decision'],
        ['FR-29', '“once a week” names no payout day.', 'Open: team decision'],
        ['NFR-02, NFR-08, NFR-15', 'Two obligations in one requirement.', 'Open: team decision'],
        ['Original list', '7 conflicts and 19 overlaps: neither tool compares requirements with each other.', 'Resolved in 1.4'],
    ], [2.2, 6, 1.8]),
    ('p', 'Each tool also missed what the other reported: ARTA did not report the circular wording of FR-06 or “monitor” in '
          'FR-39, and Vale did not report “which” in FR-05 or “earliest” in FR-45.'),
    ('h3', '1.10.6 Inaccurate Findings'),
    ('p', '**Defined names read as vague words.** “On the Way” and “Completed” are booking statuses, yet ARTA flagged them.'),
    ('p', '**Measurable limits read as superlatives.** “at least 99.5%” and “at most 15 minutes” are what make those '
          'requirements testable.'),
    ('p', '**Words read without their phrase.** “back” in “back up the database” was reported as an ambiguous adverb, and '
          '“require” as subjective language.'),
    ('p', f'**Requirement wording read as bad style.** Vale reported “shall” as too wordy {n_shall} times, which is '
          f'{n_shall} of its {v[0]} findings, and treats the exact restriction “only” as a weak adverb.'),
    ('h3', '1.10.7 Corrective Actions'),
    *table(18, 'Record of fixes', ['ID', 'Found by', 'Before', 'After'],
           [[req, SOURCE[req], old_text(req), FIXES[req]]
            for req in sorted(FIXES, key=lambda r: (r.startswith('N'), int(r.split('-')[1])))], [0.9, 1.3, 3.9, 3.9]),
    ('p', f'After the fixes both tools were run again: ARTA reports {count("arta", "corrected")[0]} findings and Vale '
          f'{count("vale", "corrected")[0]}, all false positives. Requirements were not reworded only to silence a tool. '
          'The fixes are included in Tables 2 and 9.'),
    ('h3', '1.10.8 Cross-Diagram Consistency'),
    *table(19, 'Consistency validation', ['Compared', 'Found', 'Resolution'], [
        ['Functional requirements ↔ Use case diagram', 'Every requirement maps to a use case (1.8). FR-10 applies to all and FR-18 is an alternate flow of Log In.', 'Consistent.'],
        ['Requirements ↔ Activity diagram', 'The diagram lets a rejected technician upload again; FR-14 did not say so.', 'Added to FR-14.'],
        ['Requirements ↔ Sequence diagrams', 'Payment was checked only for confirmation, although FR-03 also allows 48 hours without a dispute, and the payment hold of FR-34 was never lifted.', 'Message 50 of sequence 1 and message 17 of sequence 2 corrected.'],
        ['Class diagram ↔ Sequence diagrams', 'Five messages to the HMSP Server had no operation: get quotations, confirm booking, send complaint, get complaints, approve review.', 'Five operations added to HMSPServer (Figure 11).'],
        ['Context diagram ↔ Data flow diagram', f'All {len(FLOWS)} flow names of the context diagram appear in the Level 1 data flow diagram.', 'Consistent.'],
        ['State machine ↔ Requirements and class diagram', 'The leak sensor states match FR-45 and the LeakSensor class; booking statuses match FR-06 and the glossary.', 'Consistent. The valve and alarm are device behaviour outside the platform.'],
        ['Non-functional requirements ↔ Diagrams', 'NFR-13 asks for an audit log; sequence diagrams 2 and 3 log actions, but no class or data store holds the log.', 'Open: team decision.'],
        ['Requirements ↔ UI/UX', 'The prototype is not part of this version.', 'To be checked with 1.9.'],
    ], [2.4, 4.6, 3]),
    ('h3', '1.10.9 Overall Tool Evaluation'),
    ('p', f'**ARTA** is built for requirements. On the revised list {a[1]} of {a[0]} findings were correct and {a[2]} partly '
          'correct; it found unclear and moving wording that led to real fixes. It judges single words, flags defined terms, '
          'needed a workaround to run and its hosted demo no longer exists.'),
    ('p', f'**Vale** is quick to run, explains each finding and fits an automated build. On the revised list only {v[1]} of '
          f'{v[0]} findings was correct and {v[2]} partly correct, mostly because it is a general writing linter that '
          'dislikes “shall”.'),
    ('p', '**Contribution.** Both are useful first filters for wording and neither replaces review: the conflicts, overlaps, '
          'missing conditions and diagram mismatches, the most serious problems in this project, were all found by people.'),
    ('break',),
]

# --- put it into the team's document -------------------------------------------
end = C.DOC.index(('h1', 'Conclusion'))
C.DOC[end:end] = UI + REPORT

for i, block in enumerate(C.DOC):
    if block[0] == 'table' and block[1] == ['ID', 'Requirement', 'Revised description', 'Actor']:
        C.DOC[i] = ('table', block[1], [[r[0], r[1], FIXES.get(r[0], r[2]), r[3]] for r in block[2]], *block[3:])
    elif block[0] == 'table' and block[1] == ['ID', 'Requirement description']:
        C.DOC[i] = ('table', block[1], [[r[0], r[1] if r[0] not in FIXES else r[1].split(': ')[0] + ': ' + FIXES[r[0]]]
                                        for r in block[2]], *block[3:])
    elif block[0] == 'table' and block[1] == ['Member', 'Count', 'Original requirement IDs']:
        C.DOC[i] = ('table', block[1] + ['Other work'], [r + [''] for r in block[2]], [2.4, 0.8, 4, 2.8])
    elif block[0] == 'p' and block[1].startswith('**Figures 1–11:**'):
        C.DOC[i] = ('p', block[1] + '; **Figures 12–13:** evidence of the tool runs')
    elif block[0] == 'p' and block[1].startswith('**Table 10:**'):
        C.DOC[i] = ('p', block[1] + '; **Tables 11–19:** quality assurance and smell detection')
    elif block[0] == 'p' and block[1].startswith('Final functional baseline'):
        C.DOC[i] = ('p', block[1] + ' The wording fixes of section 1.10.7 are included.')
    elif block[0] == 'p' and block[1].startswith('The requirements engineering process'):
        C.DOC[i] = ('p', block[1] + ' The requirements were assessed with ARTA, with Vale and by hand (1.10).')
