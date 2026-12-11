from cad import *
import json
out=ROOT/'03_SolidWorks/SW1';out.mkdir(exist_ok=True)
# Nominal reference, not manufacturer-certified CAD. R05 front-to-peg datum retained.
fixed=rect(107.5,3.5,10.5,9,3.6,3.5)
for x in [108.6,115.4]:fixed=union(fixed,cyl(x,4.75,14,.4,.8))
for x in [109.5,112,114.5]:fixed=union(fixed,rect(x-.3,6.9,13.7,.6,1.5,.3))
act=rect(110.25,1.5,11.5,1.5,2,1.5)
save(out/'S01a_cuerpo_fijo.step',fixed);save(out/'S01b_actuador_OFF.step',act);save(out/'S01b_actuador_ON.step',move(act,2,0,0))
base=ROOT/'02_Altium/A/SW1_R05'
cap=read(base/'S02_R05_OFF.step')
checks=[]
for dx in [-.175,0,.5,1,1.5,2,2.175]:
 for name,a in [('actuador',move(act,dx,0,0)),('corredera',move(cap,dx,0,0))]:
  for k in ['F01','R01','R02','D01']:
   v=measure(BRepAlgoAPI_Common(a,part(k)).Shape());checks.append([name,dx,k,round(v,6)])
 for name,a in [('corredera/cuerpo',fixed),('corredera/actuador',move(act,dx,0,0))]:
  checks.append([name,dx,'S02',round(measure(BRepAlgoAPI_Common(move(cap,dx,0,0),a).Shape()),6)])
# PCB has the two intentional 0.9 holes; legacy bare A01 STEP omits them.
board=part('A01')
for x in [108.6,115.4]:board=cut(board,cyl(x,4.75,13,.45,4))
checks.append(['cuerpo',0,'A01_con_NPTH',round(measure(BRepAlgoAPI_Common(fixed,board).Shape()),6)])
(out/'Control.json').write_text(json.dumps(checks,indent=2))
assert all(abs(x[-1])<.001 for x in checks),[x for x in checks if x[-1]>.001]
# Altium local X=u-102, Y=v-65.25, Z outward from Top.
local=rot(move(group(fixed,act),-112,-4.75,-14),(0,0,0),(1,0,0),180)
save(ROOT/'02_Altium/Libreria_TRST6/STEP/SW1.step',local)
print('SW1: checks',len(checks),'sin penetraciones')
