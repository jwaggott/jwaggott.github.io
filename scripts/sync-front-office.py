"""Publish the dedicated public Front Office source as a portfolio subpath build."""
from pathlib import Path
import argparse,json,shutil,subprocess
root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--source',type=Path,default=root.parent/'front-office');args=parser.parse_args();source=args.source.resolve()
remote=subprocess.check_output(['git','remote','get-url','origin'],cwd=source,text=True).strip()
if remote not in ['https://github.com/jwaggott/front-office.git','https://github.com/jwaggott/front-office']:
 raise SystemExit('Use the jwaggott/front-office source checkout.')
if subprocess.check_output(['git','status','--porcelain'],cwd=source,text=True).strip():
 raise SystemExit('Commit the Front Office source before publishing a release.')
commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=source,text=True).strip()
subprocess.run(['node','scripts/build-pages.mjs'],cwd=source,check=True)
target=root/'front-office'
if target.exists():
 if not (target/'RELEASE.json').exists():raise SystemExit('Refusing to replace an unrecognised directory.')
 shutil.rmtree(target)
shutil.copytree(source/'dist/pages',target)
(target/'RELEASE.json').write_text(json.dumps({'source_repository':'https://github.com/jwaggott/front-office','source_commit':commit,'public_url':'https://jwaggott.github.io/front-office/','hosting':'static','data':'bundled dated evidence','feedback':'local downloads'},indent=2)+'\n')
print('Prepared /front-office/ from '+commit)
