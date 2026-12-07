"""Runs ARTA's own detectors (Generated QA/arta/) on the HMSP requirements.

ARTA's web demo is offline and the full app needs Django + MySQL, so the three database objects its
detectors read and write (Smell, Word, Finding) are replaced by in-memory stand-ins. The detection
code and word list are ARTA's, unchanged: https://github.com/m-zakeri/ARTA

    & "Generated QA\\.venv\\Scripts\\python.exe" -I "Generated QA\\run_arta.py"
"""
import ast
import html
import importlib.util
import json
import sys
import types
from datetime import date
from pathlib import Path

import openpyxl

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ARTA = HERE / 'arta'
V4 = 'v4' in sys.argv[1:]
OUT = HERE / 'v4' if V4 else HERE
COLUMNS = {  # smell title in ARTA's code -> column in ARTA's published word list
    'Subjective Language': 'Subjective Language',
    'Ambiguous Adverbs and Adjectives': 'Ambiguous Adv, Adj',
    'Loopholes': 'Loopholes',
    'Open-ended, non-verifiable terms': 'Open-ended, Non-verifiable terms',
}
DETECTORS = ['SubjectiveLanguageSmell', 'AmbiguousAdverbAdjectiveSmell', 'LoopholesSmell', 'OpenEndedTermsSmell',
             'SuperlativeSmell', 'ComparativesSmell', 'VaguePronounSmell', 'NegativeStatementSmell']


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def dictionaries():
    rows = list(openpyxl.load_workbook(ARTA / 'SmellyWordsDictionary.xlsx', read_only=True)
                .worksheets[0].iter_rows(values_only=True))
    return {title: [str(r[1]).lower() for r in rows[1:] if r[rows[0].index(col)] == 'T']
            for title, col in COLUMNS.items()}


class Words:
    def __init__(self, items):
        self.items = items
        self.by_word = {w['word']: w for w in items}

    def all(self):
        return self

    values = all

    def filter(self, word):
        return Words([self.by_word[word]] if word in self.by_word else [])

    def first(self):
        return self.items[0] if self.items else None

    def __iter__(self):
        return iter(self.items)


DICT = dictionaries()
found = set()


def new_smell(title):
    words = Words([{'id': i, 'word': w} for i, w in enumerate(DICT.get(title, []))])
    return types.SimpleNamespace(title=title, dictionary=words), True


def record(smell, index_start, index_stop, requirement, **_):
    found.add((requirement.id, smell.title, index_start, index_stop))
    return None, True


package = types.ModuleType('detector')
package.__path__ = []
models = types.ModuleType('detector.models')
models.Smell = types.SimpleNamespace(objects=types.SimpleNamespace(get_or_create=new_smell))
models.Finding = types.SimpleNamespace(objects=types.SimpleNamespace(get_or_create=record, create=record))
sys.modules.update({'detector': package, 'detector.models': models})
abstract = load('detector.abstract_detector', ARTA / 'abstract_detector.py')
smells = load('detector.smells_detector', ARTA / 'smells_detector.py')
# Bug in ARTA: VaguePronounSmell calls get_smell_object with two arguments, but it takes one.
one_argument = abstract.get_smell_object
smells.get_smell_object = lambda title, *_: one_argument(title)


def analyse(requirements):
    """requirements: [(id, text)] -> findings in document order"""
    found.clear()
    errors = []
    for rid, text in requirements:
        requirement = types.SimpleNamespace(id=rid, description=text.replace('’', "'"))
        for name in DETECTORS:
            try:
                getattr(smells, name)().find(requirement)
            except Exception as e:  # a detector that crashes is a result worth reporting
                errors.append(f'{name} on {rid}: {type(e).__name__}: {e}')
    text_of = {rid: t.replace('’', "'") for rid, t in requirements}
    order = [rid for rid, _ in requirements]
    findings = [{'req': r, 'smell': s, 'start': a, 'stop': b, 'word': text_of[r][a:b],
                 'inside_word': (a > 0 and text_of[r][a - 1].isalpha()) or text_of[r][b:b + 1].isalpha()}
                for r, s, a, b in sorted(found, key=lambda f: (order.index(f[0]), f[2], f[1]))]
    return findings, errors, text_of


def literals(path, *names):
    """The named lists of literals from a .py file, without running it (v2/content.py reads our results)."""
    tree = ast.parse(path.read_text(encoding='utf-8'))
    found_names = {n.targets[0].id: n.value for n in tree.body
                   if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in names}
    return [ast.literal_eval(found_names[n]) for n in names]


def sets():
    base = ROOT / 'Generated SRS'
    srs = load('content_team', base / ('v4' if V4 else '') / 'build' / 'content.py')
    fixes, = literals(base / ('v4' if V4 else 'v3') / 'build' / 'extra.py', 'FIXES')
    fr = lambda rows: [(f'FR-{i:02d}', r[1]) for i, r in enumerate(rows, 1)]
    nfr = [(f'NFR-{i:02d}', r[1]) for i, r in enumerate(srs.NFR, 1)]
    revised = fr(srs.REVISED) + nfr
    return {'baseline': (f'Revised list: {len(srs.REVISED)} FRs and {len(srs.NFR)} NFRs', revised),
            'original': (f'Original list: {len(srs.ORIGINAL)} FRs and {len(srs.NFR)} NFRs', fr(srs.ORIGINAL) + nfr),
            'corrected': ('Revised list after corrective actions', [(i, fixes.get(i, t)) for i, t in revised])}


def main():
    OUT.mkdir(exist_ok=True)
    results, page = {}, []
    for key, (label, requirements) in sets().items():
        findings, errors, text_of = analyse(requirements)
        results[key] = {'label': label, 'analysed': len(requirements), 'findings': findings, 'errors': errors}
        print(f'\n=== {label}: {len(requirements)} requirements, {len(findings)} findings, {len(errors)} errors')
        for f in findings:
            print(f"{f['req']:<7} {f['smell']:<34} '{f['word']}'" + ('   [inside another word]' if f['inside_word'] else ''))
        for e in errors:
            print('ERROR', e)
        page.append(f'<h2>{html.escape(label)}: {len(findings)} findings in {len(requirements)} requirements</h2><table>'
                    '<tr><th>ID</th><th>Smell</th><th>Requirement (match highlighted)</th></tr>')
        for f in findings:
            t, a, b = text_of[f['req']], f['start'], f['stop']
            page.append(f"<tr><td>{f['req']}</td><td>{html.escape(f['smell'])}</td><td>{html.escape(t[:a])}"
                        f"<mark>{html.escape(t[a:b])}</mark>{html.escape(t[b:])}</td></tr>")
        page.append('</table>')
    (OUT / 'arta_results.json').write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding='utf-8')
    (OUT / 'arta_report.html').write_text(
        '<!doctype html><meta charset="utf-8"><title>ARTA findings</title><style>body{font:14px Segoe UI,Arial;margin:24px}'
        'table{border-collapse:collapse;width:100%}td,th{border:1px solid #bbb;padding:5px 8px;text-align:left;vertical-align:top}'
        'th{background:#e8edf3}mark{background:#ffe45c}</style>'
        f'<h1>ARTA smell detection on HMSP requirements ({date.today()})</h1>' + ''.join(page), encoding='utf-8')


if __name__ == '__main__':
    main()
