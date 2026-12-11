"""Guardar trazabilidad de los resultados, sin modificar CAD."""
from pathlib import Path
import json,hashlib,csv,math,subprocess,sys
root=Path(__file__).resolve().parents[2];out=root/'03_SolidWorks/Mazos'
for name in ['Interferencias.json','Cruces_mazos.json']:assert json.loads((out/name).read_text())==[],name
sw=json.loads((root/'03_SolidWorks/SW1/Control.json').read_text());j4=json.loads((out/'J4_Control.json').read_text())
assert all(abs(r[-1])<.001 for r in sw+j4)
routes=json.loads((out/'Recorridos.json').read_text())['recorridos']
with (out/'Longitudes_nominales.csv').open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['Reserva','Radio_mm','Longitud_eje_mm','Nota'])
 for n,d in routes.items():w.writerow([n,d['radio'],round(sum(math.dist(a,b) for a,b in zip(d['puntos'],d['puntos'][1:])),2),'Sin colas, curvas definitivas ni holgura de servicio; no cortar a esta longitud'])
paths=[root/'02_Altium/A/TRST6_Main.PcbDoc',root/'02_Altium/B/TRST6_Jack.PcbDoc',root/'02_Altium/Libreria_TRST6/Huellas/TRST6_Local.PcbLib']
paths+=sorted((root/'03_SolidWorks').glob('**/*.step'))+sorted((root/'03_SolidWorks/Scripts').glob('*.py'))
paths+=[out/n for n in ['Recorridos.json','Interferencias.json','Cruces_mazos.json','J4_Control.json']]
record={'fecha':'2026-12-11','SW1_comprobaciones':len(sw),'J4_comprobaciones':len(j4),'reservas_de_cables':len(routes),'interferencias_reportadas':0,'limite':'Geometria nominal; no valida tolerancias, contactos comerciales, curvaturas ni todos los cuerpos de PCB pobladas','sha256':{str(p.relative_to(root)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}}
(out/'Validacion.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf8')
print('Validacion guardada:',len(sw),'SW1,',len(j4),'J4,',len(routes),'reservas; cero penetraciones reportadas.')
