from pathlib import Path
import re
from OCP.STEPControl import STEPControl_Reader
d=Path('output/TRST6_R04')
names=[l.split()[0] for l in Path('tmp/result4.txt').read_text().splitlines()[:73]]
for p in d.rglob('*.step'):
 t=p.read_bytes()
 roots=re.findall(rb"PRODUCT\('Open CASCADE STEP translator 7.7 (\d+)'",t)
 keys=names if p.parent==d else [p.stem]
 assert len(roots)==len(keys)
 lookup=dict(zip(roots,keys))
 t=re.sub(rb"Open CASCADE STEP translator 7\.7 (\d+)([.\d]*)'",lambda m:lookup[m[1]].encode()+m[2]+b"'",t)
 p.write_bytes(t)
for p in d.glob('*.step'):
 r=STEPControl_Reader();r.ReadFile(str(p));assert r.TransferRoots()==73;print(p,r.NbRootsForTransfer())
