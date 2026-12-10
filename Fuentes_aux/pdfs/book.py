import math,os,glob
import ezdxf
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit,ImageReader
from PIL import Image
os.chdir('output/TRST6')
os.makedirs('DXF',exist_ok=True)
for k,n in [('r','calibri'),('b','calibrib'),('s','georgia'),('i','georgiai'),('m','consola'),('t','trebucbd')]:fm.registerFont(TTFont(k,'C:/Windows/Fonts/'+n+'.ttf'))
N='193039';G='176B60';M='9DE6CA';L='E8F3EF';A='C46641';P='617580';Q='C8D5D7';W='FFFFFF';D='394951';B='111F29';F='F1F4F3'
c=Canvas('TRST6_Planos_R02.pdf',pagesize=(420*mm,297*mm))
c.setTitle('TRST6   /   Cuaderno de diseño mecánico');c.setAuthor('Lorenzo Napoli')
def fill(col):c.setFillColor(HexColor('#'+col))
def pen(col,l=.25):c.setStrokeColor(HexColor('#'+col));c.setLineWidth(l*mm)
def line(x,y,u,v,col=N,l=.25,dash=False):
 pen(col,l)
 if dash:c.setDash(3,3)
 c.line(x*mm,(297-y)*mm,u*mm,(297-v)*mm);c.setDash()
def box(x,y,w,h,r=0,col=None,edge=N,l=.27):
 if col:fill(col)
 if edge:pen(edge,l)
 c.roundRect(x*mm,(297-y-h)*mm,w*mm,h*mm,r*mm,stroke=bool(edge),fill=bool(col))
def dot(x,y,r,col=None,edge=N,l=.25):
 if edge:pen(edge,l)
 if col:fill(col)
 c.circle(x*mm,(297-y)*mm,r*mm,fill=bool(col),stroke=bool(edge))
def t(x,y,s,sz=10,f='r',col=N,al=0,rot=0):
 s=str(s);fill(col);c.saveState();c.translate(x*mm,(297-y)*mm);c.rotate(rot);c.setFont(f,sz);w=fm.stringWidth(s,f,sz)
 if not rot and (x+w*(1-al)/mm>413 or x-w*al/mm<6):print('TEXT',pg,s)
 c.drawString(-al*w,0,s);c.restoreState()
def mid(x,y,s,sz=10,f='b',col=N):t(x,y,s,sz,f,col,.5)
def pic(name,x,y,w,h):
 file='../../tmp/pdfs/'+name+'.png';a,b=Image.open(file).size;k=min(w/a,h/b);c.drawImage(file,(x+(w-k*a)/2)*mm,(297-y-(h+k*b)/2)*mm,k*a*mm,k*b*mm)
def dx(x,u,y,d,s):
 for a in [x,u]:
  line(a,y,a,d+(2 if d>y else -2),P,.15);line(a-1,d+1,a+1,d-1,G,.28)
 line(x,d,u,d,G,.18);mid((x+u)/2,d-1.3,s,9.3,'m',G)
def dy(y,v,x,d,s):
 for a in [y,v]:
  line(x,a,d+(2 if d>x else -2),a,P,.15);line(d-1,a+1,d+1,a-1,G,.28)
 line(d,y,d,v,G,.18);t(d-1.3,(y+v)/2,s,9.3,'m',G,.5,90)
def leader(x,y,u,v,s):
 dot(x,y,.65,G,None);line(x,y,u,v,G,.22);line(u,v,u+6,v,G,.22);t(u+7,v+1,s,9.4,'b',G)
pg=0
def sheet(code,name,scope,scale='S/E',wide=False):
 global pg,ny
 pg+=1;ny=51
 box(12,11,396,275,0,None,Q,.25)
 t(18,25,'TRST',22,'t',N);t(35.5,25,'6',22,'t',G);line(48,15,48,29,Q)
 t(55,25,name,21,'s');t(401,24,code,15,'m',G,1)
 line(12,34,408,34,N,.4);line(12,265,408,265,N,.4)
 if not wide:line(300,34,300,265,Q)
 for x in [125,222,300,352,384]:line(x,265,x,286,Q)
 for x,a,b in [(18,'PROYECTO FINAL    ·    PÍO IX','Lorenzo Napoli   /   6.º B Electrónica'),(131,'CONJUNTO',scope),(228,'ESTADO','Anteproyecto   ·   R02'),(306,'ESCALA   /   mm',scale),(357,'FECHA','09.12.26'),(389,'HOJA',f'{pg:02d}')]:
  t(x,272,a,8.2,'b',G);t(x,280,b,11 if x<352 else 10,'b' if x==389 else 'r')
def note(title,s):
 global ny
 t(307,ny,title,13,'b',G);ny+=6
 for a in simpleSplit(s,'r',11.4,93*mm):
  t(307,ny,a,11.4);ny+=5.05
 ny+=6
def end():
 if ny>269:print('OVER',pg,ny)
 c.showPage()
def cap(x,y,label):t(x,y,label,10,'b',G)
def tbl(x,y,widths,rows,sz=10,rh=9):
 for i,row in enumerate(rows):
  ls=[simpleSplit(a,'b' if not i else 'r',sz,(w-5)*mm) for w,a in zip(widths,row)]
  h=rh+(max(map(len,ls))-1)*sz*.41
  box(x,y,sum(widths),h,0,N if not i else (F if i%2 else W),None)
  xx=x
  for j,(w,lines) in enumerate(zip(widths,ls)):
   for m,s in enumerate(lines):t(xx+2.5,y+rh/2+1.25+m*sz*.41,s,sz,'b' if not i or not j else 'r',W if not i else G if not j else N)
   xx+=w
  y+=h
 return y
keys=[18,38,58,78,98,119]
posts=[(x,y) for x in [6,132] for y in [7,64,83]]
Apts=[(35,8),(124,8),(14,67),(68,67),(124,67)]
Bpts=[(28.5,14),(28.5,33)]
Opts=[(x,y) for x in (41.25,96.75) for y in (9,41.5)]
Jpts=[(x,y) for x in (6.35,19.05) for y in (12.885,29.115)]
SP=[(116+i*2.5,26+j*2.5) for i in range(-4,5) for j in range(-4,5) if i*i+j*j<=14]
MI=[(20+i*1.7,45) for i in range(-2,3)]

def panel(x,y,k,style='face'):
 def r(a,b,w,h,rad=0,color=None,edge=N,l=.25):box(x+a*k,y+b*k,w*k,h*k,rad*k,color,edge,l)
 def o(a,b,r,col=None,ed=N):dot(x+a*k,y+b*k,r*k,col,ed,.2)
 face=style=='face';back=style=='back'
 r(0,0,138,90,9,D if face else F if back else W)
 if style in ['rear','inside']:r(2,2,134,86,7,None,P)
 if face or style in ['front','inside']:
  r(36.5,4,65,42,3,B if face else None)
  r(40.25,7.5,57.5,30,1,'0B171E' if face else None,G if face else P)
  for a,b in SP:o(a,b,.8,B if face else W)
  for a,b in MI:o(a,b,.5,M if face else W)
  for i,(a,s) in enumerate(zip(keys,['MODO','AJUSTE','−','+','TAP','INICIO'])):
   w=16 if i==5 else 14
   r(a-w/2-.3,50.7,w+.6,12.6,4.3,B if face else W)
   if face:
    r(a-w/2,51,w,12,4,M if i==5 else '809196',None);mid(x+k*a,y+58*k,s,(11 if i in [2,3] else 7.2)*k,'b',N if i==5 else W)
  if face:
   r(10,8,20,7,1,M,None);mid(x+20*k,y+13*k,'TRST6',12*k,'t',N)
   mid(x+69*k,y+13*k,'MIC      A4 440     BAT',9*k,'m',M)
   mid(x+69*k,y+26*k,'6   E2',28*k,'b',W)
   mid(x+69*k,y+33*k,'−12   SUBIR',10*k,'m',M)

 if style=='inside':
  for a,b in Apts:o(a,b,2.5,L);o(a,b,.8,W)
 if style in ['back','rear']:
  r(10,71.5,118,16,2,W)
  if back:
   r(10.25,71.75,117.5,15.5,1.75,D)
   r(33,75,72,8,1,L);mid(x+69*k,y+80.5*k,'2 × AAA     3 V     +    −      +    −',8*k,'m')
   r(40,23,58,24,2,L);mid(x+69*k,y+32*k,'TRST6',14*k,'t');mid(x+69*k,y+40*k,'3 V CC    /    2 × AAA',8*k,'m')
   for a in (31.3,100.7):r(a,14,6,54,2,D)
   r(34.3,62,69.4,6,1,D,D)
   for a in (26,107):r(a,12,5,10,1,P)
   for a in (11,120):
    for b in (5,63):r(a,b,7,6,2,N)
  else:
   r(15,73,108,13,1.5,None,G)
   for a,b in Bpts:o(a,b,2.45,L);o(a,b,.8,W)
  for a in [12.5,125.5]:o(a,79.5,1.1,W)
 if style in ['back','rear','inside']:
  for a,b in posts:o(a,b,3.1,None,G);o(a,b,.9 if style=='inside' else 1.25,W)
def pcbview(x,y,k,main=True):
 pts=[(32,3),(128,3),(128,70),(10,70),(10,37),(32,37)] if main else [(2,10.8),(31,10.8),(31,36),(2,36)]
 for p,q in zip(pts,pts[1:]+pts[:1]):line(x+p[0]*k,y+p[1]*k,x+q[0]*k,y+q[1]*k,N,.45)
 for a,b in Apts if main else Bpts:dot(x+a*k,y+b*k,k*1.15,L,G)
 for a,b in Opts if main else Jpts:dot(x+a*k,y+b*k,k*(1.4 if main else .75),W,A)
 if main:
  box(x+38.25*k,y+5.5*k,61.5*k,39.5*k,1.25*k,None,P)
  dot(x+20*k,y+45*k,4.85*k,None,P);dot(x+116*k,y+26*k,11.25*k,None,P)
  for a in keys:
   line(x+(a-4)*k,y+57*k,x+(a+4)*k,y+57*k,G);line(x+a*k,y+53*k,x+a*k,y+61*k,G)
  box(x+107.5*k,y+2.5*k,9*k,3.6*k,0,None,G)
 else:box(x+2*k,y+11.9*k,24*k,18.2*k,0,None,P)
sheet('G–01','Afinador y metrónomo de guitarra','Conjunto general')
pic('vista',20,42,177,171);pic('atras',199,44,95,89);pic('pie',199,146,95,94)
def projecttext(back,X,Y,Z,label,size,col,f='b'):
 x,y,w,h=(199,44,95,89) if back else (20,42,177,171)
 k=min(w/1511,h/1749);s=k*12.83724996
 dx,dy=(-97.5807358,-64.55386572) if back else (-19.09188309,2.80710221)
 sign=-1 if back else 1
 U=x+(w-1511*k)/2+6*k+s*(sign*(X-Z)*.70710678-dx)
 V=y+(h-1749*k)/2+6*k+s*(sign*(X+Z)*.40824829+Y*.81649658-dy)
 c.saveState();c.translate(U*mm,(297-V)*mm);c.transform(.70710678,-.40824829,0,.81649658,0,0)
 fill(col);c.setFont(f,size*s*mm);c.drawCentredString(0,0,label);c.restoreState()
projecttext(False,20,13,-.15,'TRST6',4.6,N,'t')
projecttext(False,69,14,.1,'MIC      A4 440     BAT',3.1,M,'m')
projecttext(False,69,27,.1,'6   E2',12.5,W)
projecttext(False,69,34,.1,'−12   SUBIR',4,M,'m')
for i,(a,s) in enumerate(zip(keys,['MODO','AJUSTE','−','+','TAP','INICIO'])):projecttext(False,a,58,-1.35,s,4.5 if i in [2,3] else 2.8,N if i==5 else W)
projecttext(True,69,33,27.15,'TRST6',6,N,'t')
projecttext(True,69,41,27.15,'3 V CC  /  2 × AAA',3.25,N,'m')
projecttext(True,69,80.5,27.15,'+    AAA    −    |    +    AAA    −',3,N,'m')
cap(21,225,'01    /    Isométrica del frente');cap(200,139,'02    /    Dorso cerrado');cap(200,250,'03    /    Apoyo abierto a 65°')
t(21,241,'TRST6',27,'t');t(62,241,'Grafito mate, gris y verde menta',15,'i',G)
note('Objeto del cuaderno','Guía para reconstruir en SolidWorks 2019 una unidad portátil de 138 × 90 × 27 mm. Las vistas 3D provienen de los sólidos de referencia. La gráfica se detalla en L–01.')
note('Configuración acordada','OLED blanca I²C de 2,42 pulgadas, seis superficies de silicona, micrófono, jack, parlante, soporte abatible y dos AAA. Se mantienen indicación de batería, apagado automático y afinaciones alternativas.')
note('Cómo leer las cotas','Todas las medidas se expresan en mm. Salvo indicación contraria, son nominales de proyecto. El cero se ubica arriba a la izquierda mirando el frente. X crece a la derecha, Y hacia abajo y Z hacia la tapa trasera.')
note('Qué se deja abierto','Las teclas se ven desde el exterior. Su retención y carrera quedan pendientes de la placa real. También faltan mazos definitivos, verificación de contactos y selección final de tornillos. No usar como plano de producción.')
end()
sheet('G–02','Vistas exteriores','Gabinete y salientes','1:1',True)
panel(45,98,1);panel(268,98,1,'back')
box(38.15,111.5,6.85,15,0,P);line(406,111.5,406,126.5,G,.7);box(152.7,96.5,6.6,1.5,0,M);box(291.7,96.5,6.6,1.5,0,M)
for yy,top in [(54,True),(205,False)]:
 box(45,yy,138,27,0,F);line(45,yy+(23 if top else 4),183,yy+(23 if top else 4),P)
 for a in [11,120]:box(45+a,yy-7 if top else yy+27,7,7,0,N)
 for a in keys:box(45+a-(8 if a==119 else 7),yy+27 if top else yy-1.35,16 if a==119 else 14,1.35,0,G)
 box(38.15,yy+(27-11.21 if top else 11.21)-7.5,6.85,15,0,P)
 if top:box(152,yy+11.5,10,7,0,W);box(152.7,yy+12,6.6,5.6,0,M)
 box(76.3,yy-6 if top else yy+29,75.4,4,0,D)
for xx,left in [(189,False),(233,True)]:
 box(xx,98,27,90,0,F);line(xx+(23 if left else 4),98,xx+(23 if left else 4),188,P)
 for a in (5,63):box(xx-7 if left else xx+27,98+a,7,6,0,D)
 box(xx+27 if left else xx-1.35,149,1.35,12,0,G)
 box(xx-6 if left else xx+29,112,4,54,0,D)
 if left:dot(xx+15.79,119,8.72,P);dot(xx+15.79,119,5.6,W);dot(xx+15.79,119,3.2,N)
dx(45,183,98,90,'138');dy(98,188,45,32,'90');dx(189,216,188,196,'27')
cap(45,44,'Superior');cap(45,196,'Frontal');cap(45,249,'Inferior');cap(189,90,'Derecha');cap(233,90,'Izquierda');cap(300,90,'Posterior')
tbl(286,202,[47,68],[['Envolvente','Extremos nominales'],['X con jack','−6,85 … 138 = 144,85'],['Y con mando','−1,50 … 90 = 91,50'],['Z con patines','−1,35 … 34 = 35,35'],['Tapa y soporte','Ver R–02 y R–03']],10,9)
t(287,255,'Vista trasera sin el saliente del jack. Ver B–01.',10,'i')
end()
sheet('G–03','Orden de montaje','Despiece por subconjuntos')
pic('exp',19,40,273,175)
tbl(21,219,[55,80,135],[['Plano','Subconjunto','Orden de servicio'],['F–01 a F–03','Frente y mando','Visor, adhesivo y superficies de tecla.'],['A–01 a P–01','Módulos y placa A','Fijar OLED, acústica y después la placa.'],['B–01 a R–03','Base y placa B','Montar jack, contactos y soporte antes de unir.']],10,9)
note('Lectura del explotado','La separación axial es ilustrativa. El jack entra lateralmente en la pared de la base. Su tuerca se coloca desde afuera. En esta vista se omite la tornillería para no tapar las piezas.')
note('1   Frente boca abajo','Asentar el acrílico con cinta en el rebaje. Preparar el alojamiento de botones cuando se confirme su geometría. Montar el OLED en A con cuatro distanciadores. Guiar el flex sin cargar el vidrio.')
note('2   Base abierta','Fijar la placa B después de centrar el jack. Instalar contactos, puente serie y salida de alimentación. Verificar que no haya cobre expuesto hacia las pilas. Presentar el pie y sus arandelas.')
note('3   Cierre','Conectar las dos mitades antes de enfrentarlas. Alinear la corredera superior, bajar sin pellizcar los cables y ajustar en cruz los seis tornillos traseros. Las pilas entran al final.')
note('4   Servicio','Retirar las pilas y el cable de guitarra. Aflojar el cierre, abrir en paralelo y soltar los conectores. Nunca tirar de los conductores. La tapa de pilas es independiente.')
end()
sheet('G–04','Distribución con el frente retirado','Placas y zonas libres')
pic('libre',20,39,143,110);cap(24,156,'Vista desde el usuario   /   sin frente ni teclas')
x=165;y=65;k=.9
box(x,y,138*k,90*k,8,None,N);pcbview(x,y,k);pcbview(x,y,k,False)
box(x+15*k,y+73*k,108*k,13*k,1,L,G);mid(x+69*k,y+81*k,'AAA     +     AAA',9,'m')
mid(x+69*k,y+27*k,'OLED',10,'b',P);mid(x+15*k,y+21*k,'B',11,'b',P);mid(x+80*k,y+48*k,'A',10,'b',G)
cap(166,156,'Ejes y zonas de exclusión')
tbl(21,166,[37,86,145],[['Ruta','Origen y destino','Reserva inicial para el mazo'],['W1 · IN','B → A, señal / masa / presencia','Borde del recorte. Tres vías. Tramo de servicio de 35 mm.'],['W2 · OLED','Módulo → A, I²C y control','Usar el conector posterior lateral. Prever reset y dirección, sin doblar el flex.'],['W3 · SPK','A → parlante, dos vías','Par separado del jack. Orientar pads hacia el borde derecho.'],['W4 · BAT','Bandeja → A, dos vías','Pasar por X 65–73, Y 71,5–73, Z 14–18. Conector polarizado.'],['Servicio','Dos mitades separables','Medir sobre la ruta 3D, añadir holgura y comprobar cierre antes de cortar.']],10.4,11)
note('Por qué dos placas','La placa A acerca el visor y los controles al frente. B permite bajar el jack hasta Z 19,50 sin obligar a que las teclas tengan un empujador largo. La tuerca transmite el esfuerzo de inserción al lateral.')
note('Decisión corregida','La primera placa B llegaba hasta Y 6 e invadía la columna superior izquierda. Su borde ahora empieza en Y 10,80. Quedan 0,70 nominales entre placa y columna de Ø6,20 centrada en Y 7.')
note('Volumen electrónico','En el dorso de A hay 9,40 desde el laminado hasta la cara interna del fondo. Reservar al menos 1 para juego y soldadura adicional. No ubicar componentes en las proyecciones de postes, tornillos ni conectores.')
note('Mazos pendientes','Los recorridos son reservas de proyecto, sin longitudes de corte definitivas. Modelar los cables cuando se definan conectores y emplazamientos. Separar el retorno de potencia del micrófono y del jack.')
end()
sheet('F–01','Frente curvo y mecanizados','F01   /   ABS grafito','1,75:1')
panel(34,68,1.75,'front');dx(34,275.5,68,53,'138');dy(68,225.5,34,23,'90')
dx(34+36.5*1.75,34+101.5*1.75,75,62,'65');dy(75,148.5,211.6,218,'42')
dx(34+18*1.75,34+38*1.75,179,195,'20');dx(34+98*1.75,34+119*1.75,179,195,'21')
leader(237,113,250,92,'Ø1,60');leader(69,146.75,78,134,'Ø1,00');leader(47,224,55,236,'R9')
cap(28,253,'Vista frontal    /    coordenadas globales referidas a la envolvente, sin incluir salientes')
note('Volumen F01','Extruir 138 × 90 con esquinas R9 desde Z 0 hasta 4. Vaciar por detrás con interior de 134 × 86, R7, a partir de Z 2. Espesor nominal 2. La unión está en Z 4.')
note('Ventana y escalón','Cajera de 65 × 42 R3 en X 36,50 / Y 4 hasta Z 1,25. Luz pasante 57,50 × 30 R1 en X 40,25 / Y 7,50. Queda un asiento de 0,75 de espesor. Revisar flexión al pegar el visor.')
note('Rejilla de parlante','Centro 116 / 26. Matriz de paso 2,50. Conservar posiciones enteras i, j con i² + j² ≤ 14. Resultan 45 orificios Ø1,60. Ligamento mínimo 0,90. Retirar rebabas internas.')
note('Micrófono y teclas','Cinco Ø1 en Y 45, desde X 16,60 hasta 23,40 cada 1,70. Los seis huecos de silicona son preliminares. Su posición por debajo del visor deja libre la lectura. Ver F–03.')
end()
sheet('F–02','Postes interiores y visor','F01 · F02 · F03','1:1  /  2:1')
panel(24,55,1,'inside');pic('frente',170,43,120,108)
cap(24,155,'Postes vistos a través del frente');cap(174,155,'Interior isométrico')
box(28,175,128.8,82.8,5.4,L);box(33.7,181.2,117,62,3,W,P)
dx(28,156.8,175,167,'64,40');dy(175,257.8,28,20,'41,40')
tbl(163,169,[38,90],[['Detalle','Centro X / Y o altura'],['Cierre ×6','X 6 y 132. Y 7, 64 y 83.'],['PCB A ×5','35 / 8   ·   124 / 8   ·   14 / 67   ·   68 / 67   ·   124 / 67'],['F02','PMMA de 1,00. R2,70.'],['F03','Marco adhesivo de 0,15.'],['Luz útil','57,50 × 30. Ver F–01.']],10.5,11)
note('Poste de cierre','Seis Ø6,20 desde Z 2 hasta 17. Piloto Ø1,80 ciego hasta Z 6. Los postes de la base apoyan en Z 17. Seis tornillos visibles permiten reparar el equipo sin despegar las etiquetas.')
note('Apoyo de placa','Cinco Ø5 desde Z 2 hasta 14. Piloto Ø1,60 desde Z 14 hasta 5. El apoyo central inferior reduce flexión al pulsar. Ajustar pilotos al tornillo para termoplástico elegido.')
note('Acrílico F02','Origen 36,80 / 4,30. Cara exterior Z 0,10. Holgura perimetral 0,30 por lado. Esquema inferior a 2:1, sin máscara impresa. Mantener limpia la zona óptica.')
note('Cinta F03','Exterior 64 × 41 R2,50 en 37 / 4,50. Recorte 58,50 × 31 R1,50 en 39,75 / 7. Colocar entre Z 1,10 y 1,25. La cinta queda fuera de la luz para que el usuario no vea el adhesivo.')
end()
sheet('F–03','Silicona y encendido','K1–K6 · S01 · S02','1,75:1  /  5:1')
for i,a in enumerate(keys):
 w=16 if i==5 else 14;u=31+1.75*a
 box(u-(w+.6)*.875,65,(w+.6)*1.75,22.05,7.5,F);box(u-w*.875,65.525,w*1.75,21,7,M if i==5 else P,None)
 mid(u,77.6,['MODO','AJUSTE','−','+','TAP','INICIO'][i],10,'b',N if i==5 else W);mid(u,95,str(a),10,'m',G)
dx(62.5,239.25,65,51,'101 entre centros extremos');cap(24,107,'Fila a Y 57. Debajo de cada tecla se indica su coordenada X.')
for x,w,col in [(30,14,P),(128,16,M)]:
 box(x,133,w*5,60,20,col);dx(x,x+w*5,133,123,str(w));dy(133,193,x,x-7,'12')
box(228,133,33,19.5,3.25,M);box(240,141.75,9,10.75,0,W);dx(228,261,133,123,'6,6')
cap(30,204,'K1 a K5   /   gris');cap(128,204,'K6   /   menta');cap(225,164,'S02   /   vista superior')
tbl(24,215,[48,97,120],[['Elemento','Tamaño exterior','Condición de diseño'],['Capuchón','14 × 12 o 16 × 12. R4.','Saliente 1,35. Silicona mate.'],['Hueco tentativo','14,60 × 12,60 o 16,60 × 12,60. R4,30.','Juego 0,30 por lado, pendiente de validación.'],['Corredera','6,60 × 3,90 × 5,60. R0,65 en planta.','Vaciado 1,80 × 2,15 × 2 para la palanca.']],10,10)
note('Lo que queda definido','Seis áreas de contacto blandas. INICIO mide 2 mm más de ancho y usa el único color de acción. El tacto y la posición distinguen la función sin mirar toda la fila.')
note('Interior en espera','No se asignaron modelo, altura, taladros, vástago, tope ni retén de los seis tact switches. Los sólidos K son superficies con volumen de reserva hasta Z 2. No fabricar los capuchones a partir de esta envolvente.')
note('Deslizador superior','Candidato C&K JS102011SAQN. Cuerpo en X 107,50 / Y 2,50 / Z 10,50. Carrera 2. Abertura de la base en X 107–117 y Z 8,50–15,50. Extremo exterior de S02 en Y −1,50.')
note('Montaje de S02','Centrar el alojamiento sobre la palanca a X 111 o 113. Instalar el capuchón desde fuera después de cerrar. Revisar retención, altura de palanca y acceso con la revisión final de A.')
end()
sheet('A–01','Placa principal en L','A01   /   FR-4 de 1,60','2:1')
pcbview(5,49,2);dx(25,261,55,44,'118');dy(55,189,261,277,'67');dy(55,123,69,55,'34');dx(25,69,123,113,'22')
mid(143,104,'D01   /   OLED',13,'b',P);mid(237,102,'P01',10,'b',P)
cap(24,204,'Cara de componentes. Cruces de referencia para K1–K6. Sin huellas de pulsador.')
tbl(24,211,[51,115,99],[['Patrón','Centros X / Y globales','Características'],['Postes','35 / 8 · 124 / 8 · 14 / 67 · 68 / 67 · 124 / 67','5 × Ø2,30 NPTH. Reserva Ø5,50.'],['Visor','X 41,25 y 96,75. Y 9 y 41,50.','4 × Ø2,80 NPTH. Paso 55,50 × 32,50.'],['MIC','19 / 45,42 y 21 / 45,42','2 × Ø0,90 provisionales. Revisar polaridad.']],10,10)
note('Perfil en Altium 21','Vértices desde el frente, en orden. (32,3), (128,3), (128,70), (10,70), (10,37), (32,37). Cerrar el polígono. El recorte de 22 × 34 separa la entrada. Definir radio interior según el fresado del proveedor.')
note('Montaje','Cara frontal Z 14 y cara posterior Z 15,60. El marco de la pantalla se atornilla a A antes de fijarla a la carcasa. Dejar libres las cabezas y el acceso por atrás. Ver D–01.')
note('Control de altura','Para el parlante reservar Ø25 centrado en 116 / 26. En el área bajo la pantalla mantener los componentes bajos y dejar acceso lateral al conector. En el borde superior ubicar S01 según F–03.')
note('Importación de DXF','Los perfiles locales están en mm con origen en la esquina inferior izquierda de la caja envolvente. Para A, u = X − 10 y v = 70 − Y. PERFIL define el contorno. Las demás capas son referencias mecánicas.')
end()
sheet('B–01','Entrada lateral de instrumento','B01 · B02   /   Neutrik','5:1  /  S/E')
pcbview(15,4,5,False);dx(25,170,58,48,'29');dy(58,184,170,182,'25,20')
dx(46.75,110.25,149.575,168,'12,70');dy(68.425,149.575,46.75,36,'16,23')
pic('entrada',188,53,106,118);cap(191,180,'Jack y placa separados')
tbl(22,194,[48,110,109],[['Referencia','Cotas globales','Observación'],['B01','X 2–31, Y 10,80–36, Z 19,50–21,10.','FR-4 de 1,60. Origen local inferior izquierdo.'],['Fijación','X 28,50. Y 14 y 33. Dos Ø2,30.','Postes desde fondo a Z 21,10.'],['Contacto','X 6,35 y 19,05. Y 12,885 y 29,115.','Plano del proveedor Ø1,40. Reserva CAD Ø1,50.'],['Eje','Y 21. Z 11,21. Corte lateral Ø11,20.','Cuerpo a X 2. Saliente exterior 6,85.']],10,11)
note('Neutrik NMJ4HFD2','Jack mono conmutado de 6,35 mm. Usar el STEP de Neutrik y el plano ST-NMJ4HFD2. Cara de apoyo en X 2. El eje se obtiene restando 8,29 a la altura de B.')
note('Perforaciones en revisión','La geometría de los terminales del STEP rozaba la placa al usar el diámetro nominal. Para estudiar el ensamble se probó Ø1,50. En el DXF se separan los centros y la reserva. Confirmar diámetro acabado, metalizado y tolerancias con el proveedor antes de definir la huella.')
note('Claros de montaje','Extremo posterior de terminales Z 23,50. Fondo interior Z 25. Quedan 1,50 nominales. Comprobar el filete de soldadura y el saliente de los contactos. El borde Y 10,80 evita el poste superior.')
note('Herramienta y extracción','Tuerca de 15 entre caras. Retirar antes de desplazar la placa hacia adentro. Para B, transformar a DXF local con u = X − 2 y v = 36 − Y. El dibujo se ve desde los componentes.')
end()
sheet('D–01','Pantalla y ventana óptica','D01 · D02   /   Waveshare 25742','3:1  /  S/E')
box(41,64,184.5,118.5,3.75,F);box(42.5,67.75,181.5,111,0,W,P)
box(50.735,73.99,165.03,82.47,0,L,G)
for a in (50,216.5):
 for b in (74.5,172):dot(a,b,3.75,None,N)
mid(133,113,'55,01 × 27,49',16,'m',G);mid(133,123,'128 × 64 píxeles',11,'i',P)
dx(41,225.5,64,47,'61,50');dx(50,216.5,74.5,57,'55,50');dy(64,182.5,41,29,'39,50');dy(74.5,172,225.5,239,'32,50')
pic('display',23,190,132,69)
tbl(158,191,[58,74],[['Pila axial','Cota Z'],['Vidrio delantero','2,60'],['PCB OLED atrás','6,60'],['Rosca M2,5','Termina en 9,60'],['Espaciador D02','9,60 a 14,00'],['PCB principal','14,00 a 15,60']],9.7,10.5)
note('Módulo elegido','Waveshare 2.42inch OLED Module blanco, SKU 25742, SSD1309. El rectángulo verde representa el área activa. Los cuatro círculos indican las roscas posteriores, no perforaciones del vidrio.')
note('Posición y lectura','Esquina superior izquierda del módulo en 38,25 / 5,50. La zona activa está desplazada hacia arriba respecto del PCB. Centrar la ventana en los píxeles y revisar a ángulos oblicuos con el acrílico colocado.')
note('Distanciadores D02 ×4','Casquillo aislante de PA, Ø4,70 exterior, Ø2,80 interior, largo 4,40. Tornillo M2,5 × 8 desde atrás de A. Entra 2,00 nominales en el módulo. Medir fondo útil antes de fijar.')
note('Conector e interfaz','El STEP llega a Z 10,10. Quedan 3,90 hasta A sin enchufe. Verificar el conector elegido y el mazo. El módulo viene en SPI. Para I²C, mover ambos puentes de 0 Ω a I²C, definir DC para dirección y prever RES.')
end()
sheet('P–01','Acústica y apoyos internos','P01–P03 · M01–M02','4:1')
for i,(a,r,ri,lab) in enumerate([(74,44.8,39.2,'P02   /   aro frontal'),(169,29.2,12,'P03   /   apoyo trasero'),(252,22,15.6,'M02   /   conducto')]):
 dot(a,106,r,L);dot(a,106,ri,W);dx(a-r,a+r,106,51,['Ø22,40','Ø14,60','Ø11'][i]);mid(a,165,lab,11,'b',G)
def strip(x,y,k,seq):
 for z,d,w,col in seq:box(x+z*k,y-w*k/2,d*k,w*k/1,0,col,N,.18)
strip(32,212,4,[(0,2,20,D),(2,.8,19,M),(2.8,5,22.5,P),(7.8,2,15.36,P),(9.8,4.2,14.6,M),(14,1.6,21,G)])
dx(32,88,252,261,'14');cap(111,186,'Corte local del parlante   /   Z hacia la derecha')
tbl(110,192,[43,57,78],[['Pieza','Dimensiones','Material'],['P02','Ø22,4 / 19,6 × 0,8','Aro adhesivo de espuma.'],['P03','Ø14,6 / 6 × 4,2','Espuma de baja rigidez.'],['M02','Ø11 / 7,8 × 7,5','Espuma de celda cerrada.'],['M01','Ø9,7 × 4,5','Electret de dos terminales.']],9.8,10)
note('P01   /   CMS-2207-18SP','Centro 116 / 26. Marco Ø22,50, altura 7, saliente local hasta 24,09. El modelo simplifica pestañas y pads. Orientar terminales hacia la derecha y reservar el volumen real del cable.')
note('No bloquear el cono','El aro P02 se apoya en el marco. Deja 0,80 nominales hasta el frente. El fabricante pide al menos 0,20 para el movimiento. No colocar adhesivo sobre la membrana. P03 apoya en el imán, fuera de las soldaduras.')
note('M01   /   CMC-9745-44P','Centro 20 / 45. Frente de la cápsula a Z 9,50. El tubo M02 comunica los orificios con el micrófono. Revisar orientación de terminales con la vista inferior del proveedor al crear la huella.')
note('Compresión pendiente','Las longitudes de espuma son de trabajo. Definir el espesor libre con la curva de compresión para absorber tolerancias sin curvar la placa. Las dos piezas acústicas se cambian al separar A.')
end()
sheet('R–01','Base y alojamientos de servicio','R01   /   ABS grafito','1:1  /  2:1')
panel(27,57,1,'rear');pic('base',170,43,121,110)
dx(27,165,57,47,'138');dy(57,147,27,19,'90')
cap(26,158,'Interior, sin tabiques de la bandeja');cap(172,158,'Base vista desde el frente')
box(30,181,180,46,0,F);dot(72,195.42,11.2,W);line(72,179,72,231,G,.15,True)
dx(30,72,181,171,'21');dy(181,227,210,220,'23');leader(82,193,100,189,'Ø11,20 pasante');cap(30,239,'Lateral izquierdo a 2:1. Línea superior en Z 4.')
t(30,252,'El centro del jack se encuentra a 7,21 de la junta y a 11,21 del frente.',11,'i',P)
note('Carcasa','De Z 4 a Z 27. Exterior 138 × 90 R9. Interior 134 × 86 R7 hasta Z 25. Pared y fondo de 2. La junta plana apoya perímetro con perímetro. Usar los postes como referencias de centrado inicial.')
note('Seis columnas','Centros iguales a F01. Ø6,20 de Z 17 a 25. Paso Ø2,50 y cajeado posterior Ø4,90 de profundidad 2,40. Cabeza de tornillo propuesta Ø4,40 × 1,80. Queda 0,60 hundida.')
note('Soportes de B','Ø4,90 desde Z 21,10 a 25. Ejes 28,50 / 14 y 28,50 / 33. Piloto Ø1,60 hasta Z 25,50. Un tornillo de 5 atraviesa 1,60 de placa y penetra 3,40.')
note('Aberturas','En la cara superior abrir la corredera de F–03. En la cara izquierda conservar 1,61 de pared entre la junta y el borde del corte circular. Revisar resistencia al apriete de la tuerca y continuidad en las esquinas.')
end()
sheet('R–02','Acceso a las pilas','R02 · C1–C4   /   dos AAA','2:1  /  S/E')
box(34,57,235,31,3.5,F)
for a in (38.5,264.5):dot(a,72.5,2.2,W)
dx(34,269,57,46,'117,50');dy(57,88,269,280,'15,50');dx(38.5,264.5,88,98,'113')
cap(33,109,'Tapa R02, espesor 1,50. Dos pasos Ø2,20 centrados en Y 79,50.')
box(36,124,222,32,4,F);box(39,127,216,26,3,W)
for a in (41,149):
 box(a+13,129.5,89,21,4,L);mid(a+57,142,'−    AAA    +',12,'m')
 box(a,132,.8,16,0,P);box(a+104,132,.8,16,0,P)
 for i in range(5):line(a+1+i*2.4,135,a+3+i*2.4,145,G)
dx(39,255,127,118,'108');dy(127,153,258,269,'13')
pic('pila',24,165,130,95)
tbl(155,171,[46,88],[['Elemento','Posición X'],['Resortes 5203','16 y 70. Negativo.'],['Botones 5225','68 y 122. Positivo.'],['Ejes de celdas','22,50 a 67 y 76,50 a 121.'],['Nervios de apoyo','29, 55, 83 y 109. Ancho 2.'],['Alojamiento','X 15–123. Y 73–86.'],['Tornillos de tapa','X 12,50 y 125,50.']],9.7,11)
note('Bandeja integrada','Exterior X 13,50–124,50 e Y 71,50–87,50. Empieza en Z 11,50. Piso interior en Z 13. Eje de pilas Y 79,50 y Z 19,25. Cunas R5,45. Celdas de hasta Ø10,50 × 44,50.')
note('Contacto y puente','Guiar cada chapa de 8 × 8 en dos ranuras de 0,60 abiertas hacia atrás. Centros de guías Y 74,375 y 84,625. Prever puente aislado entre el + izquierdo y el − derecho. Verificar soldadura y compresión del resorte antes de cerrar.')
note('Tapa independiente','Cajera exterior 118 × 16 R2, profundidad 1,50. Tapa a X 10,25 / Y 71,75 R1,75. Juego 0,25 por lado. Los dos tornillos se retiran sin desarmar el equipo. No tapar las cabezas con el sticker.')
note('Extracción y retención','Usar una cinta de extracción bajo las celdas si no hay acceso de dedo. Hay 1 mm libre arriba de la pila. Confirmar que no vibre con una almohadilla compresible y verificar el recorrido de inserción del polo positivo.')
end()
sheet('R–03','Soporte desplegable','R03–R06   /   eje y patines','2:1  /  S/E')
box(39,59,12,108,4,D);box(177.8,59,12,108,4,D);box(45,155,138.8,12,2,D,D)
for a in [28.4,190.4]:box(a,55,10,20,2,L)
line(20,65,207,65,G,.2,True);dx(39,189.8,59,46,'75,40');dy(59,167,189.8,204,'54')
dx(51,177.8,155,145,'63,40');pic('soporte',213,56,80,96);cap(24,180,'Vista posterior. Los dos tornillos comparten el eje Y 17, Z 31.')
pic('pie',23,185,89,73)
tbl(119,188,[50,122],[['Elemento','Dimensiones de referencia'],['Brazos ABS','6 × 54 × 4. X 31,30 y 100,70. Y 14. Z 29. R2.'],['Travesaño','X 34,30–103,70. Y 62–68. Z 29–33. R1.'],['Orejas de R01','5 × 10 × 6,50. X 26 y 107. Y 12. Z 27. Paso Ø2,30.'],['R06 ×2','Arandela de fricción Ø4 / Ø2,20 × 0,30.'],['Giro','Piloto axial Ø1,60 en brazos. Confirmar par de giro.']],9.8,10.5)
note('Apoyo en mesa','La U se abre girando alrededor de X. La posición ilustrada es 65° desde el reposo. Las arandelas permiten ajustar el rozamiento sin pegar los brazos. El tornillo debe girar libremente en la oreja y fijarse al brazo.')
note('Cierre silencioso','R04 son dos topes de elastómero de 13 × 4 × 2 R1,50, en X 39 y 86, Y 63, Z 27. La traviesa se asienta sobre ellos al plegarse. La tapa de pilas comienza 3,75 más abajo.')
note('Patines R05 ×4','Elastómero 7 × 6 × 7 R2 en X 11 y 120, Y 5 y 63. Altura posterior final Z 34. Sobresalen 0,50 respecto de las orejas para que el equipo apoye sin balanceo en posición horizontal.')
note('Ensayo pendiente','La apertura se verifica geométricamente. No hay traba positiva ni se calculó el par de fricción. Antes de fabricar, comprobar desgaste del piloto, estabilidad con el jack conectado y vuelco al presionar INICIO.')
end()
sheet('C–01','Cortes funcionales y tolerancias','Secciones locales','4:1 en Z')
for i,(lab,seq) in enumerate([('A    Pantalla',[(.1,1,P),(2.6,4,B),(6.6,3,G),(9.6,4.4,M),(14,1.6,G),(25,2,D)]),('B    Jack',[(0,2,D),(3.66,15.84,P),(19.5,1.6,G),(21.1,2.4,A),(25,2,D)]),('C    Micrófono',[(0,2,D),(2,7.5,M),(9.5,4.5,P),(14,1.6,G),(25,2,D)]),('D    Parlante',[(0,2,D),(2,.8,M),(2.8,7,P),(9.8,4.2,M),(14,1.6,G),(25,2,D)]),('E    Pila',[(0,2,D),(11.5,1.5,D),(14,10.5,P),(25.5,1.5,D)])]):
 yy=70+i*31
 t(22,yy+2,lab,12,'b')
 for z,d,col in seq:box(73+4*z,yy-6,d*4,12,0,col,N,.15)
 t(190,yy+1,['Vidrio a Z 2,60. Claro de 1,50.','Terminal hasta Z 23,50. Libre 1,50.','Tubo de 7,50 hasta la cápsula.','Aro 0,80 y respaldo 4,20.','Eje 19,25. Claro a tapa 1,00.'][i],10.5)
for j in (0,2,6,10,14,18,22,25,27):
 line(73+j*4,56,73+j*4,210,P,.13,True);mid(73+j*4,53,str(j),9,'m',G)
dx(73,181,205,219,'27');cap(23,235,'Espesores sobre Z. Los cortes se simplifican fuera del eje estudiado.')
for j,(a,b) in enumerate([(D,'ABS'),(P,'Componente'),(M,'Apoyo'),(G,'Placa o rosca'),(A,'Terminal')]):
 box(23+j*53,244,6,5,0,a,None);t(32+j*53,248,b,10)
note('Cómo leer las secciones','Los segmentos representan espesores nominales en cinco zonas. A recorre un separador de pantalla y la cara del visor de referencia. B pasa por el cuerpo del jack y proyecta sus terminales. No son cortes de moldes.')
note('Juegos funcionales','El acrílico termina en Z 1,10. La pantalla empieza en Z 2,60. El espacio libre es de 1,50 antes de considerar deflexión. Bajo B hay 3,90 desde la placa hasta el fondo, de los cuales 2,40 corresponden al terminal.')
note('Variación acumulada','Ejemplo de cálculo sobre el visor. Reservando ±0,20 por placa montada, ±0,20 en el apoyo y ±0,10 en el acrílico, el mínimo ilustrativo queda en 1,00. Son hipótesis de diseño, pendientes de datos del proceso.')
note('Condición de aceptación','Comprobar máximos y mínimos de cada cadena en configuraciones separadas. Revisar también cabeza de tornillo, ficha enchufada, conector del OLED y arqueo de PCB. La señal de una tecla debe aparecer antes del tope sin carga en reposo.')
end()
sheet('L–01','Pegatinas y leyendas','L01 · L02 · L03   /   PET mate','3:1')
box(27,54,60,21,3,M);mid(57,69,'TRST6',29,'t');dx(27,87,54,46,'20');dy(54,75,87,94,'7')
box(109,56,174,72,6,D);t(116,73,'TRST6',26,'t',M);t(116,85,'AFINADOR Y METRÓNOMO',13,'b',W)
line(116,93,274,93,M);t(116,104,'3 V CC     /     2 × AAA    ·    LR03',14,'m',W);t(116,118,'LORENZO NAPOLI       6.º B       PROYECTO FINAL',11,'b',W)
dx(109,283,56,46,'58');dy(56,128,109,103,'24')
box(32,156,216,24,3,L);mid(140,171,'+    AAA    −       |       +    AAA    −',16,'m');dx(32,248,156,147,'72');dy(156,180,248,256,'8')
tbl(23,197,[38,84,78,67],[['Pieza','Cara y posición X / Y','Tamaño y radio','Aplicación'],['L01','Frontal 10 / 8','20 × 7 R1','Marca en menta.'],['L02','Posterior 40 / 23','58 × 24 R2','Datos del equipo.'],['L03','Tapa 33 / 75','72 × 8 R1','Polaridad de ambas pilas.']],10.5,12)
note('Tres piezas independientes','PET adhesivo mate, espesor total propuesto 0,15. Crear tres piezas delgadas en SolidWorks y aplicar el gráfico sobre su cara visible. Los DXF definen la línea de corte. El archivo SVG permite editar las leyendas.')
note('Orientación del dorso','Las posiciones siempre se dan en coordenadas del frente. Al mirar el dorso, la pila con el polo positivo hacia X creciente se ve con el positivo a la izquierda. El arte de la tapa debe leerse desde el dorso.')
note('Impresión','Usar contorno de corte fuera de la tinta, 1 de sangrado exterior en producción y margen interior de 0,80. El archivo de arte está a tamaño final. Ajustar sangrado con el proveedor. No colocar marcas de certificación sin respaldo.')
note('Leyendas de tecla','MODO, AJUSTE, −, +, TAP e INICIO. Aplicar por impresión compatible con silicona. Evitar etiquetas sobre partes flexibles. La indicación de batería va en pantalla, sin LED ni taladro adicional.')
end()
sheet('T–01','Fijaciones y lista de montaje','Elementos de unión')
tbl(20,45,[24,39,46,62,96],[['Ref.','Cantidad','Tamaño','Destino','Control de cierre'],['T01','6','Ø2,2 × 16','R01 a F01','Cabeza Ø4,40 × 1,80 en cajera. Rosca en plástico.'],['T02','5','Ø2 × 8','A01 a F01','Paso de placa Ø2,30. Entrada al poste de 6,40.'],['T03','4','M2,5 × 8','A01 a D01','Separador 4,40 y FR-4 1,60. Rosca útil prevista 2.'],['T04','2','Ø2 × 5','B01 a R01','Comprobar cabeza Ø4 bajo la zona libre de jack.'],['T05','2','Ø2 × 6','R02 a R01','Cabeza a la vista. Profundidad de rosca 4,50.'],['T06','2','Ø2 × 10','Oreja a R03','Paso libre y arandela 0,30. Ajustar sin trabar el giro.']],10.5,12)
cap(22,151,'Subconjuntos que deben quedar identificados en el árbol de SolidWorks')
tbl(20,157,[55,84,128],[['Grupo','Piezas','Control de cantidad'],['Frente','F01–03, K1–6, L01','1 frente, 1 visor, 1 cinta, 6 reservas de silicona y 1 calco.'],['Interfaz','A01, D01–02, S01–02','1 placa, 1 OLED, 4 separadores y mando de dos piezas.'],['Audio','P01–03, M01–02, B01–02','1 parlante, 2 apoyos, 1 micrófono, 1 tubo, 1 PCB y jack con tuerca.'],['Base','R01–06, L02–03','Base, tapa, pie, 2 topes, 4 patines, 2 arandelas y 2 calcos.'],['Pilas','C1–C4, BAT1–2','2 resortes, 2 contactos de botón y 2 celdas.'],['Pendientes','W1–4, tact switches','Definir mazos, terminales y retención tras la selección de la placa.']],10.1,11)
note('Tornillos de referencia','Las medidas indican diámetro nominal por longitud bajo cabeza. Los volúmenes no modelan la hélice ni la impronta. T03 usa rosca métrica existente. Los demás representan tornillos para plástico a seleccionar.')
note('Revisión digital','Se cruzaron 40 grupos geométricos en posición cerrada. Los seis pares con intersección superior a 0,001 mm³ corresponden a tornillos y sus alojamientos. Las comprobaciones no abarcan partes ausentes ni garantizan la resistencia del material.')
note('Pie abierto','Se revisaron 14 posiciones de 0° a 65°, cada 5°. No se detectó volumen común con base, topes, patines, tapa ni etiqueta trasera. Falta verificar el movimiento continuo, la fricción y la estabilidad al accionar las teclas.')
note('Orden de trabajo','Primero fijar los ejes de D01 y B02. Después adaptar las dos placas y recién entonces completar el interior de las teclas. Mantener los esquemáticos en cola hasta confirmar la revisión eléctrica.')
end()
sheet('I–01','Archivos y criterios de revisión','Guía de reconstrucción')
tbl(21,46,[66,95,107],[['Fuente local','Referencia','Uso recomendado'],['OLED_25742.pdf','Waveshare 2.42inch OLED Module','Usar el plano de una página y el STP de la carpeta OLED.'],['Jack.pdf y Jack.stp','Neutrik NMJ4HFD2','Comparar terminales con el plano ST-NMJ4HFD2.'],['SPK.pdf, pág. 2','Same Sky CMS-2207-18SP','Cuerpo, pestaña, terminales y luz de membrana.'],['MIC.pdf, pág. 2','Same Sky CMC-9745-44P','Polaridad vista desde atrás y altura de cápsula.'],['AAA.pdf, franja inferior','Keystone 5203 y 5225','Contacto de resorte y botón sin lengüeta. Cotas en pulgadas.'],['JS.pdf, pág. 5','C&K JS102011SAQN','Carrera, actuador y referencia de montaje SMD.']],10.3,13)
cap(22,161,'Referencias en línea    /    seleccionar el nombre para abrir el documento')
for j,(name,url) in enumerate([('Waveshare   ·   recursos y selección I²C','https://www.waveshare.com/wiki/2.42inch_OLED_Module'),('Neutrik   ·   plano, circuito y modelo 3D','https://www.neutrik.com/en/product/nmj4hfd2'),('Keystone   ·   contactos de pilas','https://www.keyelco.com/pdfs/p10.pdf'),('Same Sky   ·   parlante','https://www.sameskydevices.com/product/resource/cms-2207-18sp.pdf'),('Same Sky   ·   micrófono','https://www.sameskydevices.com/product/resource/cmc-9745-44p.pdf'),('Energizer   ·   envolvente E92','https://energizer.com/lat/puerto-rico/wp-content/uploads/sites/15/2024/05/e92-1119_AAA.pdf')]):
 x=23+(j%2)*132;y=178+(j//2)*15;t(x,y,name,11,'b',G);line(x,y+2,x+117,y+2,Q);c.linkURL(url,(x*mm,(297-y-2)*mm,(x+120)*mm,(297-y+5)*mm))
t(23,231,'Control de escala al imprimir A3 al 100 %',12,'i');dx(24,124,253,247,'100 mm');line(24,253,124,253,N,.65)
note('SolidWorks 2019','Abrir el STEP como referencia de volumen en mm. Medir 138 entre las caras laterales del cuerpo. No usar la caja global del conjunto como cota de carcasa. El STEP se reabrió en Open CASCADE con 40 grupos y 255 sólidos. Sin historial paramétrico ni relaciones nativas.')
note('Piezas independientes','Recrear cada pieza con el mismo origen global. Fijar el frente y relacionar los apoyos planos. Centrar un taladro y orientar con otro sin sobrerrestringir. Crear configuraciones cerrado, servicio y pie abierto.')
note('Altium Designer 21','Importar los DXF de A y B a una capa mecánica, en mm, sin reescalar. Verificar 118 y 29 de ancho. Seleccionar solo PERFIL para definir el borde de placa. Colocar las huellas del fabricante por separado.')
note('Vigencia de esta revisión','R02 sustituye al anteproyecto anterior en nombre, dimensiones, pantalla y controles. Mantener pendientes el interior de los botones, el cableado real y los esquemas. Fecha límite informada para el proyecto, 16 de diciembre de 2026.')
end()
c.save()
def new(name):
 global doc,ms,fn
 fn='DXF/'+name+'.dxf';doc=ezdxf.new('R2010');doc.units=4;ms=doc.modelspace()
 for label,color in [('PERFIL',7),('PASANTE',3),('REBAJE',4),('REFERENCIA',8),('RESERVA',1),('POSTE',5)]:doc.layers.add(label,color=color)
def save():
 assert len(doc.audit().errors)==0;doc.saveas(fn)
def poly(points,l='PERFIL'):ms.add_lwpolyline(points,close=True,dxfattribs={'layer':l})
def circle(x,y,r,l='PASANTE'):ms.add_circle((x,y),r,dxfattribs={'layer':l})
def rr(x,y,w,h,r,l='PERFIL'):
 b=math.tan(math.pi/8);u=x+w;v=y+h
 ms.add_lwpolyline([(x+r,y,0),(u-r,y,b),(u,y+r,0),(u,v-r,b),(u-r,v,0),(x+r,v,b),(x,v-r,0),(x,y+r,b)],format='xyb',close=True,dxfattribs={'layer':l})
new('A01_Altium')
poly([(22,67),(118,67),(118,0),(0,0),(0,33),(22,33)])
for x,y in Apts:circle(x-10,70-y,1.15)
for x,y in Opts:circle(x-10,70-y,1.4)
for x in (19,21):circle(x-10,24.58,.45,'RESERVA')
for x in keys:circle(x-10,13,2,'REFERENCIA')
rr(28.25,25,61.5,39.5,1.25,'REFERENCIA');circle(106,44,12.5,'REFERENCIA');save()
new('B01_Altium');poly([(0,0),(29,0),(29,25.2),(0,25.2)])
for x,y in Bpts:circle(x-2,36-y,1.15)
for x,y in Jpts:
 circle(x-2,36-y,.75,'RESERVA');ms.add_point((x-2,36-y),dxfattribs={'layer':'REFERENCIA'})
save()
new('F01_Frente');rr(0,0,138,90,9);rr(36.5,44,65,42,3,'REBAJE');rr(40.25,52.5,57.5,30,1,'PASANTE')
for a,b in SP:circle(a,90-b,.8)
for a,b in MI:circle(a,90-b,.5)
for i,x in enumerate(keys):
 w=16.6 if i==5 else 14.6;rr(x-w/2,26.7,w,12.6,4.3,'RESERVA')
for x,y in posts+Apts:
 circle(x,90-y,3.1 if (x,y) in posts else 2.5,'POSTE');circle(x,90-y,.9 if (x,y) in posts else .8,'REFERENCIA')
save()
new('R01_Base_desde_frente');rr(0,0,138,90,9);rr(2,2,134,86,7,'REBAJE');rr(10,2.5,118,16,2,'REBAJE');rr(15,4,108,13,1.5,'PASANTE')
for x,y in posts:circle(x,90-y,3.1,'POSTE');circle(x,90-y,2.45,'REBAJE');circle(x,90-y,1.25)
for x,y in Bpts:circle(x,90-y,2.45,'POSTE');circle(x,90-y,.8,'REFERENCIA')
for x in [12.5,125.5]:circle(x,10.5,2.4,'POSTE');circle(x,10.5,.8,'REFERENCIA')
save()
new('R02_Tapa');rr(0,0,117.5,15.5,1.75)
for x in (2.25,115.25):circle(x,7.75,1.1)
save()
new('R03_Soporte_operaciones')
for x in [0,69.4]:rr(x,0,6,54,2)
rr(3,0,69.4,6,1,'REFERENCIA');save()
new('F03_Cinta');rr(0,0,64,41,2.5);rr(2.75,7.5,58.5,31,1.5,'PASANTE');save()
for name,w,h,r in [('F02_Visor',64.4,41.4,2.7),('K01_05_Silicona',14,12,4),('K06_Silicona',16,12,4),('L01_Marca',20,7,1),('L02_Datos',58,24,2),('L03_Pilas',72,8,1),('R04_Tope',13,4,1.5),('R05_Patin',7,6,2)]:
 new(name);rr(0,0,w,h,r);save()
for name,d,di in [('M02_Tubo',11,7.8),('P02_Aro',22.4,19.6),('P03_Apoyo',14.6,6),('D02_Separador',4.7,2.8),('R06_Arandela',4,2.2)]:
 new(name);circle(d/2,d/2,d/2,'PERFIL');circle(d/2,d/2,di/2);save()
os.makedirs('Pegatinas',exist_ok=True)
for name,w,h,r,bg,labels in [('L01_Marca',20,7,1,M,[(10,5,4,'TRST6',N)]),('L02_Datos',58,24,2,D,[(29,6,4,'TRST6',M),(29,11,2.4,'AFINADOR Y METRÓNOMO',W),(29,16,2.5,'3 V CC    /    2 × AAA   ·   LR03',W),(29,21,1.8,'LORENZO NAPOLI   ·   6.º B   ·   PROYECTO FINAL',W)]),('L03_Pilas',72,8,1,L,[(36,5.4,3.7,'+    AAA    −      |      +    AAA    −',N)])]:
 with open('Pegatinas/'+name+'.svg','w',encoding='utf8') as f:
  f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" rx="{r}" fill="#{bg}"/>')
  for a,b,size,s,col in labels:f.write(f'<text x="{a}" y="{b}" font-size="{size}" font-weight="bold" xml:space="preserve" font-family="Arial" text-anchor="middle" fill="#{col}">{s}</text>')
  f.write('</svg>')
for f in glob.glob('DXF/*'):
 a=ezdxf.readfile(f);assert a.units==4 and not a.audit().errors
print(len(SP),len(glob.glob('DXF/*')))
