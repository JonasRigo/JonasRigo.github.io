"""Install reportlab with pip and run this file. Keep fonts, portrait and mark alongside it."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit

ROOT = Path(__file__).resolve().parent
EMAIL = 'jonas.rigo@proton.me'
for face, name in [('Text', 'DMSans_400Regular'), ('Bold', 'DMSans_700Bold'), ('Title', 'Lora_400Regular')]:
    pm.registerFont(TTFont(face, str(ROOT / 'fonts' / (name + '.ttf'))))
c = Canvas(str(ROOT / 'Jonas_Rigo_Scientific_ML_CV.pdf'), pagesize=A4)
c.setTitle('Jonas B. Rigo | Scientific machine learning and simulation')
c.setAuthor('Jonas B. Rigo')
W, H = A4
left, right = 38, W - 38
ink, blue, grey, rule = '#191920', '#3025d4', '#484853', '#c6c6d3'

def put(t, x, y, size=10.4, face='Text', colour=ink, url=None):
    width = pm.stringWidth(t, face, size)
    assert x+width <= right+0.1 and y>24, (t, y)
    c.setFillColor(HexColor(colour))
    c.setFont(face, size)
    c.drawString(x, y, t)
    if url:
        c.linkURL(url, (x, y-2, x+width, y+size), relative=0)
    return x+width

def references(pairs, y, start=None):
    widths = [pm.stringWidth(label,'Text',9.4) for label,url in pairs]
    x = right-sum(widths)-14*(len(widths)-1) if start is None else start
    for label, url in pairs:
        x = put(label,x,y,9.4,'Text',blue,url)+14
    return right-sum(widths)-14*(len(widths)-1)

def section(t):
    global y
    y -= 4
    c.setLineWidth(.55)
    c.setStrokeColor(HexColor(rule))
    c.line(left,y,right,y)
    y -= 20
    put(t,left,y,15,'Title')
    y -= 19

def project(t, refs, bullets):
    global y
    end = put(t,left,y,11.4,'Bold')
    assert end+6 < references(refs,y)
    y -= 15
    for text in bullets:
        c.setFillColor(HexColor(blue))
        c.circle(left+3,y+3.4,1.35,fill=1,stroke=0)
        for part in simpleSplit(text,'Text',10.4,right-left-13):
            put(part,left+13,y)
            y -= 14.15
        y -= 2
    y -= 8

def role(name,dates,detail=None):
    global y
    end = put(name,left,y,10.6,'Bold')
    x = right-pm.stringWidth(dates,'Text',9.8)
    assert x>end+5
    put(dates,x,y,9.8,'Text',grey)
    y -= 14
    if detail:
        put(detail,left,y,10.1,'Text',grey)
        y -= 14
    y -= 4

# Header. The portrait uses the original image, aligned to the text block.
top = H-34
photo = 94
c.drawImage(str(ROOT/'headshot.jpg'),right-photo,top-photo*955/922,photo,photo*955/922)
c.drawImage(str(ROOT/'mark.png'),left,top-28,31,28,mask='auto',preserveAspectRatio=True)
put('Jonas B. Rigo, PhD',left+40,top-24,28,'Title')
put('Scientific machine learning  /  Quantum simulation  /  Numerical software',left,top-45,11.25,'Text',blue)
put('Regensburg, Germany',left,top-63,9.4)
references([(EMAIL,'mailto:'+EMAIL),('GitHub','https://github.com/JonasRigo'),('Google Scholar','https://scholar.google.com/citations?user=BJy-ZnIAAAAJ')],top-63,left+115)
put('In my main research I build neural networks and differentiable solvers for quantum',left,top-83)
put('simulations. I also build tools that let AI agents work coherently on long tasks.',left,top-97)
y = top-110

# Project references are clickable in the exported PDF.
section('Selected projects')
project('Generative machine learning & stochastic optimisation',
        [('Neural quantum states review','https://arxiv.org/abs/2608.21291')],[
    'Led the development of autoregressive Neural Quantum States combining RWKV with specialised neural network architectures for learning complex phases.',
    'Trained generative models without labelled data by deriving the optimisation objective directly from physical principles.',
    'Implemented structured output through dynamic token masking, adapting the set of valid next tokens to the sequence generated so far.'])
project('Differentiable computing & numerical algorithms',
        [('Solver code','https://github.com/JonasRigo/AD-Numerical-Renormalization-Group'),('Differentiable NRG','https://doi.org/10.1103/PhysRevResearch.4.013227'),('Lanczos paper','https://arxiv.org/abs/2512.08624')],[
    'Led the development of automatic differentiation methods for iterative solvers that repeatedly diagonalise matrices and reduce their dimension (known as NRG).',
    'Led the development of an operator Lanczos algorithm to compute frequency-dependent response functions from neural networks trained to represent quantum ground states.'])
project('Scientific software & high-performance computing',
        [('jVMC 2.0 code','https://github.com/CoQuS/jvmc'),('Paper','https://arxiv.org/abs/2611.41541')],[
    'Co-developed jVMC 2.0, an open-source JAX library that combines neural networks, Monte Carlo sampling and variational optimisation to simulate quantum systems.'])
project('Agentic AI & knowledge representation',
        [('NIMA-Semantica','https://github.com/JonasRigo/nima-semantica')],[
    'Led the development of NIMA-Semantica, a framework that connects scientific literature, claims and research tasks in a knowledge graph.',
    'Built tools that select context for open-weight models and save progress in the graph so agents can resume long-running investigations.'])
section('Experience')
role('Postdoctoral Researcher  /  University of Regensburg','Apr 2026 – present','Computational Quantum Science  ·  Research and teaching in AI for physics')
role('Postdoctoral Researcher  /  Forschungszentrum Jülich','Aug 2023 – Mar 2026','Peter Grünberg Institute  ·  Machine learning for strongly correlated quantum matter')
role('PhD Researcher  /  University College Dublin','Jan 2019 – Jun 2023','Theoretical physics  ·  Machine learning, quantum transport and Kondo physics')
section('Technical skills')
put('Python, JAX, Julia, Fortran, C#, Linux and high-performance computing',left,y)
y -= 14
put('Numerical optimisation, Monte Carlo methods, automatic differentiation and numerical linear algebra',left,y)
y -= 18
section('Education')
role('PhD in Theoretical Physics  /  University College Dublin','2023')
role('MSc in Theoretical Physics and BSc in Physics  /  University of Innsbruck','2018 and 2016')
c.save()
