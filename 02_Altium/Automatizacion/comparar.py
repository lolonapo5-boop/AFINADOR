"""Independently compare Altium compiled schematic and PCB audits to R05."""
from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parents[2]
with (ROOT/'02_Altium/A/SW1_R05/Pines.tsv').open(encoding='utf-8-sig') as f: pins=list(csv.DictReader(f,delimiter='\t'))
for board in ('A','B'):
    folder=ROOT/'02_Altium'/board
    expected={p['Ref']+'.'+p['Pad AD']:p['Red'] for p in pins if p['PCB']==board}
    compiled={}
    for line in (folder/'Netlist_compilada.txt').read_text().splitlines():
        key,net=line.split('=',1)
        if '.' in key: compiled[key]=net
    errors=[]
    for key,net in expected.items():
        got=compiled.get(key)
        if net=='NC':
            if got is not None and not got.startswith('Net'+key.replace('.','_')): errors.append((key,net,got))
        elif got!=net: errors.append((key,net,got))
    for key in compiled.keys()-expected.keys(): errors.append((key,'UNEXPECTED',compiled[key]))
    pcb={}
    for line in (folder/'PCB_audit.csv').read_text().splitlines():
        fields=line.split(';')
        if fields[0]=='PAD' and not fields[1].endswith('.'): pcb[fields[1]]=fields[2] or 'NC'
    pcb_errors=[(k,v,pcb.get(k)) for k,v in expected.items() if pcb.get(k)!=v]
    result=f'{board}: {len(expected)} pins; schematic discrepancies={len(errors)}; PCB discrepancies={len(pcb_errors)}\n'
    result+='\n'.join(map(str,errors+pcb_errors))
    (folder/'Comparacion_R05.txt').write_text(result,encoding='utf-8')
    print(result)
