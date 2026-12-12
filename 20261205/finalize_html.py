"""Inline local walkthroughs after a fresh Marp HTML export.

Build: node <installed-marp-cli> 20261205.md --html -o 20261205.html
Then: python finalize_html.py --katex-fonts <installed-katex/dist/fonts>
"""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import html
import json
import re
import argparse
import base64

ROOT = Path(__file__).resolve().parent


def finalize(fonts):
    target = ROOT / '20261205.html'
    source = target.read_text(encoding='utf-8')
    count = 0

    def embed(match):
        nonlocal count
        tag = match[0]
        attr = re.search(r'\bsrc="([^"]+)"', tag)
        if not attr:
            return tag
        url = urlsplit(html.unescape(attr[1]))
        if url.scheme or url.netloc:
            return tag
        asset = (ROOT / unquote(url.path)).resolve()
        if not asset.is_relative_to(ROOT):
            raise ValueError('Walkthrough is outside the lesson folder')
        doc = asset.read_text(encoding='utf-8')
        if url.fragment:
            # srcdoc has no source URL hash; set the shared viewer's fallback.
            old = "const initialProblem = new URLSearchParams(location.search).get('problem');"
            if old not in doc:
                raise ValueError(f'Cannot preserve scenario in {url.path}')
            doc = doc.replace(old, 'const initialProblem = ' + json.dumps(url.fragment) + ';')
        count += 1
        return tag[:attr.start()] + 'srcdoc="' + html.escape(doc, quote=True) + '"' + tag[attr.end():]

    source = re.sub(r'<iframe\b[^>]*>', embed, source)
    if count == 0:
        raise ValueError('No local iframes found; export fresh HTML with Marp first')
    def font(match):
        name = match[1]
        if fonts is None:
            raise ValueError('Supply --katex-fonts <installed katex/dist/fonts> for offline math')
        asset = fonts / name
        mime = {'.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf'}[asset.suffix]
        return 'data:' + mime + ';base64,' + base64.b64encode(asset.read_bytes()).decode('ascii')
    source = re.sub(r'https://cdn\.jsdelivr\.net/npm/katex@[^/]+/dist/fonts/([A-Za-z0-9_.-]+)', font, source)
    target.write_text(source, encoding='utf-8')
    print(f'Embedded {count} walkthroughs and KaTeX fonts for offline use.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--katex-fonts', type=Path)
    finalize(parser.parse_args().katex_fonts)
