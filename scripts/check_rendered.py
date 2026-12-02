"""Check local navigation, downloads, and images in a rendered review book."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
import argparse
from bs4 import BeautifulSoup

parser=argparse.ArgumentParser()
parser.add_argument('html',type=Path)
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
if failures:
    raise SystemExit('\n'.join(sorted(set(failures))))
print(f'PASS: {count} HTML pages; local navigation, image, script, stylesheet, and download targets exist')
