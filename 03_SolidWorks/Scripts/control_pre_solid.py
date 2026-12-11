from pathlib import Path
import json,hashlib,re,csv
root=Path(__file__).resolve().parents[2];d=root/'03_SolidWorks/Integracion_R07';items=json.loads((d/'Indice.json').read_text(encoding='utf8'))
issues=[];checks=[];seen=set()
for x in items:
 name=x['pieza'];p=root/x['archivo'];src=root/x['origen'];b=x['caja_mm']
 if name in seen:issues.append('nombre duplicado: '+name)
 seen.add(name)
 if not p.is_file() or p.stat().st_size<100:issues.append('STEP individual ausente o vacío: '+name)
 if not src.is_file():issues.append('origen ausente: '+str(src))
 if len(b)!=6 or any(b[i+3]<=b[i] for i in range(3)):issues.append('caja inválida: '+name)
 if p.is_file():
  raw=p.read_bytes()
  if not raw.startswith(b'ISO-10303-21') or b'END-ISO-10303-21' not in raw[-80:]:issues.append('cabecera/cierre STEP: '+name)
checks.extend([f'{len(items)} piezas indexadas',f'{sum(x["tipo"]=="reserva" for x in items)} reservas',f'{len(seen)} nombres únicos'])
for key,fragment in [('R01_base','Mazos/R01_base_R06_cables.step'),('S02_capuchon','SW1_R05/S02_R05_OFF.step'),('K1_MODO','Teclas_7mm/K1_MODO.step')]:
 x=next((x for x in items if x['pieza'].startswith(key)),None)
 if not x or fragment not in x['origen']:issues.append('sustitución incorrecta: '+key)
 else:checks.append(key+' -> '+x['origen'])
assembly=d/'TRST6_conjunto_referencia.step'
if not assembly.is_file() or assembly.stat().st_size<100000:issues.append('conjunto ausente/vacío')
else:
 raw=assembly.read_bytes()
 if not raw.startswith(b'ISO-10303-21') or b'END-ISO-10303-21' not in raw[-80:]:issues.append('conjunto STEP incompleto')
 checks.append('conjunto '+str(round(len(raw)/1024/1024,2))+' MiB')
for name in ['A01_placa_principal','B01_placa_jack','D01_OLED_2_42','P01_parlante_CMS2207','B02_jack_NMJ4HFD2','S01_cuerpo_fijo','S01_actuador_OFF']:
 if name not in seen:issues.append('pieza fundamental ausente: '+name)
record={'resultado':'APTO COMO REFERENCIA' if not issues else 'REVISAR','comprobaciones':checks,'incidencias':issues,'sha256_conjunto':hashlib.sha256(assembly.read_bytes()).hexdigest(),'no_validado':['PCB pobladas exportadas de Altium','tolerancias comerciales','relaciones nativas de SolidWorks','diámetro real del cable OLED']}
(d/'CONTROL_PRE_SOLID.json').write_text(json.dumps(record,indent=2,ensure_ascii=False),encoding='utf8')
print(record['resultado'],len(items),'piezas',len(issues),'incidencias')
