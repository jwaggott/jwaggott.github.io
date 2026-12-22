from pathlib import Path
import re
import os
root=Path(os.environ.get('PORTFOLIO_ROOT',Path.cwd()));source=(root/'index.html').read_text()
for name in ['experience','projects','connect','resume']:
 page=source.replace('data-view="home"','data-view="'+name+'"',1)
 title={'experience':'Experience','projects':'Projects','connect':'Connect','resume':'Résumé'}[name]+' — John Waggott'
 page=page.replace('<title>John Waggott</title>','<title>'+title+'</title>',1)
 page=page.replace('href="https://jwaggott.github.io/"','href="https://jwaggott.github.io/'+name+'/"',1)
 page=page.replace('<body class="home-page">','<body class="inside-page'+(' resume-page' if name=='resume' else '')+'">',1)
 (root/name/'index.html').write_text(page);(root/(name+'.html')).write_text(page)
