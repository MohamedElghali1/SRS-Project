"""Builds HMSP_Presentation_v4.pptx from the v4 SRS with PowerPoint itself, in the order the lecturer gave:
requirements, solution, matrix, requirements, matrix, diagrams only, method of implementation and video,
smell detection analysis, conclusion.

    python "Generated Presentation\\v4\\build_deck_v4.py"     (record_demo.py makes the video first)
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'Generated SRS' / 'v4' / 'build'))
import content as C   # the SRS text
import extra          # wording fixes and tool verdicts

OUT = HERE / 'HMSP_Presentation_v4.pptx'


def matrix(size, pairs, name):
    """the interaction matrix as a picture: a 30 x 30 PowerPoint table is unreadable and very slow to build"""
    cell, font = 56, ImageFont.truetype('arial.ttf', 22)
    bold = ImageFont.truetype('arialbd.ttf', 18)
    image = Image.new('RGB', (cell * (size + 1) + 1, cell * (size + 1) + 1), 'white')
    draw = ImageDraw.Draw(image)
    for row in range(size + 1):
        for column in range(size + 1):
            value = pairs.get((row, column)) or pairs.get((column, row))
            if not row or not column:
                text, fill, ink = (str(row or column) if row or column else 'FR'), '#1F4E79', 'white'
            elif row == column:
                text, fill, ink = '—', '#D9D9D9', 'black'
            else:
                text = value or '0'
                fill = {'1': '#C00000', '1000': '#F4B183'}.get(value, 'white')
                ink = 'white' if value == '1' else 'black' if value else '#A6A6A6'
            x, y = column * cell, row * cell
            draw.rectangle([x, y, x + cell, y + cell], fill=fill, outline='#BFBFBF')
            draw.text((x + cell / 2, y + cell / 2), text, fill=ink, font=bold if value else font, anchor='mm')
    image.save(name)
    return str(name)


def bullets(title, *points, size=24):
    return {'title': title, 'columns': [list(points)], 'size': size}


def columns(title, items, count, size):
    step = -(-len(items) // count)
    return {'title': title, 'columns': [items[i:i + step] for i in range(0, len(items), step)], 'size': size}


def halves(picture, tmp):
    """cuts a tall diagram at the emptiest row near its middle, so no box or message is sliced"""
    image = Image.open(picture).convert('RGB')
    width, height = image.size
    dark = image.convert('L').point(lambda v: 255 if v < 200 else 0)
    rows = {y: dark.crop((0, y - 4, width, y + 4)).histogram()[255]
            for y in range(int(height * .4), int(height * .6))}
    cut = min(rows, key=lambda y: (rows[y], abs(y - height / 2)))
    names = [str(tmp / f'{picture.stem}_{i}.png') for i in (0, 1)]
    image.crop((0, 0, width, cut)).save(names[0])
    image.crop((0, cut, width, height)).save(names[1])
    return names


def diagram(index, tmp):
    _, source, *tab = C.DIAGRAMS[index]
    path = ROOT / source
    picture = path.parent / 'png' / (path.stem + (f'_p{tab[0] + 1}' if tab else '') + '.png')
    width, height = Image.open(picture).size
    title = C.FIGURES[index][0].replace(' - ', ': ')
    if height > 1.5 * width:
        return {'title': title, 'halves': halves(picture, tmp)}
    return {'title': title, 'picture': str(picture)}


def build_slides(tmp):
    arta, vale = extra.count('arta', 'baseline'), extra.count('vale', 'baseline')
    final = [f'FR-{i:02d}  {name}' for i, (name, _, _) in enumerate(C.REVISED, 1)]
    return [
        {'title': ' '.join(C.TITLE), 'cover': ['Software Requirements Specification', *C.TEAM,
                                               'Supervised by ' + C.SUPERVISOR],
         'logo': str(ROOT / 'Generated SRS' / 'build' / 'aast_logo.png')},

        # requirements, solution, matrix
        columns(f'Functional requirements ({C.N0})',
                [f'FR-{i:02d}  {r[0]}' for i, r in enumerate(C.ORIGINAL, 1)], 3, 18),
        bullets(f'Non-functional requirements ({len(C.NFR)})',
                *[f'{name}: {text.removeprefix("The system shall ").rstrip(".")}'
                  for name, text in ((n, extra.FIXES.get(f'NFR-{i:02d}', t)) for i, (n, t) in enumerate(C.NFR, 1))],
                size=20),
        bullets('Solution: 3 conflicts',
                'FR-07 / FR-08: send to all technicians or only matching ones → keep matching, remove FR-07',
                'FR-16 / FR-17: cancel at any time or not after On the Way → keep the limit, remove FR-16',
                'FR-18 / FR-19: pay before or after the work → pay after completion, remove FR-18'),
        bullets('Solution: 6 overlaps',
                'FR-05 / FR-06: the photo is an optional part of the request → merged',
                'FR-09 / FR-10: “price” and “quotation” are one thing → one term, quotation',
                'FR-10 / FR-11: viewing and comparing quotations → merged',
                'FR-13 / FR-14: “finished” and “Completed” → merged',
                'FR-19 / FR-20: when to pay and how to pay → merged',
                'FR-21 / FR-22: rating and review → merged', size=22),
        {'title': 'Interaction matrix with conflicts and overlaps',
         'picture': matrix(C.N0, C.PAIRS, tmp / 'before.png'),
         'side': ['1 = conflict (red)', '1000 = overlap (orange)', '0 = independent', '3 conflicts', '6 overlaps']},

        # requirements, matrix
        columns(f'New functional requirements ({C.N1})', final, 2, 18),
        {'title': 'Interaction matrix after the solution', 'picture': matrix(C.N1, {}, tmp / 'after.png'),
         'side': ['231 pairs reviewed', 'No conflict left', 'No overlap left']},

        # diagrams only
        *[diagram(i, tmp) for i in range(len(C.FIGURES))],

        # method of implementation and video
        bullets('Method of implementation',
                'Language: Python, with HTML and CSS pages (no JavaScript framework)',
                'Framework: Django',
                'Database: SQLite, filled with demonstration data',
                'Payment Gateway and Leak Sensor Device: simulated',
                'Hosting: prepared for Vercel',
                'Tools: Git and GitHub, draw.io',
                'Automated tests for the main flows'),
        {'title': 'Demo video', 'video': str(HERE / 'demo.mp4'), 'poster': str(HERE / 'demo_poster.png')},

        # smell detection analysis
        bullets('Smell detection: tools and method',
                'ARTA: a smell detector made for requirements',
                'Vale with write-good rules: a writing checker, as a second opinion',
                'Run on the original list, the revised list and again after the fixes',
                'Every finding judged: True Positive, Partially Accurate or False Positive',
                'Manual review for what the tools miss'),
        {'title': 'Smell detection: results', 'rows': [
            ['Tool', 'List', 'Findings', 'True Positive', 'Partially Accurate', 'False Positive'],
            *[[extra.TOOLS[t], label, *map(str, extra.count(t, run))] for t in extra.TOOLS for run, label in sorted(extra.RUNS, key=lambda r: ['original', 'baseline', 'corrected'].index(r[0]))],
        ], 'widths': [1.3, 2, 1.4, 1.7, 2, 1.7]},
        bullets('Smell detection: examples',
                'True positive (ARTA, FR-09): “which creates a booking” was ambiguous → rewritten',
                'False positive (ARTA): “On the Way” flagged as vague, but it is a status name',
                'False positive (ARTA): “back” in “back up the database”',
                'False positive (Vale): “shall” flagged as too wordy'),
        bullets('Smell detection: missed by both tools, fixed by hand',
                'FR-01: two accounts could use one email address',
                'FR-10: which technician, and in what order of statuses',
                'FR-13: what amount is paid',
                'FR-15: which booking changes send a notification',
                'FR-17: technicians never chose a service category',
                'FR-20: what suspending an account does',
                'FR-22: the leak request had no address or date',
                'NFR-01: page time had no load condition', size=22),
        bullets('Smell detection: consistency and verdict',
                'Requirements, diagrams and the app were checked against each other',
                'Fixed: missing notifications, technician category, suspended attribute, sign-up email',
                f'ARTA: {arta[1]} of {arta[0]} findings on the revised list was correct',
                f'Vale: {vale[1]} of {vale[0]} findings was correct',
                'The tools are a first filter; they do not replace review by people'),

        bullets('Conclusion',
                f'{C.N0} requirements reduced to {C.N1}, plus {len(C.NFR)} non-functional requirements',
                '3 conflicts removed and 6 overlaps solved',
                'Diagrams show behaviour, structure, data and context',
                f'A working Django app demonstrates the {C.N1} functional requirements',
                'Each member wrote 10 of the original requirements',
                'Open points: unaccepted quotations (FR-09) and splitting NFR-04'),
    ]


# PowerShell drives PowerPoint. Only single quotes inside: the script travels as one command-line argument.
SCRIPT = r'''
$ErrorActionPreference = 'Stop'
$slides = Get-Content -Raw -Encoding UTF8 $env:DECK_SPEC | ConvertFrom-Json
$blue = 31 + 78 * 256 + 121 * 65536
$app = New-Object -ComObject PowerPoint.Application
function Add-Bullets($slide, $points, $left, $width, $size) {
    $box = $slide.Shapes.AddTextbox(1, $left, 106, $width, 400)
    $box.TextFrame.WordWrap = -1
    $range = $box.TextFrame.TextRange
    $range.Text = ($points -join [char]13)
    $range.Font.Size = $size
    $range.ParagraphFormat.Bullet.Visible = -1
    $range.ParagraphFormat.Bullet.Type = 1
    $range.ParagraphFormat.Bullet.Character = 8226
    $range.ParagraphFormat.SpaceAfter = [single]($size / 3)
    $box.TextFrame.Ruler.Levels.Item(1).FirstMargin = 0
    $box.TextFrame.Ruler.Levels.Item(1).LeftMargin = 16
}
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
            $p = $slide.Shapes.AddPicture($s.logo, 0, -1, 0, 36)
            $p.LockAspectRatio = -1; $p.Height = 130; $p.Left = [single]((960 - $p.Width) / 2)
            continue
        }
        $slide = $deck.Slides.Add($n, 11)
        $title = $slide.Shapes.Item(1)
        $title.Left = 40; $title.Top = 18; $title.Width = 880; $title.Height = 60
        $title.TextFrame.TextRange.Text = $s.title
        $title.TextFrame.TextRange.Font.Size = 28
        $title.TextFrame.TextRange.Font.Color.RGB = $blue
        $line = $slide.Shapes.AddLine(40, 82, 920, 82)
        $line.Line.ForeColor.RGB = $blue; $line.Line.Weight = 2
        if ($s.video) {
            $v = $slide.Shapes.AddMediaObject2($s.video, 0, -1, 96, 94, 768, 432)
            $v.MediaFormat.SetDisplayPictureFromFile($s.poster)
        } elseif ($s.halves) {
            # top half on the left, bottom half on the right, at the same scale
            $parts = foreach ($file in $s.halves) { $slide.Shapes.AddPicture($file, 0, -1, 0, 90) }
            $scale = 1.0
            foreach ($p in $parts) {
                $p.ScaleHeight(1, -1); $p.ScaleWidth(1, -1); $p.LockAspectRatio = -1
                $scale = [Math]::Min($scale, [Math]::Min(430 / $p.Width, 444 / $p.Height))
            }
            for ($i = 0; $i -lt 2; $i++) {
                $p = $parts[$i]
                $p.Width = [single]($p.Width * $scale)
                $p.Left = [single](40 + 450 * $i + (430 - $p.Width) / 2)
                $p.Top = 90
            }
            $divider = $slide.Shapes.AddLine(480, 96, 480, 530)
            $divider.Line.ForeColor.RGB = 12566463
        } elseif ($s.picture) {
            $width = 880
            if ($s.side) { $width = 640 }
            $p = $slide.Shapes.AddPicture($s.picture, 0, -1, 40, 90)
            $p.LockAspectRatio = -1
            $p.Width = $width
            if ($p.Height -gt 442) { $p.Height = 442 }
            $p.Left = [single](40 + ($width - $p.Width) / 2)
            if ($s.side) { Add-Bullets $slide $s.side 700 230 18 }
        } elseif ($s.rows) {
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
        } else {
            $width = [single](880 / $s.columns.Count)
            for ($i = 0; $i -lt $s.columns.Count; $i++) {
                Add-Bullets $slide $s.columns[$i] ([single](40 + $width * $i)) $width $s.size
            }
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
    with tempfile.TemporaryDirectory() as tmp:
        slides = build_slides(Path(tmp))
        wanted = [s[key] for s in slides for key in ('picture', 'video', 'poster') if key in s]
        wanted += [p for s in slides for p in s.get('halves', [])]
        missing = [p for p in wanted if not Path(p).exists()]
        if missing:
            sys.exit(f'Missing files (build the v4 SRS and run record_demo.py first): {missing}')
        spec = Path(tmp) / 'slides.json'
        spec.write_text(json.dumps(slides, ensure_ascii=False), encoding='utf-8')
        env = {**os.environ, 'DECK_SPEC': str(spec), 'DECK_OUT': str(OUT)}
        result = subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-Command', SCRIPT],
                                capture_output=True, text=True, env=env, timeout=300)
    if result.returncode:
        sys.exit('PowerPoint step failed (is the deck open somewhere?):\n' + result.stderr)
    print(result.stdout.strip())
    print('wrote', OUT.relative_to(ROOT))


if __name__ == '__main__':
    main()
