"""Actualizar solo el STEP de SW1 y su asociacion; requiere olefile y pywin32.
Idempotente. No regenera pads, redes ni placement. Cerrar Altium previamente.
"""
from pathlib import Path
import olefile,struct,zlib,re,pythoncom,hashlib
ROOT=Path(__file__).resolve().parents[2]
I=lambda x:struct.pack('<I',x)
ID=b'{E3E19302-CF6A-4854-ACB2-D26FC6D58B01}'
raw=(ROOT/'02_Altium/Libreria_TRST6/STEP/SW1.step').read_bytes()
crc=zlib.crc32(raw)
def records(b,p=0):
 while b:
  n=int.from_bytes(b[p:p+4],'little');yield b[:p],b[p+4:p+4+n];b=b[p+4+n:]
def pack(rs):return b''.join(h+I(len(s))+s for h,s in rs)
def sub(t,k,v):
 p=rb'(?i)(\|?'+re.escape(k)+rb'=)[^|\0]*'
 assert re.search(p,t),k
 return re.sub(p,lambda m:m[1]+v,t)
def body(s,x,y):
 n=int.from_bytes(s[18:22],'little');t=s[22:22+n]
 for k,v in [(b'MODELID',ID),(b'MODEL.EMBED',b'TRUE'),(b'MODEL.NAME',b'SW1.step'),(b'MODEL.CHECKSUM',str(crc).encode()),(b'MODEL.MODELTYPE',b'1'),(b'MODEL.2D.X',f'{x/.0254:.6f}mil'.encode()),(b'MODEL.2D.Y',f'{y/.0254:.6f}mil'.encode()),(b'MODEL.3D.ROTX',b'0.000'),(b'MODEL.3D.ROTY',b'0.000'),(b'MODEL.3D.ROTZ',b'0.000'),(b'MODEL.3D.DZ',b'0mil')]:t=sub(t,k,v)
 t=re.sub(rb'\|MODEL.EXTRUDED.[^=|]+=[^|\0]*',b'',t)
 poly=struct.pack('<I8d',4,*[q/.00000254 for q in (x-4.5,y-3.65,x+4.5,y-3.65,x+4.5,y+3.25,x-4.5,y+3.25)])
 return s[:18]+I(len(t))+t+poly

def edit(path,board):
 with olefile.OleFileIO(path) as o:d={'/'.join(p):o.openstream(p).read() for p in o.listdir()}
 before=d.copy();prefix='' if board else 'Library/'
 rs=list(records(d[prefix+'Models/Data']))
 meta=b'EMBED=TRUE|MODELSOURCE=Undefined|ID='+ID+b'|ROTX=0.000|ROTY=0.000|ROTZ=0.000|DZ=0|CHECKSUM='+str(struct.unpack('<i',I(crc))[0]).encode()+b'|NAME=SW1.step\0'
 matches=[i for i,(_,s) in enumerate(rs) if b'|NAME=SW1.step' in s]
 assert len(matches)<=1
 idx=matches[0] if matches else len(rs)
 if matches:rs[idx]=(b'',meta)
 else:rs.append((b'',meta))
 d[prefix+'Models/Data']=pack(rs);d[prefix+'Models/Header']=I(len(rs));d[prefix+'Models/'+str(idx)]=zlib.compress(raw)
 if board:
  cs=[re.search(rb'\|SOURCEDESIGNATOR=([^|\0]+)',s)[1] for _,s in records(d['Components6/Data'])];ci=cs.index(b'SW1')
  for k in ['ComponentBodies6/Data','ShapeBasedComponentBodies6/Data']:
   out=[];count=0
   for h,s in records(d[k],1):
    if int.from_bytes(s[7:9],'little')==ci:s=body(s,152,115.25);count+=1
    out.append((h,s))
   assert count==1,(k,count);d[k]=pack(out)
 else:
  k='JS102011SAQN_TR/Data';b=d[k];i=5+b[4]
  while b[i]==2:
   i+=1
   for _ in range(6):n=int.from_bytes(b[i:i+4],'little');i+=4+n
  assert b[i]==12
  rs=list(records(b[i:],1));assert len(rs)==1
  d[k]=b[:i]+pack([(rs[0][0],body(rs[0][1],0,0))])
 changed={k for k in d if d[k]!=before.get(k)}
 tmp=path.with_suffix('.sw1tmp');doc=pythoncom.StgCreateDocfile(str(tmp),0x1012,0);folders={'':doc}
 for k,b in d.items():
  parent=''
  for name in k.split('/')[:-1]:
   nxt=(parent+'/'+name).strip('/')
   if nxt not in folders:folders[nxt]=folders[parent].CreateStorage(name,0x1012,0,0)
   parent=nxt
  st=folders[parent].CreateStream(k.split('/')[-1],0x1012,0,0);st.Write(b);st=None
 for k in reversed(folders):folders[k].Commit(0)
 folders.clear();doc=None
 with olefile.OleFileIO(tmp) as o:
  for k,b in before.items():
   if k not in changed:assert o.openstream(k).read()==b,k
  assert zlib.decompress(o.openstream(prefix+'Models/'+str(idx)).read())==raw
 tmp.replace(path);print(path.name,sorted(changed))
edit(ROOT/'02_Altium/Libreria_TRST6/Huellas/TRST6_Local.PcbLib',False)
edit(ROOT/'02_Altium/A/TRST6_Main.PcbDoc',True)
