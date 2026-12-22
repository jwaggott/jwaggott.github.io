"""Publish clean folder URLs while keeping older HTML links usable."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
PAGES=['experience','projects','connect','resume']
def clean_html(source):
 for name in PAGES:
  source=source.replace('https://jwaggott.github.io/'+name+'.html','https://jwaggott.github.io/'+name+'/')
  source=re.sub(r'href="/?'+name+r'\.html(?=["#?])',f'href="/{name}/',source)
 source=re.sub(r'(href|src)="(assets/|camp\.css|site\.js)',r'\1="/\2',source)
 return source
for name in ['index',*PAGES]:
 page=ROOT/(name+'.html');source=clean_html(page.read_text());page.write_text(source)
 if name!='index':
  folder=ROOT/name;folder.mkdir(exist_ok=True);(folder/'index.html').write_text(source)
print('Built clean page URLs and compatible legacy HTML pages.')
