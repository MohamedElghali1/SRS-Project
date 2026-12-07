"""Runs Vale (https://vale.sh) with its write-good rules on the same three requirement sets as run_arta.py.

    & "Generated QA\\.venv\\Scripts\\python.exe" -I "Generated QA\\run_vale.py"
"""
import html
import importlib.util
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
VALE = HERE / 'vale' / 'bin' / 'vale.exe'

spec = importlib.util.spec_from_file_location('run_arta', HERE / 'run_arta.py')
run_arta = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run_arta)


def vale(*args):
    done = subprocess.run([VALE, '--config', '.vale.ini', *args], cwd=HERE, capture_output=True,
                          encoding='utf-8')
    if done.returncode > 1:  # 0 = clean, 1 = findings, anything else = Vale itself failed
        sys.exit(done.stderr or done.stdout)
    return done.stdout


def main():
    results, page, console = {}, [], [vale('--version')]
    OUT = run_arta.OUT
    (OUT / 'vale_input').mkdir(parents=True, exist_ok=True)
    for key, (label, requirements) in run_arta.sets().items():
        name = (OUT / 'vale_input' / f'{key}.txt').relative_to(HERE).as_posix()
        # one requirement per paragraph, so Vale's line number tells us which requirement it flagged
        lines = [f'{rid}  {text}' for rid, text in requirements]
        (HERE / name).write_text('\n\n'.join(lines) + '\n', encoding='utf-8')
        alerts = [a for found in json.loads(vale('--output=JSON', name)).values() for a in found]
        findings = []
        for a in sorted(alerts, key=lambda a: (a['Line'], a['Span'])):
            index = (a['Line'] - 1) // 2
            findings.append({'req': requirements[index][0], 'rule': a['Check'].split('.')[-1],
                             'word': a['Match'], 'message': a['Message'], 'severity': a['Severity'],
                             'start': a['Span'][0] - 1, 'stop': a['Span'][1]})
        results[key] = {'label': label, 'analysed': len(requirements), 'findings': findings}
        console.append(f'> vale --config .vale.ini {name}\n' + vale('--output=line', name))
        print(f'\n=== {label}: {len(requirements)} requirements, {len(findings)} findings')
        for f in findings:
            print(f"{f['req']:<7} {f['rule']:<10} '{f['word']}'")
        page.append(f'<h2>{html.escape(label)}: {len(findings)} findings in {len(requirements)} requirements</h2>'
                    '<table><tr><th>ID</th><th>Rule</th><th>Vale message</th><th>Requirement (match highlighted)</th></tr>')
        shall = [f for f in findings if f['word'] == 'shall']
        for f in (f for f in findings if f['word'] != 'shall'):
            line = lines[[r for r, _ in requirements].index(f['req'])]
            a, b = f['start'], f['stop']
            page.append(f"<tr><td>{f['req']}</td><td>{f['rule']}</td><td>{html.escape(f['message'])}</td>"
                        f"<td>{html.escape(line[:a].split('  ', 1)[-1])}<mark>{html.escape(line[a:b])}</mark>"
                        f"{html.escape(line[b:])}</td></tr>")
        page.append(f"<tr><td>{len({f['req'] for f in shall})} requirements</td><td>TooWordy</td>"
                    f"<td>{html.escape(shall[0]['message'])}</td><td><mark>shall</mark>: {len(shall)} findings, "
                    'grouped here; each is listed in vale_console.txt</td></tr></table>')
    (OUT / 'vale_results.json').write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding='utf-8')
    (OUT / 'vale_console.txt').write_text('\n'.join(console), encoding='utf-8')
    (OUT / 'vale_report.html').write_text(
        '<!doctype html><meta charset="utf-8"><title>Vale findings</title><style>body{font:14px Segoe UI,Arial;margin:24px}'
        'table{border-collapse:collapse;width:100%}td,th{border:1px solid #bbb;padding:5px 8px;text-align:left;vertical-align:top}'
        'th{background:#e8edf3}mark{background:#ffe45c}</style>'
        f'<h1>Vale (write-good rules) on HMSP requirements ({date.today()})</h1>' + ''.join(page), encoding='utf-8')


if __name__ == '__main__':
    main()
