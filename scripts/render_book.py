"""Build and validate a fresh site, then replace the canonical book/_build output."""
from pathlib import Path
import argparse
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
    subprocess.run([
        sys.executable, str(ROOT / 'scripts/check_rendered.py'),
        str(rendered / 'html'),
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
