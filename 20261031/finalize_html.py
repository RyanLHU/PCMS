"""Embed local diagrams and upgrade marked illustrations in the Marp HTML export.

Keep animation HTML out of the editable Markdown, while retaining a standalone,
offline presentation. Run after exporting the Markdown with Marp CLI.
"""
from pathlib import Path
import base64
import re

ROOT = Path(__file__).resolve().parent

def finalize():
    path = ROOT / '20261031 Codeforces Round 1111.html'
    source = path.read_text()
    count = 0
    def image(match):
        nonlocal count
        tag = match.group(0)
        src = re.search(r'\bsrc="([^"]+)"', tag)
        if not src or not src[1].startswith('20261031-figures/'):
            return tag
        asset = ROOT / src[1]
        uri = 'data:image/svg+xml;base64,' + base64.b64encode(asset.read_bytes()).decode()
        tag = tag[:src.start(1)] + uri + tag[src.end(1):]
        marker = re.search(r'\balt="interactive-([a-z0-9]+)"', tag)
        if not marker:
            return tag
        key = marker[1]
        document = (ROOT / ('example-' + key + '.html')).read_bytes()
        encoded = base64.b64encode(document).decode()
        count += 1
        return ('<span class="live"><iframe title="互動例子 ' + key +
                '" loading="lazy" src="data:text/html;base64,' + encoded +
                '"></iframe></span><span class="print-only">' + tag + '</span>')
    source = re.sub(r'<img\b[^>]*>', image, source)
    if count != 6:
        raise RuntimeError(f'Expected 6 animation markers in fresh Marp HTML, got {count}; export with Marp first.')
    path.write_text(source)
    print('Embedded diagrams and 6 interactive examples into HTML; Markdown remains preview-friendly.')

if __name__ == '__main__':
    finalize()
