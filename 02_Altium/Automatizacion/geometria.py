from pathlib import Path
import csv,re
root=Path(__file__).resolve().parents[2]
with (root/'02_Altium/A/SW1_R05/Pines.tsv').open(encoding='utf-8-sig') as f: pins=list(csv.DictReader(f,delimiter='\t'))
nets={p['Ref']+'.'+p['Pad AD']:p['Red'] for p in pins if p['PCB']=='A'}
segments=[]
for line in (root/'02_Altium/A/Pines_geometria.txt').read_text().splitlines():
    key,x,y,rot=line.split(';'); x,y=int(x)/10000,int(y)/10000; rot=int(rot)
    dx,dy=[(300,0),(0,300),(-300,0),(0,-300)][rot]
    if nets[key]=='NC':dx=dy=0
    segments.append((key,nets[key],min(x,x+dx),min(y,y+dy),max(x,x+dx),max(y,y+dy)))
for i,a in enumerate(segments):
    for b in segments[i+1:]:
        if a[1]==b[1]:continue
        if max(a[2],b[2])<=min(a[4],b[4]) and max(a[3],b[3])<=min(a[5],b[5]):print('SCH INTERSECTION',a,b)
path=root/'02_Altium/A/DRC_previo.html'
text=path.read_text(errors='replace')
text=re.sub('<[^>]+>',' ',text)
text=re.sub(r'[ \t]+',' ',text)
lines=[s.strip() for s in text.splitlines() if s.strip()]
(path.parent/'DRC_legible.txt').write_text('\n'.join(lines),encoding='utf-8')
print('\n'.join(lines[-120:]))
