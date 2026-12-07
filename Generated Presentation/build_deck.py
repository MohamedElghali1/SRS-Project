"""Builds Generated Presentation/HMSP_Presentation.pptx from the v3 SRS, using PowerPoint itself.

    python "Generated Presentation\\build_deck.py"
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(ROOT / 'Generated SRS' / 'build'), str(ROOT / 'Generated SRS' / 'v3' / 'build')]
import content as C   # the team's text
import extra          # v3 fixes, corrected diagrams and tool verdicts

OUT = HERE / 'HMSP_Presentation.pptx'


def png(index):
    _, source, *tab = C.DIAGRAMS[index]
    path = ROOT / source
    return str(path.parent / 'png' / (path.stem + (f'_p{tab[0] + 1}' if tab else '') + '.png'))


def bullets(title, *points):
    return {'title': title, 'points': list(points)}


def table(title, rows, widths):
    return {'title': title, 'rows': rows, 'widths': widths}


def diagram(title, index, *points):
    return {'title': title, 'picture': png(index), 'points': list(points)}


verdicts = [['Tool', 'Findings', 'True Positive', 'Partially Accurate', 'False Positive']]
verdicts += [[extra.NAME[t], *map(str, extra.count(t, 'baseline'))] for t in extra.NAME]

SLIDES = [
    {'title': ' '.join(C.TITLE), 'cover': ['Software Requirements Specification', *C.TEAM, 'Supervised by ' + C.SUPERVISOR],
     'logo': str(ROOT / 'Generated SRS' / 'build' / 'aast_logo.png')},
    bullets('The problem',
            'People find technicians through relatives, neighbours or a sticker on a wall.',
            'They cannot compare prices, check quality or keep a record.',
            'Technicians depend on word of mouth and lose time on wasted visits.'),
    bullets('Our solution: one web marketplace',
            'Customers describe the problem with photos and compare quotations.',
            'Only approved, available technicians in the area receive each request.',
            'Bookings are tracked, paid in the app and reviewed.',
            'Administrators verify technicians and resolve complaints.',
            'Optional leak sensor raises a plumbing request by itself.'),
    table('Stakeholders', [
        ['Stakeholder', 'Interest'],
        ['Customers', 'A trusted technician quickly, at a clear price'],
        ['Technicians', 'More customers nearby; easy bookings and earnings'],
        ['Platform owner', 'Commission, trust and growth'],
        ['Administrators', 'Verify, manage categories, handle complaints'],
        ['Government / regulators', 'Data protection law No. 151 of 2020'],
    ], [3, 7]),
    table(f'From {C.N0} requirements to {C.N1}', [
        ['Step', 'Result'],
        ['Written separately by the three members', f'{C.N0} functional requirements'],
        ['Conflicts found in the interaction matrix', f'{len(C.CONFLICT_PAIRS)} conflicts, {len(C.REMOVED)} requirements removed'],
        ['Overlaps found', f'{len(C.OVERLAP_PAIRS)} pairs, {len(C.MERGED)} requirements merged'],
        ['Revised baseline', f'{C.N1} functional and {len(C.NFR)} non-functional requirements'],
    ], [5, 5]),
    table('Conflicts we resolved', [
        ['One member wrote', 'Another wrote', 'Decision'],
        ['Pay after completion', 'Pay before work starts', 'Pay after completion'],
        ['Send to every technician', 'Send to free ones in the area', 'Only approved, available, nearby'],
        ['No cancelling once on the way', 'Cancel at any time', 'Only before On the Way'],
        ['Online payment only', 'Cash to the technician', 'Online, so commission is recorded'],
        ['Approve reviews first', 'Publish immediately', 'Approve within 48 hours'],
    ], [3.3, 3.3, 3.4]),
    bullets('What the system does',
            'Accounts: register with one-time codes, log in, reset, export, delete.',
            'Requests and quotations: match, quote, compare, accept; quotations expire in 48 hours.',
            'Bookings: status tracking, cancellation rules, completion confirmation or dispute.',
            'Money: card or mobile wallet, receipts, commission, weekly payouts.',
            'Trust: identity verification, moderated reviews, complaints.',
            'Administration: users, categories, reports.'),
    table('Quality targets (non-functional)', [
        ['Quality', 'Measurable target'],
        ['Performance', '95% of pages under 3 s with 500 users'],
        ['Availability', 'At least 99.5% each month'],
        ['Recoverability', 'Restore in 4 hours, lose at most 15 minutes'],
        ['Usability', '9 of 10 new customers create a request in 3 minutes'],
        ['Security', 'Hashed passwords, HTTPS, lock after 5 failed logins'],
        ['Localization', 'Arabic (right-to-left) and English, prices in EGP'],
    ], [3, 7]),
    diagram('Context diagram', 2),
    diagram('Use case diagram: accounts and customer', 0),
    diagram('Use case diagram: technician and administrator', 1),
    {**diagram('Sequence 1: log in, request, quotation, acceptance', 3), 'split': True},
    {**diagram('Sequence 1: status, completion, payment, review, payout', 4), 'split': True},
    {**diagram('Sequence 2: report a problem, decision, result', 5), 'split': True},
    diagram('Sequence 3: reports and suspension', 6, 'View reports', 'Suspend with a reason', 'Open bookings cancelled', 'Parties notified'),
    diagram('Activity: register and verify a technician', 9, 'Unique email and phone', 'One-time codes', 'Identity document', 'Approve or reject', 'Categories and areas'),
    diagram('State machine: leak sensor', 7),
    diagram('Data flow diagram (level 1)', 8, 'Seven processes', 'Seven data stores', 'Balanced with the context diagram'),
    diagram('Class diagram', 10),
    bullets('Quality assurance: how we checked',
            'ARTA, a requirement smell detector, on all functional and non-functional requirements.',
            'Vale, a writing linter used in industry, as a second opinion.',
            'We judged every finding: True Positive, Partially Accurate or False Positive.',
            'Manual review for what the tools miss, and a cross-diagram consistency check.'),
    table('Smell detection on the revised list', verdicts, [2, 2, 2, 2, 2]),
    table('What we fixed', [
        ['Where', 'Problem', 'Found by'],
        ['FR-05', 'Unclear “which creates a booking”', 'ARTA'],
        ['FR-06', 'Circular: “set it to Cancelled when it is cancelled”', 'Vale'],
        ['FR-45', '“earliest time window” of what?', 'ARTA'],
        ['FR-34', '“within 48 hours” of what?', 'Manual review'],
        ['Class diagram', 'Five server operations missing', 'Consistency check'],
        ['Sequence diagrams', '48-hour auto-confirmation and lifting the hold', 'Consistency check'],
    ], [2.5, 5, 2.5]),
    bullets('What we learned about the tools',
            'Both flag words, not meaning: most findings were false positives.',
            'Vale flags “shall” in every requirement.',
            'Neither found conflicts, overlaps or mismatches with the diagrams.',
            'They are a first filter; they do not replace review by people.'),
    bullets('Prototype', 'To be added when the prototype is final.'),
    table('Team contributions', [['Member', 'Requirements written', 'Other work']] + [
        [name, str(sum(r[3] == key for r in C.ORIGINAL)), '']
        for name, key in (('MohamedElghali Elrasheed', C.E), ('Mohamed Mustafa', C.M), ('Ali Esam', C.A))
    ], [3.5, 2.5, 4]),
    {'title': 'Thank you', 'cover': ['Questions?']},
]

# PowerShell drives PowerPoint. Only single quotes inside: the script travels as one command-line argument.
SCRIPT = r'''
$ErrorActionPreference = 'Stop'
$slides = Get-Content -Raw -Encoding UTF8 $env:DECK_SPEC | ConvertFrom-Json
$blue = 31 + 78 * 256 + 121 * 65536
$app = New-Object -ComObject PowerPoint.Application
try {
    $deck = $app.Presentations.Add(0)
    $deck.PageSetup.SlideWidth = 960
    $deck.PageSetup.SlideHeight = 540
    $n = 0
    foreach ($s in $slides) {
        $n++
        if ($s.cover) {
            $slide = $deck.Slides.Add($n, 1)
            $slide.Shapes.Item(1).TextFrame.TextRange.Text = $s.title
            $slide.Shapes.Item(1).TextFrame.TextRange.Font.Size = 40
            $slide.Shapes.Item(1).TextFrame.TextRange.Font.Color.RGB = $blue
            $slide.Shapes.Item(2).TextFrame.TextRange.Text = ($s.cover -join [char]13)
            $slide.Shapes.Item(2).TextFrame.TextRange.Font.Size = 20
            if ($s.logo) {
                $p = $slide.Shapes.AddPicture($s.logo, 0, -1, 0, 36)
                $p.LockAspectRatio = -1; $p.Height = 130; $p.Left = [single]((960 - $p.Width) / 2)
            }
            continue
        }
        $slide = $deck.Slides.Add($n, 11)
        $title = $slide.Shapes.Item(1)
        $title.Left = 40; $title.Top = 18; $title.Width = 880; $title.Height = 60
        $title.TextFrame.TextRange.Text = $s.title
        $title.TextFrame.TextRange.Font.Size = 30
        $title.TextFrame.TextRange.Font.Color.RGB = $blue
        $line = $slide.Shapes.AddLine(40, 82, 920, 82)
        $line.Line.ForeColor.RGB = $blue; $line.Line.Weight = 2
        $left = 40; $width = 880
        if ($s.split) {
            # a tall diagram as two columns, top half then bottom half, slightly overlapping
            foreach ($half in 0, 1) {
                $p = $slide.Shapes.AddPicture($s.picture, 0, -1, 0, 94)
                $p.ScaleHeight(1, -1); $p.ScaleWidth(1, -1)
                $cut = [single](0.48 * $p.Height)
                if ($half) { $p.PictureFormat.CropTop = $cut } else { $p.PictureFormat.CropBottom = $cut }
                $p.LockAspectRatio = -1
                $p.Width = 430
                if ($p.Height -gt 436) { $p.Height = 436 }
                $p.Left = [single](40 + 450 * $half + (430 - $p.Width) / 2)
                $p.Top = 94
            }
        } elseif ($s.picture) {
            if ($s.points.Count) { $width = 640 }
            $p = $slide.Shapes.AddPicture($s.picture, 0, -1, 40, 94)
            $p.LockAspectRatio = -1
            $p.Width = $width
            if ($p.Height -gt 432) { $p.Height = 432 }
            $p.Left = 40 + ($width - $p.Width) / 2
            $left = 700; $width = 220
        }
        if ($s.rows) {
            $rows = $s.rows.Count; $cols = $s.rows[0].Count
            $t = $slide.Shapes.AddTable($rows, $cols, 40, 108, 880, 40 * $rows).Table
            $sum = ($s.widths | Measure-Object -Sum).Sum
            for ($c = 1; $c -le $cols; $c++) { $t.Columns.Item($c).Width = [single](880 * [double]$s.widths[$c - 1] / $sum) }
            for ($r = 1; $r -le $rows; $r++) {
                for ($c = 1; $c -le $cols; $c++) {
                    $text = $t.Cell($r, $c).Shape.TextFrame.TextRange
                    $text.Text = [string]$s.rows[$r - 1][$c - 1]
                    $text.Font.Size = 18
                }
            }
        } elseif ($s.points.Count -and -not $s.split) {
            $box = $slide.Shapes.AddTextbox(1, $left, 112, $width, 380)
            $box.TextFrame.WordWrap = -1
            $range = $box.TextFrame.TextRange
            $range.Text = ($s.points -join [char]13)
            $range.Font.Size = 24
            if ($s.picture) { $range.Font.Size = 17 }
            $range.ParagraphFormat.Bullet.Visible = -1
            $range.ParagraphFormat.Bullet.Type = 1
            $range.ParagraphFormat.Bullet.Character = 8226
            $range.ParagraphFormat.SpaceAfter = 12
            $box.TextFrame.Ruler.Levels.Item(1).FirstMargin = 0
            $box.TextFrame.Ruler.Levels.Item(1).LeftMargin = 18
        }
    }
    $deck.SaveAs($env:DECK_OUT, 24)
    if ($env:DECK_PNG) { $deck.Export($env:DECK_PNG, 'PNG', 960, 540) }
    $deck.Close()
    Write-Output ('slides: ' + $n)
} finally {
    # PowerPoint is single-instance: quitting would also close whatever the user has open
    if ($app.Presentations.Count -eq 0) { $app.Quit() }
}
'''


def main():
    missing = [s['picture'] for s in SLIDES if 'picture' in s and not Path(s['picture']).exists()]
    if missing:
        sys.exit(f'Missing pictures, build the v3 SRS first: {missing}')
    with tempfile.TemporaryDirectory() as tmp:
        spec = Path(tmp) / 'slides.json'
        spec.write_text(json.dumps(SLIDES, ensure_ascii=False), encoding='utf-8')
        env = {**os.environ, 'DECK_SPEC': str(spec), 'DECK_OUT': str(OUT)}
        result = subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-Command', SCRIPT],
                                capture_output=True, text=True, env=env, timeout=300)
    if result.returncode:
        sys.exit('PowerPoint step failed (is the deck open somewhere?):\n' + result.stderr)
    print(result.stdout.strip())
    print('wrote', OUT.relative_to(ROOT))


if __name__ == '__main__':
    main()
