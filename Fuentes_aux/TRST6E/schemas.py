import sys;sys.path.append('tmp/TRST6E/python')
from circuit import pcs,nets,local
import math,os,glob

from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit,ImageReader
from PIL import Image
os.chdir('output/TRST6_R03')

for k,n in [('r','calibri'),('b','calibrib'),('s','georgia'),('i','georgiai'),('m','consola'),('t','trebucbd')]:fm.registerFont(TTFont(k,'C:/Windows/Fonts/'+n+'.ttf'))
N='193039';G='176B60';M='9DE6CA';L='E8F3EF';A='C46641';P='617580';Q='C8D5D7';W='FFFFFF';D='394951';B='111F29';F='F1F4F3'
c=Canvas('Electronica/TRST6_Esquemas_R03.pdf',pagesize=(420*mm,297*mm))
c.setTitle('TRST6   /   Esquemas de conexión');c.setAuthor('Lorenzo Napoli')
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
 for x,a,b in [(18,'PROYECTO FINAL    ·    PÍO IX','Lorenzo Napoli   /   6.º B Electrónica'),(131,'CONJUNTO',scope),(228,'ESTADO','Esquema   ·   R03'),(306,'ESCALA   /   mm',scale),(357,'FECHA','09.12.26'),(389,'HOJA',f'{pg:02d}')]:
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

done=[]
def symbol(ref,x,y,w=84,step=7):
 a=pcs[ref];done.append(ref);pins=list(a['pins'].items());n=len(pins)
 t(x,y,ref,12,'b',G);t(x+w,y,a['val'],10,'b',N,1)
 box(x+27,y+3,w-54,n*step+3,1,F,N)
 for j,(num,(name,net)) in enumerate(pins):
  yy=y+5+step*(j+.5)
  line(x+20,yy-1,x+27,yy-1,G);t(x+19,yy,net,9,'m',A if net=='NC' else G,1)
  t(x+29,yy,num,9,'m');t(x+w-29,yy,name,9,'m',N,1)
  if net=='NC':line(x+19,yy-2,x+21,yy,A);line(x+19,yy,x+21,yy-2,A)
 return y+n*step+16
def branch(ref,x,y):
 a=pcs[ref];done.append(ref);v=list(a['pins'].items());assert len(v)==2
 t(x+29,y+1,v[0][1][1],9.7,'m',G,1);t(x+59,y+1,v[1][1][1],9.7,'m',G)
 line(x+30,y,x+39,y);line(x+49,y,x+58,y)
 mid(x+44,y-3.1,ref+'  '+a['val'],9,'b')
 t(x+34,y+3.1,'1',7.8,'m',P);t(x+53,y+3.1,'2',7.8,'m',P)
 if ref.startswith('C'):
  line(x+39,y,x+43,y);line(x+45,y,x+49,y)
  for i in [43,45]:line(x+i,y-2,x+i,y+2,N,.55)
 elif ref=='L1':
  for i in range(4):c.arc((x+39+2.5*i)*mm,(297-y-1.25)*mm,(x+41.5+2.5*i)*mm,(297-y+1.25)*mm,0,180)
 else:
  box(x+39,y-1.5,10,3,0,L,N)
  if ref.startswith('RV'):line(x+41,y+2.1,x+47,y-2.1)
def wires(section,x,y):
 for ref,a in pcs.items():
  if a['section']==section and ref.startswith('W'):
   done.append(ref);t(x,y,ref+'.1',10,'b');line(x+13,y-1,x+25,y-1,G);t(x+26,y,list(a['pins'].values())[0][1],10,'m',G);t(x+52,y,a['val'],9.8);y+=7
def rest(section,cols):
 ls=[r for r,a in pcs.items() if a['section']==section and r not in done]
 for x,y,n in cols:
  for i in range(n):
   if not ls:break
   branch(ls.pop(0),x,y+14*i)
 assert not ls,ls
def finish(*notes):
 for a,b in notes:note(a,b)
 end()
sheet('E–00','TRST6   /   Esquemas de conexión','Guía de captura en AD21')
tbl(21,48,[30,88,150],[['Hoja','Bloque','Qué se dibuja'],['A1','Entrada y regulación','Dos AAA, protección, interruptor, alimentación y medida.'],['A2','Microcontrolador','Los 48 terminales, pad inferior, cuarzo, arranque y SWD.'],['A3','Captación acústica','Dos operacionales dobles, referencia y preamplificación.'],['A4','Instrumento','Entrada de alta impedancia y detección del plug.'],['A5','Interfaz','OLED, seis teclas y sus resistencias.'],['A6','Salida','PWM, filtro, amplificador y parlante en puente.'],['B1','Placa de entrada','Jack, protección y cable a J3 de A.']],11,13)
cap(22,167,'Correspondencia física de mazos   /   no unir por coincidencia de nombres entre proyectos')
tbl(21,174,[46,82,140],[['Mazo','Extremo en A','Destino'],['Entrada','J3.1 / J3.2 / J3.3','B: W101.1 / W102.1 / W103.1, respectivamente.'],['Alimentación','J1.1 positivo, J1.2 negativo','BAT1+ a J1.1, BAT1− a BAT0+, BAT0− a J1.2.'],['Pantalla','W1 a W7, un pad cada uno','H1 o P1, terminales 1 a 7 en el mismo orden.'],['Parlante','J4.1 / J4.2','P01 positivo / negativo. Ningún terminal a GND.']],10.5,13)
finish(('Lectura de los esquemas','Una etiqueta verde identifica una red. Dentro de la misma placa todas las etiquetas idénticas se conectan. NC identifica un pin intencionalmente libre. No crear una red llamada NC. Los terminales se numeran como en AltiumLib.'),
('En Altium Designer 21','Crear dos proyectos PCB separados. Para A usar un SchDoc por bloque y alcance global de identificadores de red, o colocar todos los bloques en una hoja. Para B usar una hoja. Cablear cada etiqueta al extremo eléctrico del pin.'),
('Control independiente','106 referencias, 298 posiciones de pin. A tiene 55 redes y B tiene 3. Los archivos NET son de referencia en texto Protel. No generan por sí solos esquemas gráficos. Usar Pines.tsv y el explorador local para comparar la captura.'),
('Nivel de validación','Se verificaron designadores, nodos y números de pad contra las bibliotecas leídas. Quedan por ejecutar el ERC, la revisión de huellas, las pruebas de alimentación y el ensayo analógico.'))
sheet('A1','Dos AAA y alimentación de 3,3 V','Entrada y convertidor')
y=51
for ref in ['J1','F1','Q1','SW1']:y=symbol(ref,19,y)
symbol('U1',110,51);symbol('L1',110,157)
rest('A1',[(203,57,12)])
finish(('Polaridad y biblioteca','Q1 es un MOSFET P invertido para bloquear pilas al revés. Usar el símbolo MOSFET P y SOT23 de Transistores y Fets juntos. Altium 1/2/3 son G/D/S. En la ficha física 1/2/3 son G/S/D. El pad superior local 2 es el drenador físico 3.'),
('Arranque','SW1.2 es común. Posición 2–3 habilita U1. En 2–1 se descarga RUN. VINA y VIN van a VBAT protegida. PS/SYNC alto fuerza PWM para reducir las variaciones de modo. FB vuelve a la salida de 3,3 V.'),
('Disposición','C1 a VIN, C2 a VINA y C3/C4 a VOUT. L1 solo entre los dos nodos de conmutación. Unir PGND, GND y pad 11 al plano común. Evitar cobre de señal bajo L1.'),
('Batería','BAT_ADC mide RUN/2. A 3 V se esperan 1,50 V. Usar tiempo de adquisición largo y filtrar por software. El apagado automático es reposo del MCU con OLED y audio apagados. OFF en SW1 deshabilita físicamente el convertidor.'))
sheet('A2','Procesador, arranque y depuración','STM32F401CCU6')
done.append('U2')
for i,(num,(name,net)) in enumerate(pcs['U2']['pins'].items()):
 x=20+83*(i//25);y=58+7.25*(i%25)
 if i in (0,25):t(x,48,'U2   /   pines '+('1–25' if not i else '26–49'),11,'b',G)
 box(x,y-4,41,7,0,F,None);t(x+2,y,num,10,'m');t(x+11,y,name,9.4,'m');line(x+41,y-1,x+51,y-1,G);t(x+53,y,net,10,'m',G if net!='NC' else A)
symbol('J2',201,46,89,5.2)
rest('A2',[(201,95,12),(109,235,2),(20,241,2)])
finish(('Reloj y alimentación','Y1 es de 8 MHz y CL de 8 pF. C14/C15 de 12 pF presuponen 2 pF parásitos. C6/C7/C8 en los pines 24/36/48, C9 en 1. C11 de 4,7 µF exclusivamente entre VCAP1 y GND. No conectar VCAP1 a V33.'),
('Programación','J2 orden 1 VTref, 2 SWDIO, 3 SWCLK, 4 GND y 5 NRST. Usar contacto temporal con el equipo alimentado, sin introducir 5 V. BOOT0 y PB2 quedan bajos. No poblar J2 como conector permanente si supera el espacio disponible.'),
('Recursos','PA0/1/2 son ADC1_IN0/1/2. TIM2 TRGO a 16 kHz con reloj de temporizador de 84 MHz, PSC 0 y ARR 5249. PA6 usa TIM3_CH1 AF2. PB6/7 usan I²C1 AF4. Deshabilitar JTAG conservando SWD.'),
('Tierra','Pad inferior 49, VSS y VSSA al mismo plano. R5 alimenta VDDA. El pin 6 es la salida del oscilador PH1. No conectar los pines NC entre sí.'))
sheet('A3','Micrófono y referencia analógica','Captura acústica')
symbol('U3',19,52);symbol('U4',19,135);symbol('MK1',19,216)
rest('A3',[(110,56,10),(202,56,10)])
finish(('Dos dobles','Abrir TLV9062.Schlib y asociar SOIC8 de Circuitos Integrados. Colocar ambas unidades por encapsulado con la misma referencia. U3A repite MID como VM. U3B realiza la primera ganancia y U4A la segunda. U4B atiende el jack en A4.'),
('Cápsula','MK1.1 recibe polarización a través de R12. MK1.2 es negativo y carcasa. C22 bloquea la continua y R13 vuelve a centrar la señal en VM. MID y VM deben medir cerca de 1,65 V. No unir VM a la manga del jack.'),
('Ganancia','U3B aporta 1 + 20k/1k = 21. U4A aporta 1 + 39k/10k = 4,9. Total nominal 102,9 en banda media. C23 limita la ganancia superior. Comprobar recorte con pulsaciones fuertes.'),
('Filtro','R18 y C24 generan un polo de 2,34 kHz. Filtrar antes del diezmado digital. El filtro analógico simple no garantiza el rechazo de cualquier señal sobre Nyquist.'))
sheet('A4','Guitarra por cable y detección','Instrumento y conmutación')
symbol('J3',21,55);symbol('D1',21,106)
rest('A4',[(114,58,5),(206,58,6)])
tbl(22,159,[55,95,118],[['Señal','Origen','Destino y estado'],['IN_BIAS','C25 y R20','U4.5, referencia VM. D1 limita excursiones.'],['IN_OUT','U4.7 y U4.6','Realimentación unitaria. R21 hasta PA1.'],['DET bajo','SN y S cerrados en B','Sin plug. Tomar MIC_ADC.'],['DET alto','SN se abre al insertar','Con plug. Tomar IN_ADC.']],10.8,15)
finish(('Protección de entrada','Usar BAV199 con SOT23 de Diodos. La unión central del encapsulado es la pata física 3 y corresponde al pad superior 2 local. El pad 1 va a GND y el pad 3 local al positivo. No cambiar por una huella SOT23 genérica sin reasignar.'),
('Nivel esperado','Una señal de 1 V pico queda centrada en 1,65 V. La impedancia la domina R20 de 1 MΩ. El circuito admite instrumento, no una salida de potencia.'),
('Selección','R23 mantiene DET alto con el contacto abierto. Revisar continuidad en el jack real. Al cambiar de fuente esperar 30 ms, descartar la ventana y adquirir otra. Mantener JACK sin lectura cuando el cable está libre.'),
('Cableado','J3 es PicoBlade de tres vías. W101, W102 y W103 son pads soldados en B. Llevar masa entre las líneas y mantener el mazo lejos del convertidor y del par del parlante.'))
sheet('A5','Pantalla y seis pulsadores','Interfaz del usuario')
wires('A5',23,51)
for j in range(6):symbol('SW'+str(j+2),114+(j%2)*90,51+(j//2)*65)
rest('A5',[(18,110,10)])
finish(('Waveshare 25742','Usar el cable original y soldar sus extremos a los pads W1–W7. Configurar los dos puentes de 0 Ω en I²C. DC bajo fija 0x3C de 7 bits. CS bajo. Mantener reset bajo al inicio y liberarlo antes de inicializar SSD1309.'),
('Advertencia de interfaz','El plano del módulo muestra R3/R4 de 4,7 kΩ y un TXB0108. TI desaconseja ese traductor con I²C. No duplicar pull-ups. Verificar la revisión real y el ACK a 100 kHz. Ver la alternativa documentada en E–03 si no responde.'),
('Tact switches','En TL1105AF160Q los pines 1 y 2 forman un contacto y 3 y 4 el otro. Unir cada par a su propia red. Una pulsación lleva la entrada a cero. Aplicar antirrebote de 20 ms. No cargar salidas altas en esos pines.'),
('Altura sin cerrar','TACTILE_SWITCH es la referencia eléctrica de la biblioteca. Su altura nominal de 5 mm no define el vástago de silicona. Confirmar la tecla física y los taladros antes de fijar el interior de K1–K6.'))
sheet('A6','Clic de metrónomo y parlante','Salida en puente')
symbol('U5',20,55);symbol('J4',20,155)
rest('A6',[(112,57,7),(204,57,6)])
pic('speaker3',24,187,65,63);pic('acoustic3',111,164,165,86)
finish(('Señal de entrada','TIM3 a 84 MHz, PSC 0 y ARR 511 producen 164,06 kHz. Fijar 50 % antes de habilitar U5. R31/C30 y R32/C31 filtran. Las dos ramas de 3,3 nF y 150 kΩ dan acoplamiento simétrico con corte próximo a 322 Hz.'),
('Habilitación','PB0 en cero apaga U5. Arrancar con nivel mínimo. En modo combinado y micrófono activo apagar el amplificador. Usar solo pulso visual. C34 y C35 junto a los pines de alimentación.'),
('Salida diferencial','Conectar J4.1 al positivo y J4.2 al negativo del CMS-2207-18SP, 8 Ω y 1 W. Trenzar ambos hilos. Ningún terminal va a masa. Medir con sonda diferencial o dos canales referidos al GND de la placa y restar.'),
('Límite inicial','Ganancia nominal 2. Para 0,10 W sobre una resistencia de 8 Ω se requieren 0,894 V RMS diferenciales de audio filtrado. Verificar corriente y rizado de 3,3 V con pilas a baja tensión.'))
sheet('B1','Jack mono y salida a la placa A','Placa auxiliar B')
symbol('J101',21,55);wires('B1',115,58);rest('B1',[(205,59,2)])
pic('entrada',24,110,108,138)
tbl(135,120,[24,27,39,57],[['Pad','Metal','Red','X / Y global'],['1','T','B_TIP','19,05 / 29,115'],['2','TN','Abierto','19,05 / 12,885'],['3','S','GND','6,35 / 29,115'],['4','SN','B_DET','6,35 / 12,885']],10,14)
cap(137,206,'Vista de componentes con boca hacia la izquierda.')
t(137,216,'Los números 1 a 4 son convenciones de este proyecto.',10)
finish(('Jack Neutrik','Usar NMJ4HFD2. La vista de referencia del fabricante apunta a la derecha. Rotar 180° en el montaje indicado. Verificar T, TN, S y SN por continuidad antes de fijar el símbolo. TN queda libre, con su pad soldado.'),
('Estado de reposo','Sin plug, T debe cerrar contra TN y S contra SN. Con el plug insertado se abren los dos contactos normales. La punta del plug llega a T y el cuerpo a S. No soldar puentes entre los contactos de corte.'),
('Protección','Colocar RV101 y RV102 próximos al conector. Ambos son bidireccionales. Conexiones cortas hacia la masa de S. El comportamiento frente a ESD no fue ensayado.'),
('Perforación','Neutrik indica Ø1,40. El STEP deja Ø1,50 como reserva mecánica para revisar la tolerancia. No copiar esa reserva como taladro acabado sin verificar ajuste, metalizado y anillo.'))
assert set(done)==set(pcs) and len(done)==len(pcs)
sheet('E–01','Selección en la biblioteca','AltiumLib y excepciones')
tbl(21,46,[40,82,145],[['Ref.','Símbolo / modelo','Huella y acción'],['U1','TPS63031DSKR','DSK0010A_TR. TI pág. 25. Pad inferior 11.'],['U2','STM32F401CCU6','UFQFPN48_7X7_TR. Paso 0,50 mm. ST pág. 118.'],['U3 y U4','TLV9062IDR','Unir TLV9062.Schlib y SOIC8.PcbLib de Circuitos Integrados.'],['U5','TPA2005D1DGNR','DGN0008G_TR. TI pág. 41. Pad inferior 9.'],['SW1','JS102011SAQN','Crear desde el dibujo superior de la pág. 5 de C&K.'],['MK1','CMC-9745-44P','Crear dos pads y el cuerpo cilíndrico. Same Sky pág. 2.'],['J101','NMJ4HFD2','Cuatro pads. Usar Jack.stp y plano Neutrik.']],10.8,14)
cap(22,174,'Selección de conectores y terminales')
tbl(21,181,[40,86,141],[['Ref.','Placa','Mazo'],['J1 y J3','Molex 53398 de 2 y 3 vías','Carcasas 51021-0200 y 51021-0300. Crimpar 50058-8000 con AWG 28.'],['J4','JST S2B-PH-K-S','PHR-2 y terminales SPH-002T-P0.5S con AWG 26.'],['J2','SIP5_MM','Tira de prueba removible de paso 2 mm.'],['W','PIN_CABLE_0.7','Pad individual de soldadura. No montar otro conector.']],10.4,12)
finish(('Cobertura','De 106 referencias, 98 tienen entrada directa en gl_LIB.DBLib. Dos combinan símbolo y huella existentes. Las otras seis requieren piezas locales. Los nombres terminados en _TR son propuestos. No se crearon SchLib ni PcbLib nativas.'),
('Coincidencias rechazadas','La huella QFN48EP encontrada tiene paso 0,40 y centro de 4 × 4. U2 exige paso 0,50 y centro de 5,60 × 5,60. TPS63051RMWR requiere 2,5 V mínimos, por lo que no se sustituyó el TPS63031 de 1,8 V mínimos.'),
('Huellas nuevas','Huellas_proyecto.tsv contiene los centros y tamaños de cobre en mm. X a derecha, Y hacia arriba. Verificar capas de pasta y máscara, vías térmicas y tolerancias con los dibujos originales. Los modelos del archivo de biblioteca no garantizan asociación por huella.'),
('Trazabilidad','Buscar la clave exacta de BOM_Altium.tsv en el campo Part Number. No reemplazar por otro componente de nombre parecido. W y J2 pueden marcarse sin montaje.'))
sheet('E–02','Correspondencia con AltiumLib','Claves de búsqueda',wide=True)
from collections import defaultdict
by=defaultdict(list)
for ref,a in pcs.items():
 if a['src']=='DBLib':by[a['key']].append(ref)
print('keys',len(by))
for j in range(2):
 data=[['Referencias','Part Number exacto','Huella']]
 for k,rs in list(by.items())[j*21:(j+1)*21]:
  data.append([', '.join(rs),k,pcs[rs[0]]['fp']])
 print('table end',tbl(17+j*196,42,[62,84,47],data,9.3,9))
end()
sheet('E–03','Puesta en marcha y puntos abiertos','Controles anteriores al ruteo')
tbl(21,48,[49,110,111],[['Prueba','Procedimiento','Resultado esperado'],['Sin energía','Inspeccionar orientación de Q1 y D1. Revisar los pads expuestos y la continuidad de los cables.','Sin cortos V33–GND. SPK_P y SPK_N aislados de GND.'],['Alimentación','Usar fuente limitada y 3 V en J1. Verificar polaridad antes de energizar.','RUN en alto al encender, V33 cerca de 3,3 V, VM a mitad y BAT_ADC próximo a 1,5 V.'],['Programación','Conectar SWD por nombre. Comprobar reset, identificación del MCU y funcionamiento con HSI antes de activar HSE.','Detectar U2. Reloj externo de 8 MHz. No alimentar desde dos fuentes.'],['Pantalla','Conectar cable original por nombre. Confirmar 3,3 V, reset y ambos puentes. Verificar START, dirección y ACK.','Respuesta en 0x3C. Comprobar niveles y flancos con instrumentación.'],['Entradas','Medir sin plug y con plug. Pulsar SW2 a SW7. Observar ADC con ambas fuentes.','DET pasa de 0 a 1. Cada tecla da cero al pulsar. Ambos ADC en torno a la mitad sin señal.'],['Salida','Cargar con resistencia de 8 Ω de potencia adecuada. Activar AMP_EN y aumentar nivel de a poco.','Medir en diferencial. Verificar la tensión de pilas antes de conectar P01.']],10.8,20)
cap(22,228,'Verificación realizada en los archivos')
t(22,239,'298 terminales en el registro. Las dos netlists contienen 280 terminales conectados y se dejan 18 abiertos.',11)
t(22,249,'La lectura de símbolos y pads fue externa a Altium. No se ensayaron placas ni se compiló un proyecto nativo.',11)
finish(('Si no responde el OLED','Confirmar primero que el integrado del módulo es realmente TXB0108PWR. La hoja de Waveshare y la recomendación de TI sobre buses abiertos no coinciden. No usar otro traductor sin revisar los pines.'),
('Alternativa de ingeniería','Solo para la revisión mostrada en OLED.pdf, operando a 3,3 V y con niveles compatibles comprobados: retirar U3 del módulo y puentear sus pads 4–17, 5–16, 6–15, 7–14 y 8–13. Se conservan R3/R4 del módulo. No puentear la alimentación ni intervenir U3 de la placa A. Revalidar el bus.'),
('Límites del diseño','Esta alternativa queda pendiente de ensayo. La PCB de referencia mecánica incluye contorno y taladros, sin ubicación final de los conectores ni rutas. Las huellas de los pulsadores se han elegido eléctricamente. Esperar la placa para definir su cara interior.'),
('Documentación','Usar las fichas adjuntas y la sección 7.3.4 de TXB0108 de TI. Revisar los pines físicos antes de enviar a PCB.'))
c.save()
