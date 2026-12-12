"""Genera DOCX editable y PDF desde el mismo manuscrito, sin abrir aplicaciones.
No sobrescribir una copia DOCX que el autor haya editado manualmente.
"""
from pathlib import Path
import csv, json, re, collections, html
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sources=json.loads((HERE/'Fuentes.json').read_text(encoding='utf-8'))
for s in sources:
    if s['id']=='AAA': s['title']='Keystone — Battery spring & button contacts (referencia de contactos, no ficha de pila)'
    if s['id'] in ('MIC','SPK') and s['title'].startswith('CUI Devices'): s['title']=s['title'].replace('CUI Devices','Same Sky, antes CUI Devices')
extra=[
('HARWIN','Harwin — M22-2510505','https://www.harwin.com/products/M22-2510505'),
('TAIYO','Taiyo Yuden — LMK212B7475KG-T; identificación histórica renombrada','https://ds.yuden.co.jp/TYCOMPAS/eu/detail?pn=LMK212B7475KG-T&u=M'),
('MURATA103','Murata — GCM188R72A103KA37D','https://www.datasheets.com/murata/gcm188r72a103ka37d'),
('WALSIN','Walsin — WR06X4702FTL, familia WR06','https://www.compel.ru/infosheet/WALSIN/WR06X4702FTL'),
]
for k,t,u in extra:sources.append(dict(id=k,title=t,url=u,archivo=None,estado='Consulta en línea; PDF no incorporado'))
src={s['id']:s for s in sources}
bom=list(csv.DictReader((ROOT/'output/TRST6_R03/Electronica/BOM_Altium.tsv').open(encoding='utf-8-sig'),delimiter='\t'))
groups=collections.OrderedDict()
for r in bom:
    part=r['MPN o especificación']; key=part
    if r['Ref'] in ['W1','W2','W3','W4','W5','W6','W7','W101','W102','W103']:key='Terminales de cable del proyecto'
    groups.setdefault(key,[]).append(r)
mapping={'0533980271':'MOLEX2','0ZCH0050FF2G':'F1','SI2333CDS-T1-GE3':'Q1','JS102011SAQN':'SW1','TPS63031DSKR':'TPS63031','1269AS-H-1R5M=P2':'L1','GCM188R71H104KA57D':'MURATA104','STM32F401CCU6':'STM32','LMK212B7475KG-T':'TAIYO','NX8045GB-8.000M-STD-CSF-4':'NDK','M22-2510505':'HARWIN','TLV9062IDR':'TLV9062','CMC-9745-44P':'MIC','RC0603FR-072K2L':'YAGEO','CL10B224KB8VPNC':'SAMSUNG','WR06X4702FTL':'WALSIN','RC0603FR-0739KL':'YAGEO','0533980371':'MOLEX3','BAV199E6327HTSA1':'BAV199','GCM188R72A103KA37D':'MURATA103','TPA2005D1DGNR':'TPA2005D1','S2B-PH-K-S(LF)(SN)':'JST_PH','NMJ4HFD2':'JACK','V5.5MLA0402NR':'MLA'}
catalog=[['Referencias','Componente / valor','Documento y alcance']]
coverage=[]
for part,rr in groups.items():
    refs=', '.join(r['Ref'] for r in rr)
    key='RMCF' if part.startswith('RMCF') else (part if part.startswith('C1608') or part.startswith('C2012') else mapping.get(part))
    value=part+'\n'+str(rr[0]['Valor o uso'])
    if key:
        s=src[key]; note='D-'+key+'. '+('PDF adjunto.' if s.get('archivo') else 'Enlace de consulta; PDF no adjunto.')
        if key in ('RMCF','YAGEO','NDK','F1','SW1','JST_PH','MLA','WALSIN'):note+=' Hoja de familia: seleccionar la variante indicada.'
        if key=='TAIYO':note+=' El fabricante informa cambio de denominación; no se presume sustitución automática.'
    elif part=='TL1105AF160Q':
        value='Tact de biblioteca, altura CAD 7 mm'
        note='MPN actual por confirmar. La BOM histórica indica TL1105AF160Q; su ficha no acredita el modelo de 7 mm adoptado.'
    elif part=='Terminales de cable del proyecto':
        value='Pads de conexión y cableado propio';note='Sin datasheet comercial independiente. Pantalla: D-OLED; conectores: D-MOLEX3 y D-JST_PH según el extremo.'
    else:note='Valor sin MPN completo en la BOM. No se atribuye una ficha comercial. Confirmar dieléctrico, tolerancia, tensión y dimensiones antes de comprar.'
    catalog.append([refs,value,note]);coverage.extend(r['Ref'] for r in rr)
assert len(coverage)==106 and len(set(coverage))==106
catalog += [
['D01, externo','Waveshare OLED 2,42 pulgadas, SKU 25742','D-OLED. PDF de referencia del módulo y enlace al fabricante.'],
['P01, externo','Same Sky CMS-2207-18SP, 8 Ω','D-SPK. PDF adjunto; potencia del componente no equivalente a potencia del equipo.'],
['C1 a C4, mecánicos','Contactos de pilas','D-AAA. Catálogo Keystone de referencia. MPN de los contactos y modelo de pila por confirmar.'],
['Contrapartes','J1/J3: Molex 51021 de 2/3 vías. J4: JST PHR-2','D-MOLEX2, D-MOLEX3 y D-JST_PH. Seleccionar terminal de crimpado según sección de conductor.'],
]

pieces=list(csv.DictReader((ROOT/'03_SolidWorks/Integracion_R07/Medidas_por_pieza.csv').open(encoding='utf-8-sig'),delimiter=';'))
ptable=[['Pieza o conjunto repetido','Cant.','Envolvente X × Y × Z (mm)']]
pg=collections.OrderedDict()
for r in pieces:
    if r['Tipo']=='reserva':continue
    name=r['Pieza']
    if name.split('_')[0] in ('D02','R04','R05','R06','R07','T01','T02','T03','T04','T05'):name=re.sub(r'_\d+$','',name)
    if name.startswith('T06_eje_'):name='T06_ejes'
    dims=tuple(round(float(r[c]),3) for c in ['Ancho_X','Alto_Y','Profundidad_Z'])
    pg.setdefault((name,dims),[]).append(r)
for (name,dims),rr in pg.items():
    fmt=lambda x: ('%.3f'%x).rstrip('0').rstrip('.').replace('.',',')
    ptable.append([name.replace('_',' '),str(len(rr)),' × '.join(fmt(x) for x in dims)])

# Documento de bloques común: ni el DOCX ni el PDF dependen de capturas de texto.
blocks=[]
lines=(HERE/'Informe_TRST6.md').read_text(encoding='utf-8').splitlines();i=0
cover=[]
while i<len(lines) and not lines[i].startswith('## '):
    if lines[i].strip():cover.append(lines[i].lstrip('# '))
    i+=1
blocks.append(('cover',cover)); blocks.append(('toc',None))
while i<len(lines):
    line=lines[i].strip();i+=1
    if not line:continue
    if line.startswith('## '):blocks.append(('h1',line[3:]));continue
    if line.startswith('### '):blocks.append(('h2',line[4:]));continue
    if line.startswith('|'):
        rows=[[c.strip() for c in line.strip('|').split('|')]]
        while i<len(lines) and lines[i].startswith('|'):
            row=[c.strip() for c in lines[i].strip('|').split('|')];i+=1
            if all(re.match(r'^[-:]+$',c) for c in row):continue
            rows.append(row)
        blocks.append(('table',rows));continue
    if line=='{{PIEZAS}}':blocks.append(('table',ptable));continue
    if line=='{{VISTA}}':blocks.extend([('image',str(ROOT/'output/TRST6_R04/Frente.png')),('caption','Figura 1. TRST6 cerrado: vista CAD de referencia del diseño exterior.')]);continue
    if line=='{{BIBLIO}}':
        blocks.extend([
        ('p','B1. Korg. TMR-50, características del producto. Referencia comercial de funciones e interfaz. Consulta: 12/12/2026.'),
        ('link',('Korg — TMR-50','https://www.korg.com/ar/products/tuners/tmr_50/page_2.php')),
        ('p','B2. Colegio Pío IX. Consigna PF/TP1, ciclo 2026, archivo «PF_TP1_template_ 2026.pdf» suministrado para el proyecto. Fuente del alcance académico.'),
        ('p','B3. Napoli, Lorenzo. TRST6: circuitos, lista de materiales, coordenadas y modelos CAD del proyecto, diciembre de 2026. Fuente de las decisiones propias, conexiones, dimensiones y figura 1.'),
        ('p','B4. Documentación técnica de fabricantes. Las fichas se identifican a continuación por componente o familia. Consulta de enlaces: 12/12/2026. Las copias históricas conservan la fecha de revisión impresa por el fabricante.')])
        continue
    if line=='{{CATALOGO}}':
        blocks.append(('table',catalog));blocks.append(('h2','Documentos de consulta'))
        for s in sources:
            blocks.append(('p','D-'+s['id']+'. '+s['title']+'. '+('Archivo adjunto: '+s['archivo']+'.' if s.get('archivo') else 'Consulta en línea; no se incorpora una copia PDF.')))
            if s.get('url'):blocks.append(('link',('Consultar fuente técnica',s.get('copia_url') or s['url'])))
        continue
    blocks.append(('p',line))

doc=Document(); sec=doc.sections[0]
sec.page_width=Mm(210);sec.page_height=Mm(297)
sec.top_margin=Mm(21);sec.bottom_margin=Mm(20);sec.left_margin=Mm(22);sec.right_margin=Mm(22)
sec.header_distance=Mm(10);sec.footer_distance=Mm(10);sec.different_first_page_header_footer=True
for sn,font,size in [('Normal','Calibri',11),('Title','Georgia',46),('Heading 1','Georgia',18),('Heading 2','Calibri',12),('Caption','Calibri',9),('TOC 1','Calibri',10)]:
    if sn not in doc.styles:doc.styles.add_style(sn,1)
    st=doc.styles[sn];st.font.name=font;st.font.size=Pt(size);st.font.color.rgb=RGBColor.from_string('202D2A')
    st.paragraph_format.space_after=Pt(7);st.paragraph_format.line_spacing=1.12
    if sn.startswith('Heading'):st.paragraph_format.keep_with_next=True;st.paragraph_format.space_before=Pt(15)
doc.styles['Normal'].paragraph_format.widow_control=True
doc.styles['Heading 1'].paragraph_format.page_break_before=False
doc.core_properties.title='TRST6 — Afinador y metrónomo para guitarra';doc.core_properties.author='Lorenzo Napoli'
doc.core_properties.subject='Memoria de diseño de producto';doc.core_properties.language='es-AR'
lang=OxmlElement('w:lang');lang.set(qn('w:val'),'es-AR');doc.styles['Normal'].element.get_or_add_rPr().append(lang)
footer=sec.footer.paragraphs[0];footer.alignment=2
r=footer.add_run();r.font.size=Pt(9)
fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');r._r.addnext(fld)
def bookmark(p,name):
    b=OxmlElement('w:bookmarkStart');b.set(qn('w:id'),str(bookmark.i));b.set(qn('w:name'),name);p._p.insert(0,b)
    e=OxmlElement('w:bookmarkEnd');e.set(qn('w:id'),str(bookmark.i));p._p.append(e);bookmark.i+=1
bookmark.i=1
def link(p,label,url):
    h=OxmlElement('w:hyperlink');h.set(qn('r:id'),p.part.relate_to(url,RT.HYPERLINK,is_external=True))
    r=OxmlElement('w:r');pr=OxmlElement('w:rPr');c=OxmlElement('w:color');c.set(qn('w:val'),'26665B');pr.append(c);r.append(pr)
    t=OxmlElement('w:t');t.text=label;r.append(t);h.append(r);p._p.append(h)
def add_text(p,text):
    for token in re.split(r'(\[[^\]]+\])',text):
        if token.startswith('['):
            found=re.findall(r'D-([A-Za-z0-9_]+)|\b(B1)\b',token)
            if found:
                p.add_run('[')
                for j,(key,b1) in enumerate(found):
                    if j:p.add_run(', ')
                    url='https://www.korg.com/ar/products/tuners/tmr_50/page_2.php' if b1 else src.get(key,{}).get('url')
                    label='B1' if b1 else 'D-'+key
                    if url:link(p,label,url)
                    else:p.add_run(label)
                p.add_run(']');continue
        p.add_run(token)
for kind,data in blocks:
    if kind=='cover':
        p=doc.add_paragraph();p.paragraph_format.space_before=Pt(90)
        doc.add_paragraph(data[0],'Title')
        p=doc.add_paragraph(data[1]);p.runs[0].font.size=Pt(23);p.runs[0].font.name='Georgia'
        p=doc.add_paragraph(data[2]);p.paragraph_format.space_after=Pt(90)
        for t in data[3:]:doc.add_paragraph(t)
        doc.add_page_break()
    elif kind=='toc':
        doc.add_paragraph('Contenido','Title').runs[0].font.size=Pt(24)
        start=doc.add_paragraph('');r=start.add_run();fc=OxmlElement('w:fldChar');fc.set(qn('w:fldCharType'),'begin');r._r.append(fc)
        ins=OxmlElement('w:instrText');ins.set(qn('xml:space'),'preserve');ins.text=' TOC \\o "1-1" \\h \\z \\u ';r._r.append(ins)
        f=OxmlElement('w:fldChar');f.set(qn('w:fldCharType'),'separate');r._r.append(f)
        for k,d in blocks:
            if k=='h1':doc.add_paragraph(d,'TOC 1')
        p=doc.add_paragraph();f=OxmlElement('w:fldChar');f.set(qn('w:fldCharType'),'end');p.add_run()._r.append(f)
        doc.add_page_break()
    elif kind in ('h1','h2'):
        p=doc.add_paragraph(data,'Heading 1' if kind=='h1' else 'Heading 2')
        if kind=='h1':bookmark(p,'cap_'+data.split('.')[0])
    elif kind in ('p','caption'):add_text(doc.add_paragraph(style='Caption' if kind=='caption' else 'Normal'),data)
    elif kind=='link':link(doc.add_paragraph(),*data)
    elif kind=='image':
        doc.add_picture(data,width=Mm(150));doc.paragraphs[-1].paragraph_format.keep_with_next=True
    elif kind=='table':
        tb=doc.add_table(rows=1,cols=len(data[0]));tb.autofit=False
        widths=([61,105] if len(data[0])==2 else [54,49,63]) if len(data[0])<4 else [45,40,40,41]
        if data is ptable:widths=[90,16,60]
        if data is catalog:widths=[38,58,70]
        for c,w in zip(tb.columns,widths):c.width=Mm(w)
        for ri,row in enumerate(data):
            cells=tb.rows[0].cells if ri==0 else tb.add_row().cells
            for ci,(cell,txt) in enumerate(zip(cells,row)):
                cell.width=Mm(widths[ci]);p=cell.paragraphs[0];p.paragraph_format.space_after=Pt(4);p.paragraph_format.space_before=Pt(4);p.paragraph_format.line_spacing=1.05
                add_text(p,txt)
                for r in p.runs:r.font.size=Pt(9);r.bold=ri==0
                tcPr=cell._tc.get_or_add_tcPr();shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'E4EDE8' if ri==0 else ('F4F5F2' if ri%2==0 else 'FFFFFF'));tcPr.append(shade)
            trPr=tb.rows[ri]._tr.get_or_add_trPr();keep=OxmlElement('w:cantSplit');trPr.append(keep)
            if ri==0:repeat=OxmlElement('w:tblHeader');trPr.append(repeat)
        doc.add_paragraph().paragraph_format.space_after=Pt(1)
settings=doc.settings.element;up=OxmlElement('w:updateFields');up.set(qn('w:val'),'true');settings.append(up)
doc.save(HERE/'TRST6_Informe_editable.docx')

# PDF de lectura compuesto directamente a partir de los mismos bloques.
for name,file in [('Body','calibri.ttf'),('BodyB','calibrib.ttf'),('Display','georgia.ttf'),('DisplayB','georgiab.ttf')]:pdfmetrics.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/file)))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='BodyB',italic='Body',boldItalic='BodyB')
styles={
'p':ParagraphStyle('p',fontName='Body',fontSize=10.8,leading=14.2,spaceAfter=7,textColor=HexColor('#202D2A'),allowWidows=0,allowOrphans=0),
'h1':ParagraphStyle('h1',fontName='Display',fontSize=18,leading=23,spaceBefore=17,spaceAfter=10,keepWithNext=True,textColor=HexColor('#203B34')),
'h2':ParagraphStyle('h2',fontName='BodyB',fontSize=12,leading=15,spaceBefore=10,spaceAfter=6,keepWithNext=True),
'cell':ParagraphStyle('cell',fontName='Body',fontSize=9,leading=11.5,spaceAfter=0,wordWrap='LTR'),
'head':ParagraphStyle('head',fontName='BodyB',fontSize=9,leading=11.5),
'caption':ParagraphStyle('caption',fontName='Body',fontSize=9,leading=12,spaceAfter=10,textColor=HexColor('#53615B')),
}
class Report(BaseDocTemplate):
    def afterFlowable(self,f):
        if isinstance(f,Paragraph) and f.style.name=='h1':
            title=f.getPlainText();key='cap_'+title.split('.')[0]
            self.canv.bookmarkPage(key);self.canv.addOutlineEntry(title,key,0,False);self.notify('TOCEntry',(0,title,self.page,key))
def page(c,d):
    if d.page>1:
        c.setFont('Body',9);c.setFillColor(HexColor('#53615B'));c.drawRightString(188*mm,11*mm,str(d.page))
pdf=Report(str(HERE/'TRST6_Informe.pdf'),pagesize=(210*mm,297*mm),leftMargin=22*mm,rightMargin=22*mm,topMargin=21*mm,bottomMargin=20*mm,title='TRST6 — Afinador y metrónomo para guitarra',author='Lorenzo Napoli')
pdf.addPageTemplates(PageTemplate(id='main',frames=[Frame(22*mm,20*mm,166*mm,256*mm,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=page))
story=[]
def P(t,style='p'):return Paragraph(html.escape(t).replace('\n','<br/>'),styles[style])
for kind,data in blocks:
    if kind=='cover':
        story+=[Spacer(1,34*mm),Paragraph(data[0],ParagraphStyle('brand',fontName='DisplayB',fontSize=54,leading=64,textColor=HexColor('#203B34'))),Spacer(1,7*mm),Paragraph(data[1],ParagraphStyle('sub',fontName='Display',fontSize=23,leading=30)),Spacer(1,10*mm),P(data[2]),Spacer(1,40*mm)]
        story += [P(t) for t in data[3:]];story.append(PageBreak())
    elif kind=='toc':
        story.append(Paragraph('Contenido',ParagraphStyle('contents',fontName='Display',fontSize=24,leading=30,spaceAfter=18)))
        toc=TableOfContents();toc.levelStyles=[ParagraphStyle('toc',fontName='Body',fontSize=11,leading=19,spaceBefore=2)];story.extend([toc,PageBreak()])
    elif kind in ('p','h1','h2','caption'):story.append(P(data,kind))
    elif kind=='image':
        from PIL import Image as PILImage
        with PILImage.open(data) as im:w,h=im.size
        story.append(Image(data,width=145*mm,height=145*mm*h/w))
    elif kind=='link':story.append(Paragraph('<link href="'+html.escape(data[1],quote=True)+'" color="#26665B">'+html.escape(data[0])+'</link>',styles['caption']))
    elif kind=='table':
        n=len(data[0]);widths=([61,105] if n==2 else [54,49,63]) if n<4 else [45,40,40,41]
        if data is ptable:widths=[90,16,60]
        if data is catalog:widths=[38,58,70]
        rows=[[P(t,'head' if ri==0 else 'cell') for t in row] for ri,row in enumerate(data)]
        t=Table(rows,colWidths=[w*mm for w in widths],repeatRows=1,hAlign='LEFT')
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),HexColor('#E4EDE8')),('ROWBACKGROUNDS',(0,1),(-1,-1),[white,HexColor('#F4F5F2')]),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LINEBELOW',(0,0),(-1,0),.5,HexColor('#9BAFA6'))]))
        story.extend([t,Spacer(1,9)])
pdf.multiBuild(story)
(HERE/'Cobertura_documental.json').write_text(json.dumps({'referencias_cubiertas':coverage,'cantidad':len(coverage),'piezas_reales_en_tabla':sum(len(x) for x in pg.values()),'reservas_excluidas':sum(x['Tipo']=='reserva' for x in pieces),'imagen_cerrada':1,'pdf':'Composición directa desde el manuscrito; no conversión del DOCX','fuentes':sources},ensure_ascii=False,indent=2),encoding='utf-8')
print('Generados DOCX y PDF. Referencias cubiertas:',len(coverage))
