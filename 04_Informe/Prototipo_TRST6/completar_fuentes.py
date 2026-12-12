"""Copias alternativas públicas de documentos de fabricante ya identificados."""
from pathlib import Path
import json, urllib.request, concurrent.futures
base=Path(__file__).resolve().parent
path=base/'Fuentes.json'; sources=json.loads(path.read_text(encoding='utf-8'))
alts={
'MOLEX2':'https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2025/06/C122410.pdf',
'MOLEX3':'https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2025/06/C122410.pdf',
'JST_PH':'https://www.mouser.com/catalog/specsheets/JST_1082024_B3H_PH_SM4_TB_LF_SN.pdf',
'C2012X5R1C106K085AC':'https://uploadcdn.oneyac.com/attachments/files/brand_pdf/tdkcorporation/C2012X5R1C106K085AC.pdf',
'C1608X7R1E105K080AB':'https://product.tdk.com/system/files/dam/doc/product/capacitor/ceramic/mlcc/charasheet/c1608x7r1e105k080ab.pdf',
'C1608X7R2A102K080AA':'https://datasheet.ciiva.com/15192/getdatasheetpartid-220754-15192067.pdf',
}
def run(s):
    if s['id']=='AAA':s['title']='Keystone — Battery spring & button contacts'
    if s['id'] in ('MIC','SPK'):s['title']=s['title'].replace('CUI Devices','Same Sky, antes CUI Devices')
    if s['id'] not in alts or s.get('archivo'):return s
    try:
        u=alts[s['id']];req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'});data=urllib.request.urlopen(req,timeout=25).read()
        if not data.startswith(b'%PDF'):raise ValueError('No es PDF')
        dest=base/'Datasheets'/(s['id']+'.pdf');dest.write_bytes(data)
        s.update(archivo='Datasheets/'+dest.name,estado='PDF incorporado',copia_url=u);s.pop('error',None)
    except Exception as e:s['error_alternativa']=str(e)
    return s
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:sources=list(ex.map(run,sources))
path.write_text(json.dumps(sources,ensure_ascii=False,indent=2),encoding='utf-8')
print([(s['id'],bool(s.get('archivo'))) for s in sources])
