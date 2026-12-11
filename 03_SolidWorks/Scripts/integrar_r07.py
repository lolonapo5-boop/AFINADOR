from pathlib import Path
import sys,json,re
sys.path.insert(0,str(Path('03_SolidWorks/Scripts').resolve()))
from cad import *
from OCP.TopoDS import TopoDS_Iterator
root=Path('.');dst=root/'03_SolidWorks/Integracion_R07';pieces=dst/'Piezas';pieces.mkdir(parents=True,exist_ok=True)
source=root/'output/TRST6_R04/Piezas'
replacements={'R01_base.step':root/'03_SolidWorks/Mazos/R01_base_R06_cables.step','S02_capuchon_encendido.step':root/'02_Altium/A/SW1_R05/S02_R05_OFF.step'}
for i in range(1,7):
 for f in (root/'03_SolidWorks/Teclas_7mm').glob('*.step'):
  if f.name.startswith('K'+str(i)+'_'):replacements[next(source.glob('K'+str(i)+'_*.step')).name]=f
inputs=[]
for f in sorted(source.glob('*.step')):
 if f.name.startswith(('SW_K','S01_')):continue
 q=replacements.get(f.name,f)
 inputs.append((f.stem,q))
inputs.append(('S01_cuerpo_fijo',root/'03_SolidWorks/SW1/S01a_cuerpo_fijo.step'))
inputs.append(('S01_actuador_OFF',root/'03_SolidWorks/SW1/S01b_actuador_OFF.step'))
inputs.append(('J4_PHR2_reserva',root/'03_SolidWorks/Mazos/J4_PHR2_reserva_montada.step'))
for f in sorted((root/'03_SolidWorks/Mazos').glob('*_reserva.step')):inputs.append((f.stem,f))
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
manifest=[];writer=STEPControl_Writer()
for name,q in inputs:
 shape=read(q);b=bounds(shape);name=re.sub('[^A-Za-z0-9_-]','_',name)
 target=pieces/(name+'.step');save(target,shape);writer.Transfer(shape,STEPControl_AsIs)
 manifest.append({'pieza':name,'origen':str(q).replace('\\','/'),'archivo':str(target).replace('\\','/'),'caja_mm':b.tolist(),'tipo':'reserva' if 'reserva' in name else 'pieza'})
assert writer.Write(str(dst/'TRST6_conjunto_referencia.step'))==1
(dst/'Indice.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf8')
print('Piezas',len(manifest),'conjunto',dst/'TRST6_conjunto_referencia.step')
