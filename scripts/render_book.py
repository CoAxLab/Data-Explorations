"""Build and validate a fresh site, then replace the canonical book/_build output."""
from pathlib import Path
import argparse
import re
from urllib.parse import quote
import yaml
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--work-dir', default='build/work')
args = parser.parse_args()
source = (ROOT / args.work_dir / 'book').resolve()
target = ROOT / 'book' / '_build'
if not (source / '_toc.yml').is_file():
    parser.error('Execute the notebooks first with make execute.')
(ROOT / 'build').mkdir(exist_ok=True)
# A fresh render prevents removed chapters and outdated downloads surviving a build.
# Keep the last successful canonical output intact until validation passes.
with tempfile.TemporaryDirectory(prefix='.render-', dir=ROOT / 'build') as staging:
    staging = Path(staging)
    subprocess.run([
        sys.executable, str(ROOT / 'scripts/build_book.py'), 'build',
        '--all', '--warningiserror', '--keep-going',
        '--path-output', str(staging), str(source),
    ], check=True, cwd=ROOT)
    rendered = staging / '_build'
    # Publish and launch the same notebook version; main may lag behind gh-pages.
    config = yaml.safe_load((source / '_config.yml').read_text())
    colab = config.get('launch_buttons', {}).get('colab_url')
    if colab:
        repository = config['repository']['url'].removeprefix('https://github.com/').rstrip('/')
        for notebook in (rendered / 'html/_sources').rglob('*.ipynb'):
            relative = notebook.relative_to(rendered / 'html/_sources')
            page = rendered / 'html' / relative.with_suffix('.html')
            url = f"{colab.rstrip('/')}/github/{repository}/blob/gh-pages/_sources/{quote(relative.as_posix())}"
            html, count = re.subn(
                r'href="https://colab\.research\.google\.com/[^"]*"',
                lambda match: f'href="{url}"', page.read_text(),
            )
            if count != 1:
                raise RuntimeError(f'Expected one Colab launch link in {page}, found {count}')
            page.write_text(html)

    subprocess.run([
        sys.executable, str(ROOT / 'scripts/check_rendered.py'),
        str(rendered / 'html'), '--source-root', str(ROOT / 'book'),
    ], check=True, cwd=ROOT)
    previous = staging / 'previous-output'
    if target.exists():
        target.rename(previous)
    try:
        rendered.rename(target)
    except BaseException:
        if previous.exists():
            previous.rename(target)
        raise
print(f'Book ready: {target / "html/index.html"}')
