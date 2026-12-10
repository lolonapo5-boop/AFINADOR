from pathlib import Path
import csv,re,collections
root=Path(__file__).resolve().parent
o=root/'output'
e=o/'TRST6_R03/Electronica'
m=o/'TRST6_R04'
def rows(name):
 with (e/(name+'.tsv')).open(encoding='utf-8-sig') as f:return list(csv.reader(f,delimiter='\t'))[1:]
names={p.stem for p in (m/'Piezas').glob('*.step')}
assert len(names)==73
for f in ['cerrado','abierto65']:
 t=(m/('TRST6_R04_'+f+'.step')).read_bytes()
 a=re.findall(rb"PRODUCT\('([^']+)'",t)
 assert all(a.count(n.encode())==1 for n in names)
 print(f,len(names),'nombres individuales presentes')
for b in 'AB':
 bom=[r for r in rows('BOM_Altium') if r[0]==b]
 pins=[r for r in rows('Pines') if r[0]==b]
 t=(e/('PCB_'+b+'.NET')).read_text(encoding='utf-8-sig').splitlines()
 assert sorted(r[2] for r in bom)==sorted(t[i+1] for i,x in enumerate(t) if x=='[')
 net=[]
 for i,x in enumerate(t):
  if x=='(':net.extend((p,t[i+1]) for p in t[i+2:t.index(')',i)])
 expected=[(r[2]+'-'+r[3],r[6]) for r in pins if r[6]!='NC']
 print(b,len(bom),'referencias',len(pins),'pines',len(net),'conectados',len(set(x[1] for x in net)),'redes',collections.Counter(r[4] for r in bom))
 assert sorted(net)==sorted(expected),list(set(net)^set(expected))[:6]
 assert len(pins)==len(set((r[2],r[3]) for r in pins))
print('Coincidencia documental. No reemplaza ERC, DRC ni la prueba de montaje.')
