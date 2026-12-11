from pathlib import Path
import olefile,struct
root=Path(__file__).resolve().parents[1]
exec((root/'Automatizacion/preruteo.py').read_text().split('for board in')[0])
def fix(path,stream,header,board=False):
 with olefile.OleFileIO(path) as o:
  data=o.openstream(stream).read()
  if board:
   names=[val(s,b'SOURCEDESIGNATOR') for _,(s,) in blocks(o.openstream('Components6/Data').read())];idx=names.index('U2');offset=0
  else:offset=5+data[4]
 result=[];count=0
 for h,z in blocks(data[offset:],6,1):
  s=bytearray(z[4]);n=z[0][1:].decode()
  if n.isdigit() and 1<=int(n)<=48 and (not board or int.from_bytes(s[7:9],'little')==idx):
   for p in (21,25,29,33,37,41):
    size=struct.unpack_from('<i',s,p)[0]*.00000254
    if abs(size-.75)<.001:struct.pack_into('<i',s,p,round(.55/.00000254))
   z[4]=bytes(s);count+=1
  result.append((h,z))
 assert count==48
 write(path,{stream:data[:offset]+pack(result)})
 print(path.name,count)
fix(root/'A/TRST6_Main.PcbDoc','Pads6/Data',None,True)
# library contains a 3D body after the pads, preserve tail
p=root/'Libreria_TRST6/Huellas/TRST6_Local.PcbLib'
with olefile.OleFileIO(p) as o:b=o.openstream('UFQFPN48_7X7_TR/Data').read()
i=5+b[4];start=i;out=[]
for _ in range(49):
 h=b[i:i+1];i+=1;z=[]
 for j in range(6):
  n=int.from_bytes(b[i:i+4],'little');z.append(b[i+4:i+4+n]);i+=4+n
 s=bytearray(z[4])
 if int(z[0][1:])<=48:
  for pos in (21,25,29,33,37,41):
   if abs(struct.unpack_from('<i',s,pos)[0]*.00000254-.75)<.001:struct.pack_into('<i',s,pos,round(.55/.00000254))
 z[4]=bytes(s);out.append((h,z))
write(p,{'UFQFPN48_7X7_TR/Data':b[:start]+pack(out)+b[i:]})
