from circuit import *
assert not warnings
def table(path,head,content):
 with open(path,'w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,delimiter='\t');w.writerow(head);w.writerows(content)
def val(x):return x['val'].replace('4u7F','4,7 µF').replace('3n3F','3,3 nF').replace('uF',' µF').replace('nF',' nF').replace('pF',' pF').replace('  ',' ')
def phys(ref,p):
 if ref in ['Q1','D1']:return {'1':'1','2':'3','3':'2'}[p]
 if ref in ['U1','U2','U5'] and pcs[ref]['pins'][p][0]=='EP':return 'EP'
 if ref=='J101':return pcs[ref]['pins'][p][0]
 return p
conn=[[x['board'],x['section'],r,p,phys(r,p),n,net,'  '.join(i for i in nets.get((x['board'],net),[]) if i!=r+'-'+p)] for r,x in pcs.items() for p,(n,net) in x['pins'].items()]
table(ec/'Pines.tsv',['PCB','Hoja','Ref','Pad AD','Pin físico','Función','Red','Otros extremos en esta placa'],conn)
table(ec/'BOM_Altium.tsv',['PCB','Hoja','Ref','Valor o uso','Origen','Part Number o símbolo','Library Ref','Footprint Ref','MPN o especificación','SchLib relativa','PcbLib relativa','Modelos en archivo PcbLib','Nota'],[[x['board'],x['section'],r,val(x),x['src'],x['key'],x['sy'],x['fp'],x['mpn'],x['path'],x['foot'],x['steps'],x['info']] for r,x in pcs.items()])
table(ec/'Redes.tsv',['Placa','Net Label','Nodos','Pines'],[[b,k,len(ls),' '.join(ls)] for (b,k),ls in sorted(nets.items())])
table(ec/'Control_AltiumLib.tsv',['Símbolo','Huella','Pines leídos','Pads y centro X/Y en mm (sistema local de la huella)','Modelos en archivo, no por huella'],[[s,f,str(a),' '.join(k+':'+str(z[:2]) for k,z in b.items()),st] for (s,f),(a,b,st) in local.items()])
for board in ['A','B']:
 text=''
 for r,x in pcs.items():
  if x['board']==board:text+='[\n'+r+'\n'+x['fp']+'\n'+x['val'].replace('µ','u').replace(' ','_')+'\n]\n'
 for (b,k),ends in sorted(nets.items()):
  if b==board:text+='(\n'+k+'\n'+'\n'.join(ends)+'\n)\n'
 path=ec/('PCB_'+board+'.NET')
 with open(path,'w',encoding='ascii',newline='\r\n') as f:f.write(text)
 z=path.read_text();ns=[a.strip().splitlines() for a in re.findall(r'\(\n([^)]*)\)',z)]
 assert {a[0]:a[1:] for a in ns}=={k:p for (b,k),p in nets.items() if b==board}
 assert len(re.findall(r'\[\n',z))==sum(x['board']==board for x in pcs.values())
 print(board,len(ns),sum(len(a)-1 for a in ns))
# Centros de cobre en vista superior. +Y hacia arriba en la huella.
land=[]
def add(s,n,x,y,w,h,d=0,comment=''):
 land.append([s,n,round(x,4),round(y,4),w,h,d,comment])
for i in range(12):
 a=2.75-i*.5
 for n,x,y,w,h in [(1+i,-3.375,a,.75,.3),(13+i,-a,-3.375,.3,.75),(25+i,3.375,-a,.75,.3),(37+i,a,3.375,.3,.75)]:
  add('U2',n,x,y,w,h)
add('U2',49,0,0,5.6,5.6,0,'EP, GND. Ver ST figura 50.')
for i in range(5):
 add('U1',i+1,-1.15,1-.5*i,.6,.25);add('U1',10-i,1.15,1-.5*i,.6,.25)
add('U1',11,0,0,1.2,2,0,'EP a PGND. DSK0010A.')
for i in range(4):
 add('U5',i+1,-2.2,.975-.65*i,1.4,.45);add('U5',8-i,2.2,.975-.65*i,1.4,.45)
add('U5',9,0,0,2,3,0,'EP GND. Apertura de máscara centrada 1,57 x 1,89. TI DGN0008G.')
for i in range(2):add('MK1',i+1,-2,1.27-2.54*i,1.6,1.6,.9,'Origen en centro de cápsula. Positivo arriba a la izquierda en vista de componentes.')
for i,x,y,n in [(1,17.05,-8.115,'T'),(2,17.05,8.115,'TN'),(3,4.35,-8.115,'S'),(4,4.35,8.115,'SN')]:add('J101',i,x,y,2.6,2.6,1.4,n+' / Origen en borde izquierdo de B, centro de jack. Ø1,50 solo en STEP.')
for i in range(3):add('SW1',i+1,2.5-2.5*i,-2.75,1.2,2.5,0,'Origen entre pivotes. Actuador hacia +Y. Ver giro de 180° de planta inferior.')
for x in [-3.4,3.4]:add('SW1','NPTH',x,0,0,0,.9,'Ver dibujo C&K p. 5 antes de liberar.')
table(ec/'Huellas_proyecto.tsv',['Ref','Pad','X mm','Y mm','Ancho Cu','Alto Cu','Taladro','Notas'],land)
htmlhead="""<!doctype html><html lang="es"><meta charset="utf-8"><title>TRST6 · Conexiones</title><style>
body{font:16px system-ui;background:#f4f6f3;color:#182f36;margin:0}header{position:sticky;top:0;background:#18313a;color:white;padding:18px 4%}h1{font-size:22px;display:inline;margin-right:26px}input,select,button{padding:9px 14px;border:0;border-radius:5px}input{width:34%}button{background:#a1eace;cursor:pointer}main{padding:10px 4%}table{background:white;border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;border-bottom:1px solid #dae3e1;padding:9px;vertical-align:top}th{background:#d7e8e3}td:nth-child(2),td:nth-child(6){color:#007054;font-weight:bold;cursor:pointer}small{display:block;color:#586976;max-width:340px}#ct{margin-left:20px}a{color:#176552}tr:hover{background:#e8f9f3}</style>
<header><h1>TRST6   /   Revisión 03</h1><select id="board"><option value="">Ambas placas</option><option>A</option><option>B</option></select> <input id="q" placeholder="Buscar un pin, una red, referencia o Part Number"> <button id="clear">Ver todo</button><span id="ct"></span></header>
<main><p>Elegí una referencia o una red para seguir sus conexiones. El número de Altium es el que se usa para dibujar. Revisá especialmente Q1 y D1. NC significa dejar abierto.</p>
<p><a href="BOM_Altium.tsv">BOM</a> · <a href="Pines.tsv">Pines</a> · <a href="Redes.tsv">Redes</a> · <a href="Huellas_proyecto.tsv">Huellas nuevas</a></p>
<table><thead><tr><th>Hoja</th><th>Ref.</th><th>Pad AD</th><th>Físico</th><th>Función</th><th>Red</th><th>Otros extremos</th><th>Selección en Altium</th></tr></thead><tbody>"""
tr=''
for b,s,r,p,ph,n,k,ends in conn:
 x=pcs[r];z=[s,r,p,ph,n,k,ends or '—',val(x)]
 tr+='<tr data-b="'+b+'">' + ''.join('<td>'+html.escape(a)+('</td>' if i<7 else '<small>'+html.escape(x['src']+' · '+x['key']+' / '+x['fp'])+'</small></td>') for i,a in enumerate(z))+'</tr>'
script="""</tbody></table></main><script>
const q=document.querySelector('#q'),board=document.querySelector('#board'),trs=[...document.querySelectorAll('tbody tr')];let col=-1;
function run(){let n=0,v=q.value.toUpperCase();for(let r of trs){let match=col<0?r.textContent.toUpperCase().includes(v):r.cells[col].textContent.toUpperCase()===v; r.hidden=!match||(board.value&&r.dataset.b!==board.value);if(!r.hidden)n++}document.querySelector('#ct').textContent=n+' pines'}
document.querySelector('tbody').onclick=e=>{let d=e.target.closest('td');if(!d||![1,5].includes(d.cellIndex))return;board.value=d.parentElement.dataset.b;col=d.cellIndex;q.value=d.textContent;run();window.scrollTo(0,0)};q.oninput=()=>{col=-1;run()};board.onchange=run;document.querySelector('#clear').onclick=()=>{q.value=board.value='';col=-1;run()};run()
</script></html>"""
(ec/'Explorador.html').write_text(htmlhead+tr+script,encoding='utf8')
