"""Build the SRS: render the diagrams, write the .docx, let Word fill the contents page and export the PDF.

Needs only Python, Microsoft Edge, Microsoft Word and (for changed diagrams) internet.
"""
import html
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape

sys.dont_write_bytecode = True  # keep __pycache__ out of the project folder
import content as C

BUILD = Path(__file__).resolve().parent
ROOT = BUILD.parent.parent.parent
PNG_DIR = ROOT / 'Generated Diagrams' / 'v2' / 'png'
DOCX = BUILD.parent / 'HMSP_SRS_v2.docx'
PDF = DOCX.with_suffix('.pdf')

# ---------------------------------------------------------------- diagrams -> png
EDGE_PATHS = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
              r'C:\Program Files\Microsoft\Edge\Application\msedge.exe']

PAGE = '''<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{{margin:0;padding:0;background:#fff;overflow:hidden}}</style></head><body>
<div id="g" class="mxgraph" style="width:3900px" data-mxgraph="{data}"></div>
<script src="https://viewer.diagrams.net/js/viewer-static.min.js"></script>
<script>setTimeout(function(){{var s=document.querySelector('#g svg');if(!s){{document.title='NOSVG';return;}}
var b=s.getBoundingClientRect(),w=0,h=0;s.querySelectorAll('path,rect,ellipse,text,foreignObject div div div').forEach(function(e){{var r=e.getBoundingClientRect();if(r.width&&r.width<3500){{w=Math.max(w,r.right-b.left);h=Math.max(h,r.bottom-b.top);}}}});document.title='SIZE:'+Math.ceil(w+b.left+12)+'x'+Math.ceil(h+b.top+12);}},4000);</script></body></html>'''


def render(drawio):
    """PNG (2x) of a .drawio file, using draw.io's own viewer. Skipped when the PNG is already newer."""
    out = PNG_DIR / (drawio.stem + '.png')
    if out.exists() and out.stat().st_mtime > drawio.stat().st_mtime:
        return out
    edge = next((p for p in EDGE_PATHS if os.path.exists(p)), None)
    if not edge:
        sys.exit('Microsoft Edge not found.')
    data = html.escape(json.dumps({'xml': drawio.read_text(encoding='utf-8'), 'nav': False, 'resize': True, 'zoom': 1,
                                   'border': 12, 'toolbar': None, 'highlight': 'none', 'lightbox': False,
                                   'check-visible-state': False}), quote=True)
    tmp = Path(tempfile.mkdtemp())
    try:
        page = tmp / 'page.html'
        page.write_text(PAGE.format(data=data), encoding='utf-8')
        base = [edge, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--user-data-dir={tmp / "profile"}',
                '--virtual-time-budget=20000']
        dom = subprocess.run(base + ['--window-size=4000,4000', '--dump-dom', page.as_uri()],
                             capture_output=True, timeout=120).stdout.decode('utf-8', 'replace')
        size = re.search(r'<title>SIZE:(\d+)x(\d+)</title>', dom)
        if not size:
            sys.exit(f'Could not render {drawio.name}. Is the internet connection working?')
        w, h = int(size[1]) + 4, int(size[2]) + 4
        out.parent.mkdir(exist_ok=True)
        out.unlink(missing_ok=True)
        subprocess.run(base + [f'--window-size={w},{h}', '--force-device-scale-factor=2', f'--screenshot={out}',
                               page.as_uri()], capture_output=True, timeout=120)
        if not out.exists():
            sys.exit(f'Edge produced no picture for {drawio.name}.')
        print(f'rendered {drawio.name} ({w}x{h})')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return out


# ---------------------------------------------------------------- docx writer
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"')
REL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
XML = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
PAGE_W, PAGE_H, MARGIN = 11906, 16838, 1134  # A4 in twips
SECT = '<!--sect-->'


class Docx:
    def __init__(self):
        self.body, self.rels, self.media = [], [], {}
        self.orient, self.sections, self.pending_break, self.pictures = 'portrait', 0, False, 0

    @property
    def width(self):
        return (PAGE_W if self.orient == 'portrait' else PAGE_H) - 2 * MARGIN

    @property
    def height(self):
        return (PAGE_H if self.orient == 'portrait' else PAGE_W) - 2 * MARGIN

    def rel(self, kind, target, external=False):
        rid = f'rId{len(self.rels) + 10}'
        mode = ' TargetMode="External"' if external else ''
        self.rels.append(f'<Relationship Id="{rid}" Type="{REL}{kind}" Target="{escape(target)}"{mode}/>')
        return rid

    @staticmethod
    def run(text, bold=False, size=None, style=None):
        props = (f'<w:rStyle w:val="{style}"/>' if style else '') + ('<w:b/>' if bold else '') + \
                (f'<w:sz w:val="{size}"/><w:szCs w:val="{size}"/>' if size else '')
        return f'<w:r><w:rPr>{props}</w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r>'

    def rich(self, text, **kw):
        return ''.join(self.run(part, **{**kw, 'bold': kw.get('bold') or i % 2 == 1})
                       for i, part in enumerate(text.split('**')) if part)

    def para(self, runs, style='Normal', jc=None, keep=False, before=None, after=None):
        spacing = ''
        if before is not None or after is not None:
            spacing = '<w:spacing' + (f' w:before="{before}"' if before is not None else '') + \
                      (f' w:after="{after}"' if after is not None else '') + '/>'
        brk, self.pending_break = self.pending_break, False
        self.body.append(f'<w:p><w:pPr><w:pStyle w:val="{style}"/>{"<w:keepNext/>" if keep else ""}'
                         f'{"<w:pageBreakBefore/>" if brk else ""}{spacing}'
                         f'{f"<w:jc w:val={chr(34)}{jc}{chr(34)}/>" if jc else ""}{SECT}</w:pPr>{runs}</w:p>')

    def cell(self, text, width, style, shade=False, bold=False, jc=None):
        fill = '<w:shd w:val="clear" w:color="auto" w:fill="E7E6E6"/>' if shade else ''
        align = f'<w:jc w:val="{jc}"/>' if jc else ''
        return (f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/>{fill}<w:vAlign w:val="center"/></w:tcPr>'
                f'<w:p><w:pPr><w:pStyle w:val="{style}"/>{align}</w:pPr>{self.rich(text, bold=bold)}</w:p></w:tc>')

    def grid(self, widths, rows, margin=80):
        edges = ''.join(f'<w:{e} w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
                        for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
        self.body.append(
            f'<w:tbl><w:tblPr><w:tblW w:w="{sum(widths)}" w:type="dxa"/><w:jc w:val="center"/>'
            f'<w:tblBorders>{edges}</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar>'
            f'<w:left w:w="{margin}" w:type="dxa"/><w:right w:w="{margin}" w:type="dxa"/></w:tblCellMar></w:tblPr>'
            '<w:tblGrid>' + ''.join(f'<w:gridCol w:w="{w}"/>' for w in widths) + '</w:tblGrid>' + ''.join(rows) + '</w:tbl>')

    def table(self, header, rows, weights, style='TableText'):
        widths = [int(self.width * w / sum(weights)) for w in weights]
        head = '<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>' + \
               ''.join(self.cell(t, w, style, shade=True, bold=True) for t, w in zip(header, widths)) + '</w:tr>'
        body = ['<w:tr><w:trPr><w:cantSplit/></w:trPr>' +
                ''.join(self.cell(t, w, style) for t, w in zip(row, widths)) + '</w:tr>' for row in rows]
        self.grid(widths, [head] + body)
        self.para('', 'Gap')

    def matrix(self, n, pairs):
        w = self.width // (n + 1)
        widths = [w] * (n + 1)

        def row(cells):
            return '<w:tr><w:trPr><w:cantSplit/></w:trPr>' + ''.join(cells) + '</w:tr>'

        def box(text, **kw):
            return self.cell(text, w, 'Matrix', jc='center', **kw)

        rows = [row([box('', shade=True)] + [box(str(i), shade=True, bold=True) for i in range(1, n + 1)])]
        for i in range(1, n + 1):
            cells = [box(str(i), shade=True, bold=True)]
            for j in range(1, n + 1):
                value = '—' if i == j else pairs.get((i, j), pairs.get((j, i), '0'))
                cells.append(box(value, bold=value != '0'))
            rows.append(row(cells))
        self.grid(widths, rows, margin=10)
        self.para('', 'Gap')

    def picture(self, path, max_w, max_h, link=None, alt=''):
        """Inline picture fitted into max_w x max_h EMU, never enlarged beyond 115%."""
        data = path.read_bytes()
        px_w, px_h = struct.unpack('>II', data[16:24])
        nat_w, nat_h = px_w / 2 * 9525, px_h / 2 * 9525  # PNGs are rendered at 2x
        scale = min(max_w / nat_w, max_h / nat_h, 1.15)
        cx, cy = int(nat_w * scale), int(nat_h * scale)
        if path.name not in self.media:
            self.media[path.name] = (data, self.rel('image', 'media/' + path.name))
        rid = self.media[path.name][1]
        self.pictures += 1
        i = self.pictures
        click = f'<a:hlinkClick r:id="{self.rel("hyperlink", link, True)}"/>' if link else ''
        return (f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
                f'<wp:docPr id="{i}" name="Picture {i}" descr="{escape(alt)}">{click}</wp:docPr>'
                '<wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
                '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
                f'<pic:pic><pic:nvPicPr><pic:cNvPr id="{i}" name="{path.name}"/><pic:cNvPicPr/></pic:nvPicPr>'
                f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
                f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
                '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic>'
                '</wp:inline></w:drawing></w:r>')

    def sect_pr(self, header, footer, empty_header, empty_footer):
        w, h = (PAGE_W, PAGE_H) if self.orient == 'portrait' else (PAGE_H, PAGE_W)
        first = self.sections == 0
        refs = f'<w:headerReference w:type="default" r:id="{header}"/><w:footerReference w:type="default" r:id="{footer}"/>'
        if first:
            refs += (f'<w:headerReference w:type="first" r:id="{empty_header}"/>'
                     f'<w:footerReference w:type="first" r:id="{empty_footer}"/>')
        self.sections += 1
        landscape = ' w:orient="landscape"' if self.orient == 'landscape' else ''
        return (f'<w:sectPr>{refs}<w:pgSz w:w="{w}" w:h="{h}"{landscape}/>'
                f'<w:pgMar w:top="{MARGIN}" w:right="{MARGIN}" w:bottom="{MARGIN}" w:left="{MARGIN}" '
                'w:header="567" w:footer="567" w:gutter="0"/>' + ('<w:titlePg/>' if first else '') + '</w:sectPr>')


def style(sid, name, size, bold=False, para='', outline=None, based='Normal'):
    level = f'<w:outlineLvl w:val="{outline}"/>' if outline is not None else ''
    return (f'<w:style w:type="paragraph" w:styleId="{sid}"><w:name w:val="{name}"/><w:basedOn w:val="{based}"/>'
            f'<w:next w:val="Normal"/><w:qFormat/><w:pPr>{para}{level}</w:pPr>'
            f'<w:rPr>{"<w:b/><w:bCs/>" if bold else ""}<w:sz w:val="{size}"/><w:szCs w:val="{size}"/></w:rPr></w:style>')


def styles_xml():
    def sp(before, after, keep=True, line=240):
        return ('<w:keepNext/>' if keep else '') + \
            f'<w:spacing w:before="{before}" w:after="{after}" w:line="{line}" w:lineRule="auto"/>'

    tabs = f'<w:tabs><w:tab w:val="right" w:pos="{PAGE_W - 2 * MARGIN}"/></w:tabs>'
    styles = [
        '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>',
        style('Heading1', 'heading 1', 32, True, sp(120, 200), 0),
        style('Heading2', 'heading 2', 28, True, sp(120, 140), 1),
        style('Heading3', 'heading 3', 26, True, sp(160, 120), 2),
        style('Title2', 'Front Title', 32, True, sp(480, 160)),
        style('Sub', 'Section Subtitle', 26, True, sp(280, 120)),
        style('Caption', 'caption', 20, False, sp(60, 100) + '<w:jc w:val="center"/>'),
        style('Figure', 'Figure', 22, False, sp(0, 0) + '<w:jc w:val="center"/>'),
        style('TableText', 'Table Text', 19, False, sp(30, 30, False)),
        style('TableSmall', 'Table Small', 17, False, sp(0, 0, False)),
        style('Matrix', 'Matrix Cell', 14, False, sp(30, 30, False)),
        style('Gap', 'Table Gap', 12, False, sp(0, 0, False)),
        style('Cover', 'Cover Line', 23, False, sp(0, 140, False) + '<w:jc w:val="center"/>'),
        style('HeaderLine', 'header', 18, False, sp(0, 0, False) + '<w:jc w:val="center"/>'),
        style('Listing', 'List Entry', 19, False, sp(0, 20, False)),
        style('TOC1', 'toc 1', 22, False, tabs + sp(0, 80, False)),
        style('TOC2', 'toc 2', 22, False, tabs + sp(0, 80, False)),
        '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/>'
        '<w:rPr><w:color w:val="0563C1"/><w:u w:val="single"/></w:rPr></w:style>',
    ]
    return (f'{XML}<w:styles {NS}><w:docDefaults><w:rPrDefault><w:rPr>'
            '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman"/>'
            '<w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="en-US"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr>'
            '<w:spacing w:after="120" w:line="259" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
            + ''.join(styles) + '</w:styles>')


def build_docx(pngs):
    d = Docx()
    parts = {}
    page_field = ('<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
                  '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>')

    def part(name, tag, kind, runs):
        parts[name] = (f'{XML}<w:{tag} {NS}><w:p><w:pPr><w:pStyle w:val="HeaderLine"/></w:pPr>{runs}</w:p></w:{tag}>', kind)
        return d.rel(kind, name)

    refs = (part('header1.xml', 'hdr', 'header', d.run(C.HEADER)), part('footer1.xml', 'ftr', 'footer', page_field),
            part('header2.xml', 'hdr', 'header', ''), part('footer2.xml', 'ftr', 'footer', ''))

    for block in C.DOC:
        kind, args = block[0], block[1:]
        if kind == 'cover':
            for i, line in enumerate(C.ACADEMY):
                d.para(d.run(line, bold=i == 0), 'Cover', before=1700 if i == 0 else None)
            for i, line in enumerate(C.TITLE):
                d.para(d.run(line, bold=True, size=56), 'Cover', before=900 if i == 0 else 0, after=0)
            d.para(d.run('Software Requirements Specification', bold=True), 'Cover', before=200)
            d.para(d.run('Final Project Documentation'), 'Cover')
            for i, line in enumerate(C.TEAM):
                d.para(d.run(line), 'Cover', before=800 if i == 0 else None)
            d.para(d.run('Supervised By:'), 'Cover', before=500, after=0)
            d.para(d.run(C.SUPERVISOR), 'Cover')
            d.para(d.picture(BUILD / 'aast_logo.png', 1700000, 1700000, alt='AASTMT logo'), 'Cover', before=500)
        elif kind == 'break':
            d.pending_break = True
        elif kind in ('title', 'h1', 'h2', 'h3', 'sub'):
            name = {'title': 'Title2', 'h1': 'Heading1', 'h2': 'Heading2', 'h3': 'Heading3', 'sub': 'Sub'}[kind]
            d.para(d.run(args[0]), name)
        elif kind == 'p':
            d.para(d.rich(args[0]))
        elif kind == 'caption':
            d.para(d.run(args[0]), 'Caption')
        elif kind == 'toc':
            d.para('<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
                   '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-2" \\h \\z \\u </w:instrText></w:r>'
                   '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
                   '<w:r><w:t>Right-click here and choose Update Field.</w:t></w:r>'
                   '<w:r><w:fldChar w:fldCharType="end"/></w:r>', 'TOC1')
        elif kind == 'table':
            d.table(*args)
        elif kind == 'matrix':
            d.matrix(*args)
        elif kind == 'figure':
            index, caption = args[0], args[1]
            reserve = args[2] if len(args) > 2 else 1.15  # inches taken by headings and caption
            _, source = C.DIAGRAMS[index]
            d.para(d.picture(pngs[index], d.width * 635, int(d.height * 635 - reserve * 914400),
                             C.REPO + quote(source), caption), 'Figure', keep=True)
            d.para(d.run(caption), 'Caption')
        elif kind == 'listing':
            d.para(d.run(args[0]), 'Listing')
        elif kind == 'image':
            source, caption, inches = args
            d.para(d.picture(ROOT / source, d.width * 635, int(inches * 914400), alt=caption), 'Figure', keep=True)
            d.para(d.run(caption), 'Caption')
        elif kind == 'links':
            for text, source in C.DIAGRAMS + C.OTHER_LINKS:
                rid = d.rel('hyperlink', C.REPO + quote(source), True)
                d.para(f'<w:hyperlink r:id="{rid}">{d.run(text, style="Hyperlink")}</w:hyperlink>', after=40)
        elif kind == 'section':
            if not d.body[-1].startswith('<w:p>'):
                d.para('', 'Gap')
            d.body[-1] = d.body[-1].replace(SECT, d.sect_pr(*refs))
            d.orient = args[0]
        else:
            raise ValueError(kind)

    body = ''.join(d.body).replace(SECT, '') + d.sect_pr(*refs)
    document = f'{XML}<w:document {NS}><w:body>{body}</w:body></w:document>'

    rels = d.rels + [f'<Relationship Id="rId1" Type="{REL}styles" Target="styles.xml"/>',
                     f'<Relationship Id="rId2" Type="{REL}settings" Target="settings.xml"/>']
    wml = 'application/vnd.openxmlformats-officedocument.wordprocessingml.'
    overrides = {'/word/document.xml': wml + 'document.main+xml', '/word/styles.xml': wml + 'styles+xml',
                 '/word/settings.xml': wml + 'settings+xml',
                 '/docProps/core.xml': 'application/vnd.openxmlformats-package.core-properties+xml'}
    overrides.update({f'/word/{name}': f'{wml}{kind}+xml' for name, (_, kind) in parts.items()})
    types = (f'{XML}<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
             '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
             '<Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/>'
             + ''.join(f'<Override PartName="{p}" ContentType="{t}"/>' for p, t in overrides.items()) + '</Types>')
    package = f'{XML}<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    core = (f'{XML}<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>Home Maintenance Service Platform - SRS</dc:title>'
            f'<dc:creator>{escape(C.AUTHORS)}</dc:creator></cp:coreProperties>')
    settings = (f'{XML}<w:settings {NS}><w:compat><w:compatSetting w:name="compatibilityMode" '
                'w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>')

    with zipfile.ZipFile(DOCX, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', types)
        z.writestr('_rels/.rels', package + f'<Relationship Id="rId1" Type="{REL}officeDocument" Target="word/document.xml"/>'
                   '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" '
                   'Target="docProps/core.xml"/></Relationships>')
        z.writestr('docProps/core.xml', core)
        z.writestr('word/document.xml', document)
        z.writestr('word/styles.xml', styles_xml())
        z.writestr('word/settings.xml', settings)
        z.writestr('word/_rels/document.xml.rels', package + ''.join(rels) + '</Relationships>')
        for name, (xml, _) in parts.items():
            z.writestr('word/' + name, xml)
        for name, (data, _) in d.media.items():
            z.writestr('word/media/' + name, data)
    print('wrote', DOCX.relative_to(ROOT))


# Only single quotes inside: the script travels as one command-line argument.
WORD_SCRIPT = r'''
$ErrorActionPreference = 'Stop'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $doc = $word.Documents.Open($env:SRS_DOCX)
    $toc = $doc.TablesOfContents.Item(1)
    $toc.Update()
    foreach ($p in $toc.Range.Paragraphs) {
        $r = $p.Range.Duplicate
        if ($r.Text -match '^\s*(\d+(\.\d+)+)') {
            if ($r.Find.Execute($Matches[1])) { $r.Font.Bold = 1 }
        } else { $r.Font.Bold = 1 }
    }
    $doc.Save()
    $doc.ExportAsFixedFormat($env:SRS_PDF, 17)
    Write-Output ('pages: ' + $doc.ComputeStatistics(2))
    $doc.Close($false)
} finally { $word.Quit() }
'''


def finish_with_word():
    env = {**os.environ, 'SRS_DOCX': str(DOCX), 'SRS_PDF': str(PDF)}
    result = subprocess.run(['powershell', '-NoProfile', '-NonInteractive', '-Command', WORD_SCRIPT],
                            capture_output=True, text=True, env=env, timeout=300)
    if result.returncode:
        sys.exit('Word step failed (is the document open somewhere?):\n' + result.stderr)
    print(result.stdout.strip())
    print('wrote', PDF.relative_to(ROOT))


if __name__ == '__main__':
    build_docx([render(ROOT / source) for _, source in C.DIAGRAMS])
    finish_with_word()
