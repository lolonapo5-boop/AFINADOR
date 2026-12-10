"""Windows · Python 3, olefile, pywin32. Preparar antes de rutear, con los PCB cerrados."""
import csv,re,struct,shutil,tempfile,sys,itertools
from pathlib import Path
import olefile
root=Path(__file__).resolve().parents[1]
I=lambda x:struct.pack('<I',x)
def blocks(b,n=1,prefix=0):
 i=0
 while i<len(b):
  h=b[i:i+prefix];i+=prefix;z=[]
  for j in range(n):
   l=int.from_bytes(b[i:i+4],'little');i+=4;z.append(b[i:i+l]);i+=l
  yield h,z
 assert i==len(b)
def pack(seq):return b''.join(h+b''.join(I(len(s))+s for s in z) for h,z in seq)
def val(s,k):return re.search(rb'\|'+k+rb'=([^|\0]*)',s)[1].decode('latin1')
def write(path,changed):
 import pythoncom
 o=pythoncom.StgOpenStorage(str(path),None,18)
 for k,v in changed.items():
  a,b=k.split('/');folder=o.OpenStorage(a,None,18);st=folder.OpenStream(b,None,18);st.SetSize(len(v));st.Write(v);st.Commit(0);st=None;folder.Commit(0);folder=None
 o.Commit(0)
def process(path,board,edit):
 with olefile.OleFileIO(path) as o:
  get=lambda k:o.openstream(k+'6/Data').read()
  comp=[val(s,b'SOURCEDESIGNATOR') for _,(s,) in blocks(get('Components'))]
  nets=[val(s,b'NAME') for _,(s,) in blocks(get('Nets'))]
  pads=list(blocks(get('Pads'),6,1));rules=list(blocks(get('Rules'),1,2));texts=list(blocks(get('Texts'),2,1))
  assert not edit or not any(z[0][0] in (1,32) and z[0][3:5]!=b'\xff\xff' for h,z in blocks(get('Tracks'),1,1))
  outline=[round(float(x)*.0254-50,3) for x in re.findall(rb'\|V[XY]\d+=([0-9.]+)mil',get('Board'))]
 print(board,'outline',outline[:14])
 exp={r['Ref']+'.'+r['Pad AD']:r['Red'] for r in csv.DictReader((root/'A/SW1_R05/Pines.tsv').open(encoding='utf-8-sig'),delimiter='\t') if r['PCB']==board}
 actual={};seen=set();out=[];boxes=[]
 for h,z in pads:
  s=z[4];net,_,c=struct.unpack_from('<HHH',s,3);x,y,w,l,_,_,_,_,dr=[v*.00000254 for v in struct.unpack_from('<9i',s,13)]
  x-=50;y-=50;angle=struct.unpack_from('<d',s,52)[0]
  if round(angle/90)%2:w,l=l,w
  name=z[0][1:].decode()
  if c==65535:
   key=tuple(round(v,3) for v in (x,y,dr));assert not s[60]
   if key in seen:
    assert edit;continue
   seen.add(key)
  out.append((h,z))
  key=('Free' if c==65535 else comp[c])+'.'+name
  if c!=65535 and name:
   if edit and exp[key]!='NC':
    assert net in (65535,nets.index(exp[key]))
    net=nets.index(exp[key]);z[4]=s[:3]+struct.pack('<H',net)+s[5:]
   assert key not in actual;actual[key]=nets[net] if net!=65535 else 'NC'
  boxes.append((key,x,y,w,l,s[0],net))

 assert actual==exp, list(set(actual.items())^set(exp.items()))[:5]
 assert len(seen)==(9 if board=='A' else 2)
 gaps=[]
 for a,b in itertools.combinations(boxes,2):
  if a[5]!=b[5] and 74 not in (a[5],b[5]):continue
  if a[6]==b[6]!=65535:continue
  gap=sum(max(0,abs(a[i]-b[i])-(a[i+2]+b[i+2])/2)**2 for i in (1,2))**.5
  gaps.append((round(gap,4),a[0],b[0]))
 print(len(comp),'refs',len(actual),'pins',len(nets),'nets',len(out),'pads',len(seen),'NPTH libres',sorted(gaps)[:3])
 if not edit:return
 for h,z in rules:
  s=z[0];n=val(s,b'NAME')
  if n=='Width':s=s.replace(b'MINLIMIT=10mil',b'MINLIMIT=6mil').replace(b'MAXLIMIT=10mil',b'MAXLIMIT=40mil')
  if n=='Clearance':s=s.replace(b'=10mil',b'=6mil')
  if n=='RoutingVias':s=s.replace(b'28mil',b'12mil').replace(b'50mil',b'24mil')
  if n=='HoleSize':s=s.replace(b'MAXLIMIT=100mil',b'MAXLIMIT=120mil')
  z[0]=s
 for h,z in texts:
  if z[1]!=b'\x01.':continue
  t=bytearray(z[0]);ref=comp[int.from_bytes(t[7:9],'little')]
  if ref in ('U3','U4','J2'):
   x,y={'U3':(26.6,26.8),'U4':(42.6,37.8),'J2':(77.9,58)}[ref]
   struct.pack_into('<ii',t,13,round((50+x)/.00000254),round((50+y)/.00000254));z[0]=bytes(t)
 write(path,{'Rules6/Data':pack(rules),'Pads6/Data':pack(out),'Pads6/Header':I(len(out)),'Texts6/Data':pack(texts)})
for board in 'AB':
 p=next((root/board).glob('TRST6_*.PcbDoc'))
 if '--apply' in sys.argv:
  with tempfile.TemporaryDirectory(dir=p.parent) as td:
   tmp=Path(td)/p.name;shutil.copy2(p,tmp);process(tmp,board,True);process(tmp,board,False);tmp.replace(p)
 else:process(p,board,False)

