"""Recopila documentación sin modificar bibliotecas ni archivos CAD."""
from pathlib import Path
import json, shutil, urllib.request, concurrent.futures
ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent
DEST=OUT/'Datasheets'; DEST.mkdir(exist_ok=True)
S=[]
def add(id,title,url,local=None):
    S.append(dict(id=id,title=title,url=url,local=local))
add('STM32','STMicroelectronics — STM32F401xB/xC','https://www.st.com/resource/en/datasheet/stm32f401cc.pdf','output/TRST6_R03/Referencias/STM32.pdf')
add('TPS63031','Texas Instruments — TPS63030/TPS63031','https://www.ti.com/lit/ds/symlink/tps63031.pdf','output/TRST6_R03/Referencias/TPS63031.pdf')
add('TLV9062','Texas Instruments — TLV906x','https://www.ti.com/lit/ds/symlink/tlv9062.pdf','output/TRST6_R03/Referencias/TLV9062.pdf')
add('TPA2005D1','Texas Instruments — TPA2005D1','https://www.ti.com/lit/ds/symlink/tpa2005d1.pdf','output/TRST6_R03/Referencias/TPA2005D1.pdf')
add('SW1','C&K — Serie JS','https://www.mouser.com/datasheet/2/60/js-1382693.pdf','output/TRST6/Fuentes/JS.pdf')
add('MIC','CUI Devices — CMC-9745-44P',None,'output/TRST6/Fuentes/MIC.pdf')
add('SPK','CUI Devices — CMS-2207-18SP',None,'output/TRST6/Fuentes/SPK.pdf')
add('JACK','Neutrik — NMJ4HFD2',None,'output/TRST6/Fuentes/Jack.pdf')
add('AAA','Keystone — Battery spring & button contacts',None,'output/TRST6/Fuentes/AAA.pdf')
add('OLED','Waveshare — OLED 2,42 pulgadas, SKU 25742','https://www.waveshare.com/product/2.42inch-oled-module.htm','output/TRST6/Fuentes/OLED_25742.pdf')
add('RMCF','Stackpole — Serie RMC/RMCF','https://www.seielect.com/catalog/SEI-RMC.pdf')
add('Q1','Vishay — Si2333CDS','https://www.vishay.com/docs/68717/si2333cd.pdf')
add('F1','Bel — Serie 0ZCH','https://www.belfuse.com/media/datasheets/products/circuit-protection/ds-cp-0zch-series.pdf')
add('L1','Murata — 1269AS-H','https://docs.rs-online.com/1275/A700000008206383.pdf')
add('JST_PH','JST — Serie PH','https://www.jst-mfg.com/product/pdf/eng/ePH.pdf')
add('MOLEX2','Molex — 53398-0271','https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/533/53398/533980271_sd.pdf')
add('MOLEX3','Molex — 53398-0371','https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/533/53398/533980371_sd.pdf')
add('BAV199','Infineon — BAV199','https://www.infineon.com/assets/row/public/documents/24/49/infineon-bav199series-ds-en.pdf')
add('MLA','Littelfuse — Serie MLA','https://www.littelfuse.com/assetdocs/littelfuse_varistor_mla_datasheet.pdf?assetguid=7092c93f-7453-48dd-8345-d10368b54a20')
add('YAGEO','Yageo — Serie RC_L','https://datasheet.lcsc.com/datasheet/pdf/b426be3ce22c6de3e0c3a2248e49159e.pdf')
add('NDK','NDK — NX8045GB','https://www.ndk.com/images/products/catalog/c_NX8045GB_j.pdf')
add('MURATA104','Murata — GCM188R71H104KA57D','https://www.farnell.com/datasheets/4153200.pdf')
add('SAMSUNG','Samsung — CL10B224KB8VPNC','https://www1.futureelectronics.com/doc/Samsung%20Electro-Mechanics/CL10B224KB8VPNC.pdf')
for part in ['C2012X5R1C106K085AC','C1608X7R1E105K080AB','C1608X7R2A102K080AA']:
    add(part,'TDK — '+part,'https://product.tdk.com/en/system/files?file=dam%2Fdoc%2Fproduct%2Fcapacitor%2Fceramic%2Fmlcc%2Fcharasheet%2F'+part.lower()+'.pdf')
def fetch(s):
    p=DEST/(s['id']+'.pdf')
    try:
        if s['local']: shutil.copy2(ROOT/s['local'],p)
        elif not p.exists():
            req=urllib.request.Request(s['url'],headers={'User-Agent':'Mozilla/5.0'})
            data=urllib.request.urlopen(req,timeout=25).read()
            if not data.startswith(b'%PDF'): raise ValueError('El servidor no entregó un PDF')
            p.write_bytes(data)
        if not p.read_bytes().startswith(b'%PDF'): raise ValueError('PDF no válido')
        s['archivo']='Datasheets/'+p.name; s['estado']='PDF incorporado'
    except Exception as e:
        s['archivo']=None;s['estado']='Enlace de consulta; descarga no disponible';s['error']=str(e)
    return s
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex: S=list(ex.map(fetch,S))
(OUT/'Fuentes.json').write_text(json.dumps(S,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps([{k:s.get(k) for k in ['id','estado','error']} for s in S],ensure_ascii=False))
