"""Validate the active curriculum only; do not execute exercises or historical copies."""
from pathlib import Path
import json
import re
from urllib.parse import unquote
import nbformat
import yaml

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / 'book'

def toc_files(node):
    if isinstance(node, dict):
        for key, value in node.items():
            if key in ('root', 'file'):
                yield value
            else:
                yield from toc_files(value)
    elif isinstance(node, list):
        for value in node:
            yield from toc_files(value)

def sources():
    paths = []
    for entry in toc_files(yaml.safe_load((BOOK / '_toc.yml').read_text())):
        found = [BOOK / (entry + ext) for ext in ('.md', '.ipynb') if (BOOK / (entry + ext)).exists()]
        if len(found) != 1:
            raise ValueError(f'Expected one source for {entry}, got {found}')
        paths.append(found[0])
    if len(set(paths)) != len(paths):
        raise ValueError('Duplicate active TOC entries')
    return paths

def check():
    paths = sources()
    errors = []
    for path in paths:
        if path.suffix == '.ipynb':
            notebook = nbformat.read(path, as_version=4)
            nbformat.validate(notebook)
            text = '\n'.join(c.source for c in notebook.cells if c.cell_type == 'markdown')
            if notebook.metadata.kernelspec.name != 'ir':
                errors.append(f'{path}: expected R kernel')
            for cell in notebook.cells:
                if cell.cell_type == 'code' and re.search(r'^\s*install.packages\(', cell.source, re.M):
                    errors.append(f'{path}: installation inside executable lesson')
        else:
            text = path.read_text()
        targets = re.findall(r'\]\(([^\s)]+)', text) + re.findall(r'<img[^>]+src="([^"]+)"',text)
        for target in targets:
            if target.startswith(('http:', 'https:', '#', 'mailto:', 'data:')):
                continue
            resolved = path.parent / unquote(target.split('#')[0].split('?')[0])
            if not resolved.exists():
                errors.append(f'{path.relative_to(ROOT)}: missing local link {target}')
    if errors:
        raise ValueError('\n'.join(errors))
    print(f'PASS: {len(paths)} active sources; TOC, notebook schemas, kernels, and local links')
    return paths

if __name__ == '__main__':
    check()
