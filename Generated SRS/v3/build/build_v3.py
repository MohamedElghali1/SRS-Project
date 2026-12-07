"""Builds the team's SRS plus the additions in extra.py into Generated SRS/v3/. The team's files are only read.

    python "Generated SRS\\v3\\build\\build_v3.py"
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / 'build'))
import build as B   # the team's builder, which imports the team's content.py
import extra        # noqa: F401  changes B.C

B.DOCX = HERE.parent / 'HMSP_SRS_v3.docx'
B.PDF = B.DOCX.with_suffix('.pdf')


def picture(source, tab=0):
    path = B.ROOT / source
    if path.suffix == '.html':          # screenshot of a tool report, kept next to it
        return path.with_suffix('.png')
    out = path.parent / 'png' / (path.stem + (f'_p{tab + 1}' if tab else '') + '.png')
    if not out.exists():
        B.PNG_DIR = out.parent
        B.render(path, tab)
    return out


B.build_docx([picture(source, *tab) for _, source, *tab in B.C.DIAGRAMS])
B.finish_with_word()
