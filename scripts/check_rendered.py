"""Check local navigation, downloads, and images in a rendered book."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
import argparse
import json
import re
from bs4 import BeautifulSoup

parser=argparse.ArgumentParser()
parser.add_argument('html',type=Path)
parser.add_argument('--source-root', type=Path, help='Require downloads and rendered notebook code to match these authored sources')
args=parser.parse_args()
root=args.html.resolve()
failures=[]
count=0
for page in root.rglob('*.html'):
    if '_static' in page.parts:
        continue
    soup=BeautifulSoup(page.read_text(), 'html.parser')
    count+=1
    for tag in soup.select('a[href], img[src], link[href], script[src]'):
        value=tag.get('href',tag.get('src',''))
        url=urlsplit(value)
        if url.scheme or url.netloc or not url.path:
            continue
        target=(page.parent/unquote(url.path)).resolve()
        if not target.exists():
            failures.append(f'{page.relative_to(root)} -> {value}')
if args.source_root:
    source_root = args.source_root.resolve()
    checked = 0
    normalize = lambda value: re.sub(r'\s+', '', value)
    for downloaded in (root / '_sources').rglob('*'):
        if downloaded.suffix not in ('.md', '.ipynb'):
            continue
        relative = downloaded.relative_to(root / '_sources')
        authored = source_root / relative
        if not authored.is_file():
            failures.append(f'Unexpected downloaded source: {relative}')
            continue
        if downloaded.suffix == '.md':
            if downloaded.read_text() != authored.read_text():
                failures.append(f'Stale Markdown download: {relative}')
        else:
            original = json.loads(authored.read_text())
            copy = json.loads(downloaded.read_text())
            cells = lambda notebook: [(c['cell_type'], ''.join(c['source'])) for c in notebook['cells']]
            if cells(original) != cells(copy):
                failures.append(f'Stale notebook download: {relative}')
            page = root / relative.with_suffix('.html')
            if not page.is_file():
                failures.append(f'Missing notebook HTML: {relative}')
                continue
            soup = BeautifulSoup(page.read_text(), 'html.parser')
            rendered_code = normalize(' '.join(e.get_text() for e in soup.select('.cell_input')))
            for cell in original['cells']:
                if cell['cell_type'] == 'code' and normalize(''.join(cell['source'])) not in rendered_code:
                    failures.append(f'Stale rendered notebook code: {relative}')
                    break
        checked += 1
    if checked == 0:
        failures.append('No downloadable sources found for freshness verification')
    if not failures:
        print(f'PASS: {checked} downloaded sources and rendered notebook code match authored sources')
if failures:
    raise SystemExit('\n'.join(sorted(set(failures))))
print(f'PASS: {count} HTML pages; local navigation, image, script, stylesheet, and download targets exist')
