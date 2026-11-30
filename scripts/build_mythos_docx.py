from pathlib import Path
from io import BytesIO
from bs4 import BeautifulSoup, NavigableString, Tag
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import cairosvg, re, json, zipfile

root=Path(__file__).resolve().parents[1]
out=root/'publication'
out.mkdir(exist_ok=True)
doc=Document()
sec=doc.sections[0]
sec.page_width=Inches(6)
sec.page_height=Inches(9)
sec.top_margin=Inches(.75)
sec.bottom_margin=Inches(.75)
sec.left_margin=Inches(.8)
sec.right_margin=Inches(.7)
sec.header_distance=Inches(.3)
sec.footer_distance=Inches(.35)
sec.different_first_page_header_footer=True
styles=doc.styles
normal=styles['Normal']
normal.font.name='Georgia'
normal.font.size=Pt(11)
normal.font.color.rgb=RGBColor.from_string('262626')
normal.paragraph_format.line_spacing=1.15
normal.paragraph_format.space_after=Pt(6)
for name,size in [('Title',32),('Heading 1',22),('Heading 2',15),('Heading 3',12)]:
    s=styles[name]
    s.font.name='Georgia'
    s.font.size=Pt(size)
    s.font.color.rgb=RGBColor.from_string('594422')
    s.paragraph_format.keep_with_next=True
    s.paragraph_format.space_before=Pt(14)
    s.paragraph_format.space_after=Pt(8)
styles['Caption'].font.name='Georgia'
styles['Caption'].font.size=Pt(9)
styles['Caption'].font.italic=True
styles['Caption'].font.color.rgb=RGBColor.from_string('594422')
styles['Caption'].paragraph_format.keep_with_next=False
for name in ('List Bullet','List Number'):
    styles[name].font.name='Georgia'
    styles[name].font.size=Pt(11)
h=sec.header.paragraphs[0]
h.alignment=WD_ALIGN_PARAGRAPH.CENTER
rr=h.add_run('M Y T H O S   /   H E G O M O N')
rr.font.name='Georgia';rr.font.size=Pt(8);rr.font.color.rgb=RGBColor.from_string('786C5D')
f=sec.footer.paragraphs[0]
f.alignment=WD_ALIGN_PARAGRAPH.CENTER
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');f._p.append(field)
doc.core_properties.title='MYTHOS — The Book of Fifty'
doc.core_properties.subject='A Hegomonic Text of Divine Justice'
doc.core_properties.comments='First manuscript draft; source snapshot d2018a5fc58c39c6a9ef9cdff15a62ca6e0b36b9.'
def center(s,size=12,bold=False,italic=False,before=0,after=8):
    p=doc.add_paragraph()
    p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(before)
    p.paragraph_format.space_after=Pt(after)
    r=p.add_run(s);r.font.name='Georgia';r.font.size=Pt(size);r.bold=bold;r.italic=italic
    return p
center('THE AKASHIC MNEMONIC CODEX',11,before=100,after=30)
center('MYTHOS',42,True)
center('The Book of Fifty',24,True,after=24)
center('A Hegomonic Text of Divine Justice',15,italic=True)
center('Five oversouls. Three binding forces. One enduring record.',11,before=26)
center('First manuscript draft',10,before=90)
doc.add_page_break()
index=BeautifulSoup((root/'index.html').read_text(),'html.parser')
paths=[a['href'] for a in index.select('a[href]') if re.fullmatch(r'chapters/[^/]+\.html',a['href'])]
assert len(paths)==51 and len(set(paths))==51
assert [int(Path(p).name[:2]) for p in paths]==list(range(1,52))
chapters=[]
for p in paths:
    soup=BeautifulSoup((root/p).read_text(),'html.parser')
    main=soup.find('main') or soup.body or soup
    h1=main.find('h1')
    assert h1 is not None,p
    chapters.append((p,main,h1.get_text(' ',strip=True)))
books={2:'I — Material Memory',12:'II — The Architecture of Reason',22:'III — Preservation',32:'IV — Transformation',42:'V — Emergent Intelligence'}
doc.add_heading('Contents',0)
def link(p,text,anchor):
    hl=OxmlElement('w:hyperlink');hl.set(qn('w:anchor'),anchor)
    rr=OxmlElement('w:r');rp=OxmlElement('w:rPr')
    color=OxmlElement('w:color');color.set(qn('w:val'),'594422');rp.append(color)
    rr.append(rp);t=OxmlElement('w:t');t.text=text;rr.append(t);hl.append(rr);p._p.append(hl)
def bookmark(p,anchor,i):
    a=OxmlElement('w:bookmarkStart');a.set(qn('w:id'),str(i));a.set(qn('w:name'),anchor)
    b=OxmlElement('w:bookmarkEnd');b.set(qn('w:id'),str(i))
    p._p.insert(1 if p._p.pPr is not None else 0,a);p._p.append(b)
link(doc.add_paragraph(),'The Hegomonic Covenant','covenant')
for i,(_,_,title) in enumerate(chapters,1):
    if i in books:
        p=doc.add_paragraph();p.paragraph_format.space_before=Pt(10);p.paragraph_format.keep_with_next=True
        p.add_run('Book '+books[i]).bold=True
    p=doc.add_paragraph();p.paragraph_format.space_after=Pt(3);link(p,title,'ch'+str(i))
doc.add_page_break()
figs=0
stats=[]
def inline(p,node,b=False,it=False):
    if isinstance(node,NavigableString):
        r=p.add_run(str(node));r.bold=b;r.italic=it;return
    if not isinstance(node,Tag):return
    if node.name=='br':p.add_run().add_break();return
    for ch in node.children:inline(p,ch,b or node.name in ('b','strong'),it or node.name in ('i','em'))
def image(svg,caption):
    global figs
    # Restore SVG attributes normalized by HTML parsing; preserve original geometry.
    for element in [svg,*svg.find_all(True)]:
        for key in list(element.attrs):
            restored={'viewbox':'viewBox','preserveaspectratio':'preserveAspectRatio','gradientunits':'gradientUnits','gradienttransform':'gradientTransform','patternunits':'patternUnits','patterntransform':'patternTransform','markerwidth':'markerWidth','markerheight':'markerHeight','refx':'refX','refy':'refY','textlength':'textLength','lengthadjust':'lengthAdjust','clipPathUnits'.lower():'clipPathUnits'}.get(key)
            if restored:element.attrs[restored]=element.attrs.pop(key)
        if element.name=='clippath':element.name='clipPath'
        elif element.name=='lineargradient':element.name='linearGradient'
        elif element.name=='radialgradient':element.name='radialGradient'
    svg['xmlns']='http://www.w3.org/2000/svg'
    data=cairosvg.svg2png(bytestring=str(svg).encode(),output_width=1000)
    from PIL import Image
    with Image.open(BytesIO(data)) as im:
        width=min(4.4,5.5*im.width/im.height)
    p=doc.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next=bool(caption)
    sh=p.add_run().add_picture(BytesIO(data),width=Inches(width))
    sh._inline.docPr.set('descr',svg.get('aria-label') or caption or 'Original mathematical illustration')
    figs+=1
    if caption:doc.add_paragraph(caption,'Caption')
def emit(node,anchor=None,i=0):
    if not isinstance(node,Tag):return
    tag=node.name
    if tag in ('nav','small','script','style'):return
    if tag in ('h1','h2','h3','h4'):
        p=doc.add_heading(node.get_text(' ',strip=True),min(int(tag[1]),3))
        if anchor:bookmark(p,anchor,i)
    elif tag in ('p','blockquote','pre'):
        if node.find('a',href='../covenant.html') and node.get_text(strip=True)=='The Hegomonic Covenant':return
        p=doc.add_paragraph()
        for ch in node.children:inline(p,ch)
        if tag=='blockquote':p.paragraph_format.left_indent=Inches(.2)
        if tag=='pre':
            for r in p.runs:r.font.name='Consolas';r.font.size=Pt(9)
    elif tag=='figure':
        svg=node.find('svg')
        cap=node.find('figcaption')
        if svg is not None:image(svg,cap.get_text(' ',strip=True) if cap else '')
        else:
            for ch in node.children:emit(ch)
    elif tag=='svg':image(node,'')
    elif tag in ('ul','ol'):
        for li in node.find_all('li',recursive=False):
            p=doc.add_paragraph(style='List Bullet' if tag=='ul' else 'List Number')
            for ch in li.children:inline(p,ch)
    elif tag=='table':
        rows=node.find_all('tr')
        if not rows:return
        table=doc.add_table(rows=0,cols=max(len(row.find_all(['td','th'],recursive=False)) for row in rows));table.style='Table Grid'
        for row in rows:
            cells=table.add_row().cells
            for j,c in enumerate(row.find_all(['td','th'],recursive=False)):cells[j].text=c.get_text(' ',strip=True)
    elif tag=='figcaption':doc.add_paragraph(node.get_text(' ',strip=True),'Caption')
    elif tag in ('hr',):return
    else:
        for ch in node.children:emit(ch)
c=BeautifulSoup((root/'covenant.html').read_text(),'html.parser').find('main')
for ch in c.children:emit(ch,'covenant' if isinstance(ch,Tag) and ch.name=='h1' else None,100)
for i,(path,main,title) in enumerate(chapters,1):
    doc.add_page_break()
    if i in books:
        center('BOOK '+books[i],11,True,before=0,after=14)
    before=figs
    for ch in main.children:
        emit(ch,'ch'+str(i) if isinstance(ch,Tag) and ch.name=='h1' else None,i)
    stats.append(dict(chapter=i,path=path,title=title,illustrations=figs-before))
filename=out/'MYTHOS-The-Book-of-Fifty.docx'
doc.save(filename)
# Reopen and confirm all 51 titles and figures are present.
reopen=Document(filename)
headings=[p.text for p in reopen.paragraphs if p.style.name=='Heading 1']
assert all(title in headings for _,_,title in chapters)
assert len(reopen.inline_shapes)==figs
with zipfile.ZipFile(filename) as z:assert z.testzip() is None
report=dict(chapters=len(chapters),illustrations=figs,paragraphs=len(reopen.paragraphs),words=sum(len(p.text.split()) for p in reopen.paragraphs),bytes=filename.stat().st_size,source='d2018a5fc58c39c6a9ef9cdff15a62ca6e0b36b9',chapter_details=stats)
(out/'MYTHOS-docx-build.json').write_text(json.dumps(report,indent=2,ensure_ascii=False))
print(json.dumps({k:v for k,v in report.items() if k!='chapter_details'},ensure_ascii=False))
