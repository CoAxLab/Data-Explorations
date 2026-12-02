"""Execute worked notebooks in isolated R kernels and a separate review copy."""
from pathlib import Path
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
import os
import shutil
import subprocess
import time
import nbformat
from nbclient import NotebookClient
from check_book import BOOK, ROOT, check

parser = argparse.ArgumentParser()
parser.add_argument('--output', default='build/review')
parser.add_argument('--workers', type=int, default=3)
args = parser.parse_args()
out = (ROOT / args.output).resolve()
if out == BOOK or BOOK in out.parents:
    raise ValueError('Output must be outside the source book')
out.mkdir(parents=True, exist_ok=True)
destination = out / 'book'
paths = check()
# Copy only active prose/notebooks and supporting assets; do not traverse old build trees.
for directory in ('R','imgs','thumbnails','_static'):
    if (BOOK/directory).exists():
        shutil.copytree(BOOK/directory,destination/directory,dirs_exist_ok=True)
if (BOOK/'notebooks/imgs').exists():
    shutil.copytree(BOOK/'notebooks/imgs',destination/'notebooks/imgs',dirs_exist_ok=True)
# Keep existing teaching data local; the build never publishes or calls an AI service.
for directory in ('lexDat','hcp_data'):
    target = destination/'exercises'/directory
    target.mkdir(parents=True,exist_ok=True)
    for datafile in (BOOK/'exercises'/directory).glob('*.csv'):
        shutil.copy2(datafile,target/datafile.name)
for name in ('_toc.yml','_config.yml'):
    destination.mkdir(parents=True,exist_ok=True)
    shutil.copy2(BOOK/name,destination/name)
# Local kernel registration avoids modifying the user's global Jupyter installation.
rscript = shutil.which('Rscript')
if not rscript:
    raise RuntimeError('Rscript is required')
rhome = subprocess.check_output([rscript,'--vanilla','-e','cat(R.home("bin"))'],text=True).strip()
kernels = out/'jupyter/kernels/ir'
kernels.mkdir(parents=True,exist_ok=True)
(kernels/'kernel.json').write_text(json.dumps({'argv':[str(Path(rhome)/'R'),'--slave','-e','IRkernel::main()','--args','{connection_file}'],'display_name':'R','language':'R'}))
os.environ['JUPYTER_PATH'] = str(out/'jupyter') + os.pathsep + os.environ.get('JUPYTER_PATH','')
os.environ['JUPYTER_RUNTIME_DIR'] = str(out/'runtime')
Path(os.environ['JUPYTER_RUNTIME_DIR']).mkdir(exist_ok=True)
manifest_path = out/'execution-manifest.json'
prior = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
r_environment = subprocess.check_output([rscript,'--vanilla','-e','cat(R.version.string); print(installed.packages()[,c("Package","Version")])'],text=True)
(out/'R-environment.txt').write_text(r_environment)
shared = (BOOK/'R/course.R').read_bytes()+r_environment.encode()

def run(path):
    relative = path.relative_to(BOOK)
    key = str(relative)
    target = destination/relative
    target.parent.mkdir(parents=True,exist_ok=True)
    extra = b''
    if path.stem in ('lexical-data-investigation','hcp-data-investigation'):
        directory = 'lexDat' if path.stem == 'lexical-data-investigation' else 'hcp_data'
        for datafile in sorted((BOOK/'exercises'/directory).glob('*.csv')):
            extra += hashlib.sha256(datafile.read_bytes()).digest()
    digest = hashlib.sha256(path.read_bytes()+shared+extra).hexdigest()
    if path.suffix != '.ipynb' or relative.parts[0] == 'exercises':
        shutil.copy2(path,target)
        return key, {'status':'copied', 'digest':digest}
    if prior.get(key,{}).get('digest')==digest and prior[key].get('status')=='passed' and target.exists():
        return key, prior[key]
    started=time.time()
    notebook = nbformat.read(path,as_version=4)
    try:
        NotebookClient(notebook,timeout=240,kernel_name='ir',allow_errors=False,resources={'metadata':{'path':str(target.parent)}}).execute()
        nbformat.write(notebook,target)
        return key,{'status':'passed','digest':digest,'seconds':round(time.time()-started,2)}
    except Exception as error:
        nbformat.write(notebook,target)
        return key,{'status':'failed','digest':digest,'error':str(error),'seconds':round(time.time()-started,2)}

results={}
with ThreadPoolExecutor(max_workers=args.workers) as pool:
    pending={pool.submit(run,path):path for path in paths}
    for future in as_completed(pending):
        key,result=future.result()
        results[key]=result
        if result['status']!='copied':
            print(result['status'].upper(),key,flush=True)
            if result['status']=='failed': print(result['error'],flush=True)
manifest_path.write_text(json.dumps(results,indent=2)+'\n')
failed=[key for key,result in results.items() if result['status']=='failed']
if failed:
    raise SystemExit(f'{len(failed)} execution failures: {failed}')
print(f'PASS: {sum(r["status"]=="passed" for r in results.values())} worked/foundations notebooks; exercises copied without execution')
