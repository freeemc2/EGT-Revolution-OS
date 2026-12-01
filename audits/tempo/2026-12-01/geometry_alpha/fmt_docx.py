from docx import Document
from docx.shared import Pt, Inches
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import math,sys
p=sys.argv[1]
d=Document(p)
for s in d.sections:
    s.left_margin=s.right_margin=Inches(0.7); s.top_margin=s.bottom_margin=Inches(0.7)
for t in d.tables:
    ncol=len(t.columns); mx=[1]*ncol
    for r in t.rows:
        for i,c in enumerate(r.cells): mx[i]=max(mx[i],len(c.text))
    w=[max(0.3,math.sqrt(m)) for m in mx]; tot=sum(w); w=[7.1*x/tot for x in w]
    t.autofit=False
    tblPr=t._tbl.tblPr
    lay=OxmlElement('w:tblLayout'); lay.set(qn('w:type'),'fixed'); tblPr.append(lay)
    b=OxmlElement('w:tblBorders')
    for e in ('top','left','bottom','right','insideH','insideV'):
        x=OxmlElement('w:'+e); x.set(qn('w:val'),'single'); x.set(qn('w:sz'),'4'); x.set(qn('w:color'),'999999'); b.append(x)
    tblPr.append(b)
    for i,gc in enumerate(t._tbl.tblGrid.findall(qn('w:gridCol'))): gc.set(qn('w:w'),str(int(w[i]*1440)))
    for r in t.rows:
        for i,c in enumerate(r.cells):
            c.width=Inches(w[i])
            for para in c.paragraphs:
                for run in para.runs: run.font.size=Pt(7.5)
d.save(p)
