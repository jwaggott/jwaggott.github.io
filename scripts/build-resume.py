"""Generate the PDF and an exact PDF-rendered website preview."""
from pathlib import Path
import json,html,re,subprocess,hashlib,tempfile
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
d=json.loads((ROOT/'resume/content.json').read_text())
e=lambda s:html.escape(s,quote=True)
def tex(s):
 s=s.replace('’',"'").replace('–','--').replace('—','---')
 return ''.join({'&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}'}.get(c,c) for c in s)
def entry(title,org,date,desc=''):
 return rf'\entry{{{tex(title)}}}{{{tex(date)}}}{{{tex(org)}}}'+'\n'+(rf'\point{{{tex(desc)}}}'+'\n' if desc else '')
source=r'''% Jake's Resume-inspired layout. Adapted from Jake Gutierrez's MIT-licensed template.
% Public contact uses email and professional links; private telephone omitted.
\documentclass[letterpaper,11pt]{article}
\usepackage[margin=0.6in]{geometry}
\usepackage[T1]{fontenc}
\usepackage{mathptmx}
\usepackage{titlesec,enumitem,tabularx}
\usepackage[hidelinks]{hyperref}
\input{glyphtounicode}
\pdfgentounicode=1
\hypersetup{pdftitle={John Waggott Resume},pdfauthor={John Waggott}}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\urlstyle{same}
\raggedright
\titleformat{\section}{\normalfont\bfseries\normalsize}{}{0em}{}[\vspace{2pt}\titlerule]
\titlespacing*{\section}{0pt}{8pt}{4pt}
\newcommand{\entry}[3]{\vspace{4pt}\textbf{#1}\hfill{\small #2}\\{\small\textit{#3}}\par}
\newcommand{\point}[1]{\begin{itemize}[leftmargin=0.17in,topsep=2pt,itemsep=0pt,parsep=0pt,partopsep=0pt]\item\small #1\end{itemize}}
\begin{document}
'''
source+=r'\begin{center}\textbf{\LARGE '+tex(d['name'])+r'}\\[3pt]\small '+tex(d['location'])+r' $|$ \href{mailto:'+d['email']+'}{'+d['email']+r'} $|$ \href{'+d['website']+r'}{jwaggott.github.io}\\[1pt]\href{'+d['linkedin']+r'}{LinkedIn} $|$ \href{'+d['github']+r'}{github.com/jwaggott}\end{center}'+'\n'
source+=r'\section{Education}'+'\n'+entry(d['education']['name'],d['education']['qualification']+' — '+d['education']['location'],d['education']['date'])
source+=r'\section{Experience}'+'\n'
for w in d['work']:
 source+=entry(w['title'],w['organisation'],w['date'],w['description'])
 if w.get('resume_extra'): source+=r'\point{'+tex(w['resume_extra'])+'}'+'\n'
source+=r'\section{Leadership \& Activities}'+'\n'
for i in [0,1,5]:
 l=d['leadership'][i];source+=entry(l['title'],'Royal St. George’s College','Grade 12',l['description'])
 if l.get('resume_extra'): source+=r'\point{'+tex(l['resume_extra'])+'}'+'\n'
o=d['outdoor'];source+=entry(o['title'],o['organisation'],o['date'],o['description'])
if o.get('resume_extra'): source+=r'\point{'+tex(o['resume_extra'])+'}'+'\n'
source+=r'{\small\textbf{Additional roles:} House Captain, Varsity Swim Captain and Debate Captain.}\par'+'\n'
if d['projects']: source+=r'\section{Projects}'+'\n'
for p in d['projects']:source+=r'\textbf{\href{'+p['url']+'}{'+tex(p['name'])+r'}} --- {\small '+tex(p['description'])+r'}\par\vspace{3pt}'+'\n'
source+=r'\section{Awards}'+'\n'+r'{\small '+r'\\[2pt]'.join(tex(a) for a in d['awards'])+'}\n'
source+=r'\section{Certifications \& Skills}'+'\n'+r'{\small\textbf{Languages:} '+tex(d['languages'])+r'\\\textbf{Skills:} '+tex(d['skills'])+r'\\'+tex(d['prior_certifications'])+'}\n'+r'\end{document}'
(ROOT/'resume/John_Waggott_Resume.tex').write_text(source)
subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-output-directory',str(ROOT/'assets/resume'),str(ROOT/'resume/John_Waggott_Resume.tex')],check=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
# Use the portfolio header, with a focused paper document below it.
base=(ROOT/'experience.html').read_text();before=base[:base.index('<main id="main"')]
before=before.replace('<title>Experience — John Waggott</title>','<title>Résumé — John Waggott</title>').replace('https://jwaggott.github.io/experience.html','https://jwaggott.github.io/resume.html').replace('https://jwaggott.github.io/experience/','https://jwaggott.github.io/resume/')
before=before.replace('class="inside-page"','class="inside-page resume-page"')
pdf=ROOT/'assets/resume/John_Waggott_Resume.pdf'
info=subprocess.check_output(['pdfinfo',str(pdf)]).decode()
if int(re.search(r'^Pages:\s+(\d+)',info,re.M)[1])!=1:
 raise RuntimeError('The résumé must fit one page before building its preview.')
preview=ROOT/'assets/resume/John_Waggott_Resume_Preview.webp'
with tempfile.TemporaryDirectory(dir=ROOT/'assets/resume') as folder:
 image=Path(folder)/'resume'
 subprocess.run(['pdftoppm','-r','150','-singlefile','-png',str(pdf),str(image)],check=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 with Image.open(str(image)+'.png') as rendered:
  width,height=rendered.size
  rendered.save(preview,'WEBP',lossless=True)
pdf_hash=hashlib.sha256(pdf.read_bytes()).hexdigest()
preview_hash=hashlib.sha256(preview.read_bytes()).hexdigest()
asset_version=pdf_hash[:12]
pdf_url='/assets/resume/John_Waggott_Resume.pdf?v='+asset_version
preview_url='/assets/resume/John_Waggott_Resume_Preview.webp?v='+asset_version
# Keep every download link on the same PDF version as the preview.
for page_name in ['connect.html','experience.html']:
 page=ROOT/page_name
 page.write_text(re.sub(r'href="/?assets/resume/John_Waggott_Resume\.pdf(?:\?v=[^"]*)?"',f'href="{pdf_url}"',page.read_text()))
text=subprocess.check_output(['pdftotext','-layout',str(pdf),'-']).decode()
before=before.replace('aria-current="page"','').replace('camp.css?v=experience-7','camp.css?v=resume-9').replace('site.js?v=portfolio-6','site.js?v=resume-9')
body=f'''<main id="main" tabindex="-1"><div class="resume-toolbar"><a href="/" id="resume-back">Go back</a><div class="resume-file-actions"><a href="{pdf_url}">Open PDF</a><a href="{pdf_url}" download="John_Waggott_Resume.pdf">Download PDF</a></div></div><article class="digital-resume resume-pdf-preview" data-pdf-sha256="{pdf_hash}"><h1 class="visually-hidden">{e(d['name'])}</h1><a href="{pdf_url}" aria-label="Open résumé PDF with selectable text"><img src="{preview_url}" alt="Résumé preview rendered from the downloadable PDF" width="{width}" height="{height}" fetchpriority="high"></a><pre class="visually-hidden">{e(text)}</pre></article></main></div></body></html>'''
(ROOT/'resume.html').write_text(before+body)
(ROOT/'resume/build.json').write_text(json.dumps({'pdf_sha256':pdf_hash,'preview_sha256':preview_hash,'preview_source':'John_Waggott_Resume.pdf'},indent=2)+'\n')
print('Built PDF and exact PDF-rendered preview.')

subprocess.run(['python',str(ROOT/'scripts/build-pages.py')],check=True)
