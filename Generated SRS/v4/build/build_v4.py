"""Builds the simple SRS (content.py in this folder) into Generated SRS/v4/ with the team's builder.

    python "Generated SRS\\v4\\build\\build_v4.py"
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parents[1] / 'build'))
import build as B  # `import content` inside it finds this folder's content.py first
import extra  # noqa: F401  adds the implementation section and the quality report to B.C

B.PNG_DIR = B.ROOT / 'Generated Diagrams' / 'v4' / 'png'
B.DOCX = HERE.parent / 'HMSP_SRS_v4.docx'
B.PDF = B.DOCX.with_suffix('.pdf')

# a tool report (.html) is shown as the screenshot kept next to it; app screenshots are listed in extra.py
shots = iter(extra.APP_IMAGES)
B.build_docx([next(shots) if source.endswith('README.md')
              else (B.ROOT / source).with_suffix('.png') if source.endswith('.html') else B.render(B.ROOT / source, *tab)
              for _, source, *tab in B.C.DIAGRAMS])
B.finish_with_word()
