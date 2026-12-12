from pathlib import Path
from zipfile import ZipFile
import json,re
from lxml import etree
import pypdfium2 as pdfium
base=Path(__file__).resolve().parent
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with ZipFile(base/'TRST6_Informe_editable.docx') as z:
    assert z.testzip() is None
    xml=etree.fromstring(z.read('word/document.xml'))
    text=' '.join(xml.xpath('//w:t/text()',namespaces=ns))
    assert '{{' not in text
    heads=xml.xpath('//w:p[w:pPr/w:pStyle[@w:val="Heading1"]]',namespaces=ns)
    assert len(heads)==18,len(heads)
    assert len([n for n in z.namelist() if n.startswith('word/media/')])==1
    assert 'TOC ' in z.read('word/document.xml').decode()
cov=json.loads((base/'Cobertura_documental.json').read_text(encoding='utf-8'))
assert cov['cantidad']==106 and len(set(cov['referencias_cubiertas']))==106
pdf=pdfium.PdfDocument(base/'TRST6_Informe.pdf')
pt='\n'.join(p.get_textpage().get_text_range() for p in pdf)
assert pt.count('Figura 1.')==1
assert '{{' not in pt
for ref in ['C14','C19','SW1','STM32F401CCU6','TPA2005D1','CMS-2207-18SP']:
    assert ref in pt,ref
for p in (base/'Datasheets').glob('*.pdf'):
    assert p.read_bytes().startswith(b'%PDF')
    d=pdfium.PdfDocument(p);assert len(d)>0
print(json.dumps({'paginas_pdf':len(pdf),'capitulos_docx':len(heads),'referencias':cov['cantidad'],'imagenes_docx':1,'datasheets_pdf':len(list((base/'Datasheets').glob('*.pdf'))),'revision_visual_docx':'no disponible: falta motor de render'},ensure_ascii=True))
