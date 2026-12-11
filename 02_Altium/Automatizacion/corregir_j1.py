from pathlib import Path
exec((Path(__file__).parent/'preruteo.py').read_text().split('for board in')[0])
path=root/'A/TRST6_Main.PcbDoc'
with olefile.OleFileIO(path) as o:
 streams={k:o.openstream(k+'6/Data').read() for k in ['Components','Pads','Tracks','Texts','Arcs','ComponentBodies','ShapeBasedComponentBodies']}
rs=list(blocks(streams['Components']));names=[val(z[0],b'SOURCEDESIGNATOR') for _,z in rs];idx=names.index('J1')
x=float(val(rs[idx][1][0],b'X').replace('mil',''))*.0254-50
assert abs(x-119)<.001,x
delta=round(-19/.00000254)
def shift(s,p):struct.pack_into('<i',s,p,struct.unpack_from('<i',s,p)[0]+delta)
def tx(t,k):
 return re.sub(rb'(\|'+k+rb'=)([-0-9.]+)mil',lambda m:m[1]+('%.5f'%(float(m[2])-19/.0254)).encode()+b'mil',t)
rs[idx][1][0]=tx(rs[idx][1][0],b'X')
changed={'Components6/Data':pack(rs)}
for key,n in [('Pads',6),('Tracks',1),('Texts',2),('Arcs',1),('ComponentBodies',1),('ShapeBasedComponentBodies',1)]:
 rs=list(blocks(streams[key],n,1))
 for h,z in rs:
  j=4 if key=='Pads' else 0;s=bytearray(z[j])
  if int.from_bytes(s[7:9],'little')!=idx:continue
  if 'Bodies' not in key:
   shift(s,13)
   if key=='Tracks':shift(s,21)
  else:
   l=int.from_bytes(s[18:22],'little');t=tx(bytes(s[22:22+l]),b'MODEL.2D.X');tail=bytearray(s[22+l:])
   count=int.from_bytes(tail[:4],'little')
   assert len(tail)>=4+count*16
   for i in range(count):
    p=4+i*16;struct.pack_into('<d',tail,p,struct.unpack_from('<d',tail,p)[0]+delta)
   s=s[:18]+I(len(t))+t+tail
  z[j]=bytes(s)
 changed[key+'6/Data']=pack(rs)
write(path,changed)
print('J1 Top-view origin u100 v8, Bottom. Model, pads and artwork translated together.')
