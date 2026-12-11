from pathlib import Path
import olefile,struct,re,zlib,shutil,pythoncom,hashlib
root=Path(__file__).resolve().parents[2]
src=Path('C:/BIBLIOTECA/AltiumLib/PcbLibraries/Miscelaneos/TACT SWITCH.Pcblib')
dst=root/'02_Altium/Libreria_TRST6/Huellas/TACT SWITCH.Pcblib'
pcb=root/'02_Altium/A/TRST6_Main.PcbDoc'
I=lambda n:struct.pack('<I',n)
def records(b,prefix=0):
 while b:
  n=int.from_bytes(b[prefix:prefix+4],'little')
  yield b[:prefix],b[prefix+4:prefix+4+n]
  b=b[prefix+4+n:]
def pack(rs):return b''.join(h+I(len(s))+s for h,s in rs)
def sub(t,k,v):return re.sub(rb'(?i)(\|'+k+rb'=)[^|\x00]*',lambda m:m[1]+v,t)
o=olefile.OleFileIO(src);model=o.openstream('Library/Models/0').read();meta=list(records(o.openstream('Library/Models/Data').read()))[0][1];o.close()
o=olefile.OleFileIO(pcb);streams={'/'.join(p):o.openstream(p).read() for p in o.listdir()};o.close()
before={k:hashlib.sha256(v).hexdigest() for k,v in streams.items() if not k.startswith(('Models/','ComponentBodies6/','ShapeBasedComponentBodies6/'))}
ident=b'{873E0A24-996A-4BCA-988B-53B7DF47534D}'
old=b'{61C276A2-4933-4F85-B131-1952F7915AFE}'
for stream in ['ComponentBodies6/Data','ShapeBasedComponentBodies6/Data']:
 rs=[];count=0
 for h,s in records(streams[stream],1):
  if old in s:
   n=int.from_bytes(s[18:22],'little');t=s[22:22+n]
   for k,v in [(b'MODELID',ident),(b'MODEL.CHECKSUM',b'428297430'),(b'MODEL.EMBED',b'TRUE'),(b'MODEL.NAME',b'TACTSWITCH.step'),(b'MODEL.MODELTYPE',b'1'),(b'MODEL.3D.ROTZ',b'270.000'),(b'OVERALLHEIGHT',b'275.5906mil')]:t=sub(t,k,v)
   t=re.sub(rb'\|MODEL.EXTRUDED.[^=|]+=([^|\x00]*)',b'',t)
   if b'MODEL.MODELSOURCE=' not in t:t=t[:-1]+b'|MODEL.MODELSOURCE=Undefined\0'
   s=s[:18]+I(len(t))+t+s[22+n:];count+=1
  rs.append((h,s))
 assert count==6,(stream,count)
 streams[stream]=pack(rs)
num=int.from_bytes(streams['Models/Header'],'little')
streams['Models/'+str(num)]=model
streams['Models/Data']+=I(len(meta))+meta
streams['Models/Header']=I(num+1)
temp=pcb.with_suffix('.new')
doc=pythoncom.StgCreateDocfile(str(temp),0x1012,0);folders={'':doc}
for k,b in streams.items():
 path=''
 for name in k.split('/')[:-1]:
  nxt=(path+'/'+name).strip('/')
  if nxt not in folders:folders[nxt]=folders[path].CreateStorage(name,0x1012,0,0)
  path=nxt
 st=folders[path].CreateStream(k.split('/')[-1],0x1012,0,0);st.Write(b);st=None
for k in reversed(folders):folders[k].Commit(0)
folders.clear();doc=None
with olefile.OleFileIO(temp) as o:
 for k,h in before.items():assert hashlib.sha256(o.openstream(k).read()).hexdigest()==h,k
 assert zlib.decompress(o.openstream('Models/'+str(num)).read()).startswith(b'ISO-10303-21')
temp.replace(pcb);shutil.copy2(src,dst)
out=root/'03_SolidWorks/Teclas_7mm';out.mkdir(exist_ok=True)
(out/'TACTSWITCH_original.step').write_bytes(zlib.decompress(model))
print('6 cuerpos por dominio restaurados. Pads, redes y placement sin cambios.')
