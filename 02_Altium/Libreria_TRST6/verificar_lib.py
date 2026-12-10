from pathlib import Path
import csv,zlib,re,olefile,hashlib,struct
d=Path(__file__).resolve().parent
refs=list(csv.DictReader((d/'Indice.csv').open(encoding='utf-8-sig'),delimiter=';'))
assert len(refs)==len(set(r['Ref'] for r in refs))==106
files=re.findall('DocumentPath=(.+)',(d/'TRST6.LibPkg').read_text())
assert len(files)==15 and all((d/f).is_file() for f in files)
sch=olefile.OleFileIO(d/'TRST6.SchLib')
def records(b):
 while b:
  n=int.from_bytes(b[:3],'little');assert len(b)>=4+n
  yield b[3],b[4:4+n]
  b=b[4+n:]
checks=0;models=set()
for r in refs:
 name=r['Simbolo'];fp=r['Footprint']
 comp=sch.openstream(name+'/Data').read()
 assert ('|MODELNAME='+fp+'|').encode() in comp
 pins=[]
 for flag,b in records(comp):
  if flag and b[0]==2:
   j=26+b[12];j+=1+b[j];pins.append(b[j+1:j+1+b[j]].decode())
 with olefile.OleFileIO(d/'Huellas'/r['PcbLib']) as o:
  b=o.openstream(fp+'/Data').read()
  pads=[x.decode() for x in re.findall(rb'\x02[\x02-\x08]\0\0\0[\x01-\x07]([\x20-\x7e]{1,7}?)\x01\0\0\0\0',b)]
  assert sorted(pins)==sorted(pads) and len(pins)>0,(name,pins,pads)
  checks+=len(pins)
  if fp in models or fp=='PIN_CABLE_0.7':continue
  meta=list(records(o.openstream('Library/Models/Data').read()))
  ids=re.findall(rb'\|MODELID=([^|]+)',b);assert ids,fp
  for mid in ids:
   i=next(i for i,(_,t) in enumerate(meta) if b'ID='+mid+b'|' in t)
   raw=zlib.decompress(o.openstream('Library/Models/'+str(i)).read())
   assert b'ISO-10303-21' in raw[:1000],fp
  models.add(fp)
print('Referencias',len(refs),'Simbolos',len({r['Simbolo'] for r in refs}),'Pines',checks,'Huellas',len({r['Footprint'] for r in refs}),'Huellas con STEP',len(models))
