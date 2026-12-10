import olefile,glob,json,sys,pathlib,re,struct,os
root=pathlib.Path('C:/BIBLIOTECA/AltiumLib')
db=json.load(open('tmp/TRST6E/lib.json',encoding='utf8'))
rows={r['Part Number']:r for ls in db.values() for r in ls}
def data(f,ref):
 with olefile.OleFileIO(root/f) as o:
  keys=[p for p in o.listdir() if len(p)==2 and p[1]=='Data' and p[0].lower()==ref.lower()]
  if not keys:raise ValueError((f,ref, [p for p in o.listdir() if len(p)==2 and p[1]=='Data']))
  return o.openstream(keys[0]).read(),len([p for p in o.listdir() if p[0]=='Library' and p[1]=='Models' and p[-1].isdigit()])
def pins(f,ref):
 b,_=data(f,ref);i=0;pins={}
 while i<len(b)-3:
  n=int.from_bytes(b[i:i+3],'little');flag=b[i+3];s=b[i+4:i+4+n];i+=4+n
  if flag and s[0]==2:
   j=26+s[12];name=s[j+1:j+1+s[j]].decode('latin1');j+=s[j]+1;pin=s[j+1:j+1+s[j]].decode('latin1')
   pins[pin]=name.strip()
 return pins
def pads(f,ref):
 b,steps=data(f,ref);pads={}
 for m in re.finditer(rb'\x02([\x02-\x08])\0\0\0([\x01-\x07])([\x20-\x7e]{1,7}?)\x01\0\0\0\0',b):
  i=m.end()
  for j in range(2):i+=4+int.from_bytes(b[i:i+4],'little')
  i+=4
  if i+48>len(b):continue
  pads[m[3].decode()]=[round(k*.00000254,3) for k in struct.unpack_from('<iiii',b,i+13)]+[round(struct.unpack_from('<i',b,i+37)[0]*.00000254,3)]
 return pads,steps
def extract(r):
 return pins(r['Library Path'],r['Library Ref']),pads(r['Footprint Path'],r['Footprint Ref'])
if __name__=='__main__':
 for n in sys.argv[1:]:
  try:
   if n.endswith('lib'):print(n,pins(str(next(root.rglob(n))),n[:-7]) if 'Sch' in n else pads(str(next(root.rglob(n))),n[:-7]))
   else:print(n,extract(rows[n]))
  except Exception as e:print(e)
