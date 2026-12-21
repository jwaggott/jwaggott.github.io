"""Generate matching public HTML and Jake-style LaTeX from owner-supplied facts."""
from pathlib import Path
import json,html,re,subprocess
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
\usepackage[margin=0.5in]{geometry}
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
\titleformat{\section}{\vspace{-4pt}\scshape\large}{}{0em}{}[\titlerule\vspace{-5pt}]
\titlespacing*{\section}{0pt}{10pt}{5pt}
\newcommand{\entry}[3]{\vspace{3pt}\textbf{#1}\hfill{\small #2}\\{\small\textit{#3}}\par}
\newcommand{\point}[1]{\begin{itemize}[leftmargin=0.16in,topsep=1pt,itemsep=0pt,parsep=0pt]\item\small #1\end{itemize}\vspace{-1pt}}
\begin{document}
'''
source+=r'\begin{center}\textbf{\Huge\scshape '+tex(d['name'])+r'}\\[3pt]\small '+tex(d['location'])+r' $|$ \href{mailto:'+d['email']+'}{'+d['email']+r'} $|$ \href{'+d['website']+r'}{jwaggott.github.io}\\[1pt]\href{'+d['linkedin']+r'}{LinkedIn} $|$ \href{'+d['github']+r'}{github.com/jwaggott}\end{center}'+'\n'
source+=r'\section{Education}'+'\n'+entry(d['education']['name'],d['education']['qualification']+' — '+d['education']['location'],d['education']['date'])
source+=r'\section{Experience}'+'\n'
for w in d['work']:
 source+=entry(w['title'],w['organisation'],w['date'],w['description'])
 if w.get('resume_extra'): source+=r'\point{'+tex(w['resume_extra'])+'}'+'\n'
source+=r'\section{Leadership \& Activities}'+'\n'
for i in [0,1]:
 l=d['leadership'][i];source+=entry(l['title'],'Royal St. George’s College','Grade 12',l['description'])
 if l.get('resume_extra'): source+=r'\point{'+tex(l['resume_extra'])+'}'+'\n'
o=d['outdoor'];source+=entry(o['title'],o['organisation'],o['date'],o['description'])
if o.get('resume_extra'): source+=r'\point{'+tex(o['resume_extra'])+'}'+'\n'
source+=r'\point{Additional roles: House Captain, Varsity Swim Captain, Debate Captain and Peer Tutor.}'+'\n'
if d['projects']: source+=r'\section{Projects}'+'\n'
for p in d['projects']:source+=r'\textbf{\href{'+p['url']+'}{'+tex(p['name'])+r'}} --- {\small '+tex(p['description'])+r'}\par\vspace{3pt}'+'\n'
source+=r'\section{Awards}'+'\n'+r'{\small '+r'\enspace$\bullet$\enspace '.join(tex(a) for a in d['awards'])+'}\n'
source+=r'\section{Certifications \& Skills}'+'\n'+r'{\small\textbf{Languages:} '+tex(d['languages'])+r'\\\textbf{Skills:} '+tex(d['skills'])+r'\\'+tex(d['prior_certifications'])+'}\n'+r'\end{document}'
(ROOT/'resume/John_Waggott_Resume.tex').write_text(source)
subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-output-directory',str(ROOT/'assets/resume'),str(ROOT/'resume/John_Waggott_Resume.tex')],check=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
# Use the portfolio header, with a focused paper document below it.
base=(ROOT/'experience.html').read_text();before=base[:base.index('<main id="main"')]
before=before.replace('<title>Experience — John Waggott</title>','<title>Résumé — John Waggott</title>').replace('https://jwaggott.github.io/experience.html','https://jwaggott.github.io/resume.html')
before=before.replace('class="inside-page"','class="inside-page resume-page"')
def block(title,org,date,description):
 return f'<article class="resume-entry"><div><h3>{e(title)}</h3><span>{e(date)}</span></div><p class="resume-org">{e(org)}</p><p>{e(description)}</p></article>'
body='<main id="main" tabindex="-1"><div class="resume-toolbar"><a href="experience.html">Back to experience</a><a href="assets/resume/John_Waggott_Resume.pdf" download>Download PDF</a></div><article class="digital-resume"><header><h1>John Waggott</h1><p>Toronto, ON · <a href="mailto:'+d['email']+'">'+d['email']+'</a> · <a href="'+d['website']+'">Website</a> · <a href="'+d['linkedin']+'">LinkedIn</a></p></header>'
body+='<section><h2>Education</h2>'+block(d['education']['name'],d['education']['qualification'],d['education']['date'],'Toronto, ON')+'</section>'
body+='<section><h2>Experience</h2>'+''.join(block(w['title'],w['organisation'],w['date'],w['description']+(' '+w['resume_extra'] if w.get('resume_extra') else '')) for w in d['work'])+'</section>'
body+='<section><h2>Leadership &amp; Activities</h2>'+''.join(block(l['title'],'Royal St. George’s College','Grade 12',l['description']+(' '+l['resume_extra'] if l.get('resume_extra') else '')) for l in d['leadership'][:2])+block(o['title'],o['organisation'],o['date'],o['description']+(' '+o['resume_extra'] if o.get('resume_extra') else ''))+'<p>Additional roles: House Captain, Varsity Swim Captain, Debate Captain and Peer Tutor.</p></section>'
if d['projects']: body+='<section><h2>Projects</h2>'+''.join('<h3><a href="'+p['url']+'">'+e(p['name'])+'</a></h3><p>'+e(p['description'])+'</p>' for p in d['projects'])+'</section>'
body+='<section><h2>Awards</h2><ul>'+''.join('<li>'+e(a)+'</li>' for a in d['awards'])+'</ul></section><section><h2>Certifications &amp; Skills</h2><p>'+e(d['languages'])+'</p><p>'+e(d['skills'])+'</p><p>'+e(d['prior_certifications'])+'</p></section></article></main></div></body></html>'
(ROOT/'resume.html').write_text(before+body)
print('Built public résumé HTML and PDF.')
