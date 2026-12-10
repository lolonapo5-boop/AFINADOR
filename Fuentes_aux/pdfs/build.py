from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from xml.sax.saxutils import escape
import os
for f,n in [('R','arial'),('B','arialbd'),('M','consola'),('MB','consolab')]:fm.registerFont(TTFont(f,'C:/Windows/Fonts/'+n+'.ttf'))
W,H=A4
ink='#122D39'; teal='#006D68'; sea='#A5F1D5'; paper='#F3F6F4'; white='#FFFFFF'; muted='#415F68'; coral='#AD482F'; pale='#DDF5EC'
def box(x,y,w,h,col,r=0):
 c.setFillColor(HexColor(col));c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
def line(x,y,u,v,col=ink,l=.8):
 c.setLineWidth(l);c.setStrokeColor(HexColor(col));c.line(x,H-y,u,H-v)
def dot(x,y,r,col):
 c.setFillColor(HexColor(col));c.circle(x,H-y,r,stroke=0,fill=1)
def t(x,y,s,size=11,f='R',col=ink,a=0):
 c.setFillColor(HexColor(col));c.setFont(f,size);w=fm.stringWidth(s,f,size)
 if x+(1-a)*w>W-18 or x-a*w<15:print('WIDTH',pg,s)
 c.drawString(x-w*a,H-y,s)
def start(num,title):
 global c,pg,series
 c=canvas.Canvas('output/pdf/'+num+'.pdf',pagesize=A4);c.setTitle(title);c.setAuthor('Lorenzo Napoli');pg=0;series=title
def page(tag,title,sub=''):
 global pg,y
 pg+=1;box(0,0,W,H,white);box(0,0,W,7,teal)
 t(42,39,'TRASTE   /   T6',12,'B',teal);t(553,39,series.upper(),9,'MB',muted,1)
 line(42,53,553,53,'#B9CDC9')
 t(42,81,tag.upper(),10,'MB',teal);t(41,114,title,24,'B')
 y=132
 if sub:p(sub,12.3,17,muted,11)
def end():
 if y>787:print('HEIGHT',series,pg,y)
 print(pg,int(y))
 line(42,798,553,798,'#B9CDC9');t(42,818,'LORENZO NAPOLI     /     6.º B · ELECTRÓNICA     /     PÍO IX',8.5,'MB',muted)
 t(553,818,'%02d'%pg,10,'MB',teal,1);c.showPage()
def para(s,x,top,w,size=11,lead=15,col=ink,f='R'):
 q=Paragraph(escape(s),ParagraphStyle('s',fontName=f,fontSize=size,leading=lead,textColor=HexColor(col),splitLongWords=1));h=q.wrap(w,999)[1];
 if top<850:q.drawOn(c,x,H-top-h)
 return h
def p(s,size=11.2,lead=15.6,col=ink,g=9):
 global y
 y+=para(s,42,y,511,size,lead,col)+g
def h(s):
 global y
 t(42,y+15,s,14,'B',teal);y+=23
def call(label,s):
 global y
 ht=para(s,53,900,486,10.7,14.5)
 box(42,y+3,511,ht+39,pale,6);t(55,y+21,label,10,'MB',teal);para(s,55,y+28,484,10.7,14.5);y+=ht+54
def table(widths,rows,sz=10):
 global y
 for i,row in enumerate(rows):
  top=y;x=42;lh=sz*1.32
  ht=max(para(s,0,920,w-16,sz,lh,ink,'B' if not i or not j else 'R') for j,(w,s) in enumerate(zip(widths,row)))+14
  box(x,y,511,ht,ink if not i else (paper if i%2 else '#E7EFED'))
  for j,(w,s) in enumerate(zip(widths,row)):
   para(s,x+8,y+6,w-16,sz,lh,white if not i else (teal if not j else ink),'B' if not i or not j else 'R');x+=w
  y+=ht
 y+=11
def flow(labels):
 global y
 w=511/len(labels)
 for j,(a,b) in enumerate(labels):
  x=42+w*j;box(x,y,w-4,53,teal if j==0 else ink,5);t(x+w/2-2,y+21,a,10,'B',white,.5);t(x+w/2-2,y+38,b,9,'M',sea,.5)
 y+=67
def face(x,top,k,detail=False):
 def b(a,d,w,z,col,r=0):box(x+a*k,top+d*k,w*k,z*k,col,r*k)
 def tx(a,d,s,sz,col=white):t(x+a*k,top+d*k,s,sz*k,'MB',col,.5)
 def cir(a,d,r,col):dot(x+a*k,top+d*k,r*k,col)
 b(0,0,118,78,ink,7);b(1.2,1.2,115.6,75.6,'#21434E',6)
 b(0,13,2,14,'#ABC1C4');tx(17,11,'TRASTE',4.7,sea);tx(17,21,'T6',7);tx(17,28,'IN  6.35',2.4)
 b(36,5,45,37,'#0B202B',3);b(42,12,33,22,'#07181E',1)
 tx(58.5,16,'MIC   440 Hz',2.45,sea);tx(58.5,24,'6  E2',7);tx(58.5,29,'+08  BAJAR',2.75,sea)
 for i in range(-6,7):b(58+i*2.1,30.4,1,2 if i==0 or i==2 else 1,sea if i==2 else muted)
 for i in range(-4,5):
  for j in range(-4,5):
   if i*i+j*j<=17:cir(97+2.45*i,23+2.45*j,.72,'#081E27')
 for j in range(-2,3):cir(17+j*1.7,41,.48,sea)
 tx(17,37,'MIC',2.4,sea)
 for pos,label in zip([15,32,49,66,83,101],['MODO','AJUSTE','−','+','TAP','INICIO']):
  b(pos-6,47,12,10,sea if pos==101 else '#42616C',2.5);tx(pos,53,label,2.65 if len(label)>2 else 4.5,ink if pos==101 else white)
 tx(59,69,'AFINADOR    /    METRÓNOMO',2.8,sea)
 if detail:
  line(x,top-10,x+118*k,top-10);line(x,top-14,x,top-5);line(x+118*k,top-14,x+118*k,top-5);tx(59,-4.5,'118 mm',3,teal)
  v=x+118*k+12;line(v,top,v,top+78*k);line(v-4,top,v+4,top);line(v-4,top+78*k,v+4,top+78*k);t(v+4,top+39*k,'78',9,'MB',teal)
def cover(v,title,subtitle,desc):
 global pg,y
 pg=1;box(0,0,W,H,ink);t(43,51,'COLEGIO PÍO IX     /     PROYECTO FINAL     /     TP 1',10,'MB',sea);t(552,51,v,11,'MB',sea,1)
 t(41,130,'TRASTE',53,'B',white);t(282,130,'T6',53,'B',sea);t(43,170,title,23,'B',white);t(44,195,subtitle,12,'R',sea)
 box(42,224,511,342,'#E4F1ED',14);face(90,257,3.52)
 para(desc,43,595,504,14,20,white);line(43,709,552,709,muted)
 t(43,741,'Lorenzo Napoli',16,'B',white);t(43,763,'6.º B · Electrónica    /    Herramientas de desarrollo de Hardware',11,'R',sea);t(43,803,'DICIEMBRE 2026    •    ANTEPROYECTO DIGITAL    /    REV. 01',9,'M',sea);c.showPage()
def refs(ids):
 global y
 for key in ids:
  a,b,url=links[key];box(42,y,34,26,pale,4);t(59,y+17,key,10,'MB',teal,.5);t(85,y+11,a,10.7,'B');t(85,y+25,b,9.4,'R',muted);t(548,y+18,'ABRIR',9,'MB',teal,1);c.linkURL(url,(42,H-y-32,552,H-y),relative=0);y+=36
links={}
def add(key,a,b,url):links[key]=(a,b,url)
for row in """K1|Korg Argentina · TMR-50, afinador|Modos de medición, restricciones de Sound Back y Sound Out.|https://www.korg.com/ar/products/tuners/tmr_50/page_2.php
K2|Korg Argentina · TMR-50, especificaciones|Rango, memoria, alimentación, exactitud y dimensiones. Indica Ø28 mm.|https://www.korg.com/ar/products/tuners/tmr_50/page_4.php
K3|Korg · TMR-50, manual de usuario|Conexiones, operación, grabación y especificaciones. Ver pp. 18 y 39–40 en inglés.|https://www.korg.com/us/support/download/manual/0/253/1942/
K4|Korg · TM-60|Funciones, rango de tempo, autonomía por modo y tamaño.|https://www.korg.com/us/products/tuners/tm_60/specifications.php
K5|Korg · GA-2|Afinador dedicado de guitarra y bajo. Escala, rango y tamaño.|https://www.korg.com/us/products/tuners/ga_2/specifications.php
K6|BOSS · TU-3|Medidor, modos por cuerda, impedancia de entrada y conmutación de pedal.|https://www.boss.info/UK/products/tu-3/
A1|Android Developers · MediaRecorder overview|Procesamiento de entrada y disponibilidad de UNPROCESSED.|https://developer.android.com/media/platform/mediarecorder
A2|De Cheveigné y Kawahara · YIN (JASA, 2002)|Estimación de la frecuencia fundamental. DOI 10.1121/1.1458024.|https://pubmed.ncbi.nlm.nih.gov/12002874/
E1|STMicroelectronics · STM32F401CC|DS9716, encapsulado UFQFPN48, memoria, alimentación y pines.|https://www.st.com/en/microcontrollers-microprocessors/stm32f401cc.html
E2|STMicroelectronics · RM0368|Reloj, temporizadores, ADC, DMA e interfaces del STM32F401.|https://www.st.com/resource/en/reference_manual/rm0368-stm32f401xbc-and-stm32f401xde-advanced-armbased-32bit-mcus-stmicroelectronics.pdf
E3|Same Sky · CMC-9745-44P|Cápsula electret, condiciones de prueba, curva y plano.|https://www.sameskydevices.com/product/resource/cmc-9745-44p.pdf
E4|Neutrik · NMJ4HFD2|Ficha, dibujo ST-NMJ4HFD2, circuitos de contactos y modelo STP.|https://www.neutrik.com/en/product/nmj4hfd2
E5|Texas Instruments · TLV9064|Amplificador operacional cuádruple. Ver límites y estabilidad.|https://www.ti.com/product/TLV9064
E6|Texas Instruments · TPS63031|Convertidor de 3,3 V. Ver aplicación típica y curvas según tensión de entrada.|https://www.ti.com/lit/ds/symlink/tps63031.pdf
E7|Texas Instruments · TPA2005D1|Etapa mono clase D. Entrada simple, ajuste de ganancia y PCB.|https://www.ti.com/lit/ds/symlink/tpa2005d1.pdf
E8|Same Sky · CMS-2207-18SP|Parlante. Especificaciones en p. 1 y dibujo mecánico en p. 2.|https://jp.sameskydevices.com/product/resource/cms-2207-18sp.pdf
M1|Adafruit · OLED 1,3 pulgadas, producto 938|Dimensiones de placa, superficie activa, interfaz y archivos de diseño.|https://www.adafruit.com/product/938
M2|Omron · B3U|Carrera, fuerza de operación, huella y montaje del pulsador superior.|https://components.omron.com/system/files/2023-01/datasheet_pdf/A162-E1.pdf
M3|Keystone · Contactos deslizantes AAA|Resorte 5203 y botón 5225. Validar compresión y alojamiento.|https://www.keyelco.com/category.cfm/AAA-Cell-Contacts/Slide-In-AAA-Battery-Contacts/id/1214
M4|Energizer · E92|Dimensiones de celda y curvas de descarga según la carga.|https://energizer.com/lat/puerto-rico/wp-content/uploads/sites/15/2024/05/e92-1119_AAA.pdf
M5|JST · PH, paso 2 mm|Carcasas y cabezales de dos, tres y cuatro vías.|https://order.jst-mfg.com/InternetShop/app/pdf_show.php?kbn=1&key=ePH.pdf
M6|C&K · Familia JS|Selector de alimentación JS102011SAQN. Ver selectores deslizantes.|https://www.ckswitches.com/media/2222/shortform.pdf
D1|Altium Designer · Intercambio mecánico|Opciones de exportación STEP y transferencia de cuerpos 3D.|https://www.altium.com/documentation/altium-designer/design-tools-interfacing/mechanical-data-import-export
D2|SOLIDWORKS · Clearance Verification|Verificación de separación mínima entre componentes del ensamble.|https://help.solidworks.com/2011/English/SolidWorks/sldworks/AllContent/SolidWorks/Core/Assemblies/t_Clearances_verifying_in_assemblies.htm""".splitlines():add(*row.split('|'))
start('01_Traste_T6_Ingenieria_rev01','Ingeniería de producto')
cover('01 / 02','Ingeniería de producto','Análisis funcional, electrónica y criterios de verificación','Cómo convertir la vibración de una cuerda en una indicación confiable y compartir el equipo con un metrónomo sin que el parlante engañe al afinador.')
page('01   /   Referentes','Qué hace realmente el TMR-50','El comportamiento externo se puede reconstruir a partir de sus conexiones, modos e incompatibilidades. El circuito interno y el código propietario siguen sin identificar.')
h('Seguir la señal desde el instrumento')
p('Con una guitarra acústica, el micrófono recoge la presión sonora de la cuerda y de la sala. Al conectar un instrumento a INPUT se prioriza la señal del cable. El medidor identifica la nota más cercana y representa el desvío con una aguja. El músico ajusta la clavija y vuelve a pulsar. La lectura pierde sentido si suenan varias cuerdas a la vez. [K1–K3]')
table([102,197,212],[['Modo Korg','Comportamiento observable','Qué permite deducir'],['Meter','Muestra altura y error. A4 se ajusta de 410 a 480 Hz en pasos de 1 Hz.','Necesita una base de tiempo y una referencia ajustable. La aguja no revela el algoritmo.'],['Sound Out','El usuario pide una referencia entre C3 y C6. Se escucha por parlante o auriculares.','Hay generación interna y una ruta de salida. Durante la grabación con afinador se restringe al medidor.'],['Sound Back','Devuelve la referencia más próxima a la entrada. Requiere INPUT o auriculares.','Con el micrófono abierto, los auriculares aíslan la salida. El diseño evita que el equipo se mida a sí mismo.'],['Metrónomo','30–252 BPM, tap tempo, acentos y subdivisiones. Exactitud declarada ±0,3 %.','El pulso necesita temporización independiente de la actualización visual.'],['Grabador','WAV PCM a 44,1 kHz y 16 bits, hasta 100 pistas y unos 20 minutos en 120 MB.','Un canal sin comprimir ocupa 105,84 MB en 20 min. Dos ocuparían 211,68 MB. El cálculo es compatible con mono.']],9.8)
h('Lo que se puede defender en una exposición')
p('Korg declara detección C1–C8 con una senoidal y ±1 cent de exactitud. Una cuerda pulsada cambia durante el ataque y contiene armónicos. Esa ficha tampoco prueba latencia nula. Sin un desarme documentado, atribuirle un STM32, una FFT o un circuito particular sería especulativo.')
call('DOS DOCUMENTOS OFICIALES, DOS DIÁMETROS','El manual en inglés indica Ø23 mm y la ficha argentina Ø28 mm [K2, K3]. Ninguno determina el alojamiento del T6. Para eso manda el dibujo del parlante elegido [E8].')
end()
page('02   /   Alcance','Qué conviene adoptar y qué dejar afuera','El TM-60 es el modelo más cercano al encargo. El TMR-50 sirve para estudiar la interacción entre funciones y el GA-2 para entender cuánto se puede simplificar.')
table([105,194,212],[['Referente','Prestación documentada','Decisión para el T6'],['TMR-50 [K2]','111 × 82 × 18 mm. Dos AAA. Grabación, medición, USB y metrónomo.','Conservar la portabilidad y el acceso directo. Omitir la grabación elimina almacenamiento, gestión de pistas y USB.'],['TM-60 [K4]','111 × 74 × 18 mm. Afinador y metrónomo, parlante de 23 mm.','Usar como referencia de funciones. Declarar cuándo se admite el uso simultáneo.'],['GA-2 [K5]','100 × 60 × 16 mm. Modos guitarra y bajo. Exactitud publicada ±1 cent.','Mostrar número de cuerda además de la nota para distinguir los dos mi.'],['TU-3 [K6]','Pedal con medidor de 21 segmentos, entrada de 1 MΩ y silenciamiento de salida.','Adoptar la alta impedancia. El T6 termina la cadena y carece de salida hacia un amplificador.']],10)
h('Una especificación propia, acotada y comprobable')
p('El T6 se orienta a práctica y clase. El modo guiado identifica las seis cuerdas estándar. El modo cromático cubre 65–500 Hz de fundamental, suficiente para las cuerdas al aire y afinaciones alternativas dentro de esa banda. Se propone A4 de 430 a 450 Hz. El objetivo de banco es ±1 cent en senoidales estables de las seis cuerdas y ±2 cents en el barrido de banda, pendiente de ensayo.')
p('En metrónomo se adoptan 30–252 BPM, ajuste unitario, tap y acento cada 2, 3, 4 o 6 pulsos, o sin acento. Se propone combinar lectura y pulso audible solo al usar cable. Por micrófono el pulso simultáneo queda en pantalla. El T6 prescinde de auriculares, referencia tonal y grabador.')
h('Por qué no sumar Bluetooth')
p('La afinación, el ajuste de tempo y la visualización se resuelven en el equipo. Una aplicación agregaría emparejamiento, antena y mantenimiento sin resolver mejor estas acciones. Una ampliación razonable sería registrar la evolución del error por cuerda, si los usuarios necesitaran esa información.')
call('TELÉFONO Y EQUIPO DEDICADO','Android permite solicitar captura sin procesamiento cuando el dispositivo la admite [A1]. Una aplicación puede ser precisa. La ventaja verificable del T6 es conectar una guitarra pasiva directamente, conservar la lectura a la vista y usar controles táctiles independientes del teléfono.')
end()
page('03   /   Arquitectura','Dos entradas, una sola lectura','El micrófono entrega milivoltios y la pastilla puede entregar cientos de milivoltios. Darles la misma ganancia comprometería el ruido o saturaría el conversor.')
flow([('MIC / JACK','señal analógica'),('TLV9064','ganancia y filtro'),('ADC + DMA','16 kmuestras/s'),('YIN adaptado','8 kmuestras/s'),('OLED','nota y error')])
h('Placa A   /   Medición, interfaz y potencia')
p('El STM32F401CCU6 reúne un Cortex-M4F de hasta 84 MHz, 256 KB de flash, 64 KB de SRAM y ADC de 12 bits [E1]. Su margen permite probar el estimador con coma flotante. No incorpora DAC. Para el clic alcanza una salida PWM filtrada. La placa lleva además el micrófono, el operacional, los pulsadores, la alimentación y la etapa del parlante.')
h('Placa B   /   Entrada lateral de instrumento')
p('El Neutrik NMJ4HFD2 [E4] se fija al panel con tuerca y a una placa baja independiente con apoyo propio. Así la carga de insertar el plug no se transmite a las teclas. T es señal y S es masa. Se propone usar el contacto normal de manga SN, con S a masa y resistencia de 47 kΩ a 3,3 V en SN. En vacío se espera cero y con plug, uno. TN queda libre. Comprobar continuidad con y sin plug antes de cerrar la librería.')
table([99,201,211],[['Enlace','Conductores y destino','Criterio de integración'],['B hacia A','1 señal T, 2 GND, 3 DET desde SN. JST PH de 3 vías [M5].','Mazo corto por el borde izquierdo. Protección ESD junto al jack. No compartir el retorno con el parlante.'],['A hacia OLED','3V3, GND, SDA y SCL. Usar el orden real del conector del módulo [M1].','Fijar la revisión, revisar pull-ups y dirección. Unión de perfil bajo sin pines largos bajo el visor.'],['A hacia SPK','OUT+ y OUT−, par trenzado. PH de 2 vías.','Ningún terminal a masa. Mantener el par alejado del micrófono y el jack.'],['Pilas hacia A','BAT+ y BAT−. Conector polarizado distinto del parlante.','Reservar ruta, alivio de tracción y acceso para separar las tapas.']],9.8)
call('REGLA DE CONMUTACIÓN','Filtrar DET durante 30 ms. Descartar el búfer al cambiar de entrada y esperar una ventana nueva. Con cable sin señal, mostrar JACK y guiones. Volver automáticamente al micrófono podría dar una lectura de la sala sin que el usuario lo advierta.')
end()
page('04   /   Frente analógico','Del micrófono al conversor','Valores iniciales para simular en el esquemático. Las dos entradas se acondicionan por separado y se eligen por software. El cuarto operacional permite reforzar la ganancia del micrófono.')
h('Una referencia común para señales bipolares')
p('Alimentar el TLV9064 [E5] a 3,3 V con 100 nF local y 4,7 µF próximos. Dividir la alimentación con dos resistencias de 10 kΩ, filtrar el punto medio con 10 µF y usar U2A como seguidor. El resultado, VM ≈ 1,65 V, centra la señal alterna dentro del ADC. No unir VM a la masa del cable ni cargar directamente la salida del seguidor con un capacitor grande.')
table([99,240,172],[['Tramo','Conexión inicial','Resultado esperado'],['MIC [E3]','CMC-9745-44P, negativo a GND. Alimentar por 2,2 kΩ desde riel filtrado. Acoplar con 220 nF a 47 kΩ hacia VM.','−44 dBV/Pa típicos a 1 kHz. Unos 6,31 mV RMS a 1 Pa. Corte aproximado de 15 Hz.'],['U2B y U2C','Dos no inversores referidos a VM. Primero Rf = 20 kΩ y Rg = 1 kΩ. Luego 39 kΩ y 10 kΩ.','21 × 4,9 = 102,9. A 1 Pa se esperan 0,65 V RMS, unos 0,92 V pico.'],['JACK [E4]','T a protección de baja capacidad, 10 kΩ serie, 100 nF de bloqueo y 1 MΩ a VM. U2D en seguidor. Prever limitación a rieles.','Carga próxima a 1 MΩ. Corte ≈ 1,6 Hz. Con 1 V pico ideal, el ADC ve entre 0,65 y 2,65 V.'],['Hacia ADC','Cada salida por 1 kΩ y 68 nF a GND junto al pin. En MIC sumar 1 nF en paralelo a Rf de 20 kΩ y revisar la respuesta.','Polo RC ≈ 2,34 kHz. El paralelo de realimentación empieza a actuar cerca de 8 kHz.']],9.8)
h('Qué puede salir mal')
p('Con 3,3 V, un paso ideal del ADC vale 0,806 mV. A 0,01 Pa, el cálculo de sensibilidad da apenas 8 cuentas RMS tras la ganancia. La sensibilidad nominal a 1 kHz no garantiza ese nivel en el mi grave. Hace falta medir ruido de fondo y distancia útil. Reservar un puente para bajar la segunda ganancia si el micrófono recorta.')
call('LÍMITE DEL FILTRO','Un polo a 2,34 kHz atenúa apenas unos 11 dB a 8 kHz. Es un punto de partida. Inyectar interferencias por encima de Nyquist y prever un filtro activo adicional si hay alias. El filtrado digital posterior no recupera información ya plegada.')
end()
page('05   /   Procesamiento','Cómo se mide la afinación','Una cuerda puede entregar más energía en su segundo armónico que en la fundamental. Elegir el pico espectral más alto confundiría entonces un mi con el mi de la octava superior.')
h('Tomar muestras a intervalos conocidos')
p('Proponer cristal HSE de 8 MHz y PLL a 84 MHz. Con reloj efectivo de TIM2 a 84 MHz, PSC = 0 y ARR = 5249 producen 16.000 disparos/s por actualización. ADC1 toma el canal seleccionado con DMA circular. Antes de reducir por dos, aplicar un pasabajos digital con paso hasta 1,5 kHz y rechazo desde 4 kHz. Verificar coeficientes y retardo en la implementación. [E1, E2]')
p('A 8.000 muestras/s, una ventana de 1024 dura 128 ms y contiene unas 10,5 oscilaciones de E2. Renovar cada 256 muestras, es decir, 32 ms. Restar la media y descartar niveles insuficientes o recortados. El objetivo es ver una primera lectura estable en 250 ms desde una pulsación limpia.')
h('Estimar el período con una variante de YIN [A2]')
p('Para cada retardo de 1 a 125, sumar los cuadrados de las diferencias entre 800 muestras y sus copias desplazadas. Esa suma d cae cuando ambas se parecen. Normalizar cada d por la media de las sumas hasta ese retardo. Buscar el primer mínimo local inferior a 0,15 entre 15 y 124 y rechazar frecuencias finales fuera de banda.')
p('Comparar el valle con otro cerca del doble del retardo. Si el segundo es mucho más profundo, puede tratarse de la fundamental. Interpolar alrededor del mínimo seleccionado sobre d sin normalizar para estimar fracciones de muestra. La página siguiente detalla la prueba. Si falta evidencia, conservar guiones y pedir otra pulsación.')
flow([('Período','T = retardo / Fs'),('Frecuencia','f = 1 / T'),('Objetivo','A4 × 2^((n−69)/12)'),('Error','1200 log2(f/ref)')])
h('De la frecuencia a la acción')
p('En cromático, n es el entero más cercano a 69 + 12 log2(f/A4). En modo guiado se compara contra las seis referencias. Con A4 = 440 Hz, una sexta cuerda a 83 Hz supera los 82,407 Hz en unos 12,4 cents. Se muestra BAJAR. Una diferencia de solo 1 cent aquí equivale a unos 0,048 Hz.')
call('RESPUESTA Y ESTABILIDAD','Usar mediana de tres lecturas válidas. Entrar en CENTRO con |error| ≤ 3 cents y salir al superar 5. El margen de la interfaz evita parpadeos. Es independiente de la exactitud del instrumento. Un error de reloj de 50 ppm aporta aproximadamente 0,087 cent.')
end()
page('06   /   Evidencia digital','Qué arrojaron las pruebas','Se evaluó el cálculo de frecuencia sobre vectores numéricos sintéticos. No se usaron grabaciones ni una placa física. Cada fila incluye 600 ventanas independientes.')
table([153,72,74,107,105],[['Escenario','Mediana','P95','Dentro de ±1','Error > 50'],['Seno puro','0,008','0,068','600 / 600','0'],['Armónicos, ruido bajo','0,063','0,340','600 / 600','0'],['Armónicos, ruido alto','0,292','0,831','581 / 600','0'],['Fundamental débil, ruido bajo','0,070','0,290','600 / 600','0'],['Fundamental débil, ruido alto','0,522','1200,46','420 / 600','108']],9.8)
p('Mediana y percentil 95 del error absoluto en cents. Se cuentan todos los resultados del estimador antes del rechazo de banda y de la estabilización visual. No hubo ventanas sin candidato. Un error de 1200 cents equivale a una octava.',10,14,muted)
h('Cómo repetir la prueba')
p('NumPy 2.3.5, default_rng(91). Recorrer las filas en orden, luego n = 40, 45, 50, 55, 59 y 64. Desplazar cada referencia de −45 a +45 cents cada 10, con diez realizaciones. Para cada ventana de 1024 muestras a 8 kHz, sortear tres fases uniformes independientes entre 0 y 2π. Multiplicar por 750 y redondear al entero más próximo antes de estimar.')
p('La primera fila usa amplitud unitaria sin ruido. Las filas 2 y 3 suman fundamental, segundo y tercer armónico con amplitudes 1 / 0,8 / 0,4. En las dos últimas son 0,12 / 0,8 / 0,03. Sumar ruido gaussiano de desviación 0,02 o 0,10 antes de escalar. La prueba comienza después del supuesto diezmado y no modela la acústica, el preamplificador ni el reloj.')
h('La corrección de octava y sus límites')
p('En el ensayo exploratorio, seleccionar el primer mínimo falló por más de 50 cents en 450 de 540 ventanas con fundamental débil y poco ruido. Para el segundo ensayo se cambió la semilla y la grilla. Se compara la altura interpolada de ambos mínimos normalizados, buscando el segundo a 2i ± 1. Se adopta si vale menos del 42 % del primero y la mejora supera 0,012. Son parámetros experimentales.')
call('DECISIÓN PARA LA INTERFAZ','El caso adverso todavía falla en 108 de 600 ventanas por más de medio semitono. Para reducir esa ambigüedad se puede bloquear la cuerda y restringir la búsqueda a su entorno. Esa ayuda requiere una nueva prueba. Los resultados no certifican ±1 cent para guitarras reales.')
end()
page('07   /   Salida y energía','Un pulso estable sin contaminar la entrada','El metrónomo necesita controlar el instante del clic, su intensidad y la ruta de retorno de corriente. Un parlante chico tiene limitaciones acústicas aun con potencia suficiente.')
h('Tiempo y nivel')
p('Programar los eventos por comparación de un temporizador libre a 1 MHz. El período es 60.000.000/BPM en microsegundos. A 120 BPM son 500 ms. Acumular el resto fraccionario y sumar cada período al instante programado anterior. El tiempo de dibujar la pantalla no debe desplazar el siguiente evento. Tap usa la mediana de los últimos tres intervalos válidos y reinicia tras 2,2 s.')
p('Generar el clic con una breve ráfaga PWM de amplitud limitada. Una portadora de 84 MHz / 512 ≈ 164 kHz deja 9 bits de ciclo útil. Filtrar con dos secciones RC de 2,2 kΩ y 10 nF, revisar su carga mutua y acoplar en alterna. Mantener reposo al 50 % antes de habilitar la salida y silenciarla al volver a medición acústica.')
h('Potencia y parlante [E7, E8]')
p('TPA2005D1 a 3,3 V, entrada simple según ficha, ramas equilibradas de 150 kΩ y 100 nF de acoplamiento, ganancia nominal 2 V/V. Usar apagado controlado con resistencia a cero al arrancar. Desacoplar junto a los pines. La salida en puente alimenta un CMS-2207-18SP de 8 Ω, 1 W nominal y resonancia típica de 660 Hz. Es apropiado para un clic audible. No se promete reproducir 82 Hz con fidelidad.')
p('Como límite inicial, 0,10 W sobre 8 Ω requieren 0,894 V RMS diferenciales y 112 mA RMS en la carga. Medir entre ambas salidas con instrumentación diferencial. Ajustar el mando de volumen a partir de la tensión real. La potencia nominal del parlante no es el consumo constante.')
h('Dos AAA en serie y riel de 3,3 V [E6, M3, M4]')
p('Contactos protegidos contra inversión, MOSFET de polaridad por definir y TPS63031 con 1,5 µH entre L1 y L2, 10 µF de entrada, 100 nF en VINA y 2 × 10 µF de salida, FB a VOUT. Elegir inductor por saturación y corriente eficaz. Controlar EN con el deslizador y fijar PS/SYNC. Revisar lazo de conmutación y capacidad efectiva bajo polarización.')
call('AUTONOMÍA COMO ESCENARIO, NO COMO PROMESA','Si se obtienen 0,8 Ah útiles a 2,5 V medios y 85 % de rendimiento, quedarían 1,70 Wh. Con 60 mA medios a 3,3 V serían 8,6 h. A 100 mA serían 5,2 h. Medir los perfiles reales y comprobar arranque y caída durante el clic. El límite de 500 mA de TI exige VIN > 2,4 V.')
end()
page('08   /   Integración','Qué necesita quien programe la placa','Asignación candidata para el STM32F401CCU6. Verificar cada función alternativa y cada número de pad en el encapsulado de 48 terminales antes del ruteo. [E1, E2]')
table([130,141,240],[['Señal','Recurso tentativo','Contrato de funcionamiento'],['MIC / IN / BAT','PA0 / PA1 / PA2','ADC1 canales 0, 1 y 2. Divisor de batería 100 kΩ / 100 kΩ y 100 nF. Leer fuera del bloque de audio.'],['OLED I²C1','PB6 SCL / PB7 SDA','400 kHz. Revisar dirección 0x3C o 0x3D y resistencias del módulo. Actualizar solo zonas cambiadas.'],['Clic / habilitación','PA6 TIM3_CH1 / PB0','PWM y habilitación activa alta. Al arrancar, etapa apagada. Para medir por MIC en simultáneo, silenciar.'],['Teclas','PB12–PB15, PB8, PB9','MODO, AJUSTE, −, +, TAP e INICIO en orden. A masa con pull-up y antirrebote de 20 ms.'],['Detección / reloj','PB1 / PH0 y PH1','Entrada de jack y cristal HSE. Dimensionar capacitores según carga y parásitos del cristal elegido.'],['Programación','PA13, PA14, NRST','SWDIO, SWCLK, reset, GND y referencia de 3,3 V accesibles. BOOT0 a masa mediante 10 kΩ.']],9.7)
h('Condiciones para que el firmware tenga dónde correr')
p('Conectar todos los VDD y VSS, VDDA, VSSA, VBAT y VCAP según DS9716 para este encapsulado. Incluir desacoplos locales, reset, pad expuesto según plano, puntos de prueba y acceso SWD con la carcasa abierta. No reutilizar los pines de depuración para teclas. Validar los límites del reloj del ADC y el tiempo de adquisición para cada fuente.')
p('Dos bloques de 512 muestras de 16 bits ocupan 2048 bytes. La ventana de 1024 en float ocupa 4096, dos tablas de 126 valores unos 1008 y el visor 1024. Subtotal de 8176 bytes antes de filtros, pila y periféricos. El estimador directo exige unos 3,13 millones de diferencias cuadráticas por segundo. Medir el peor tiempo por bloque contra los 32 ms disponibles.')
call('REVISIÓN DE PLACA','Plano de masa continuo. Minimizar el lazo del convertidor y alejarlo del nodo de 1 MΩ. Separar el par del parlante y el reloj del OLED de las entradas. Incorporar puntos para BAT, 3V3, VM, MIC, JACK y DET. Confirmar que la placa se programe sin alimentar accidentalmente las pilas.')
end()
page('09   /   Verificación','Qué falta demostrar','Una comprobación digital puede descartar errores de lógica, dimensiones o conectividad. Las prestaciones electroacústicas solo se pueden confirmar con hardware.')
table([100,221,190],[['Prueba','Método','Criterio propuesto'],['Precisión','Barrido 65–500 Hz, seis centros y desvíos conocidos por ambas entradas. Repetir con tres niveles y tensión baja.','±1 cent en centros senoidales estables y ±2 en banda. Contar rechazos y octavas aparte.'],['Uso real','Pulsar las seis cuerdas en criolla y eléctrica. Variar distancia, ataque y ruido de sala. Registrar tiempo de adquisición.','Objetivo de primera lectura ≤250 ms en condiciones limpias. Separar fallos por instrumento.'],['Silencio / recorte','Desconectar, insertar cable libre y saturar cada entrada. Cambiar de fuente durante una lectura.','Sin nota retenida indefinidamente. Guiones al perder señal y aviso de exceso.'],['Metrónomo','Cronometrar 100 intervalos a 30, 120 y 252 BPM con pantalla activa. Medir también el peor intervalo.','Error medio ≤0,3 %. Objetivo de desviación temporal individual ≤1 ms.'],['Acoplamiento','Sin instrumento, activar el modo combinado. Comparar MIC visual y JACK con parlante al máximo.','Ninguna indicación de nota sincronizada con el clic. Revisar masas si ocurre.'],['Energía','Barrer 3,2 a 2,0 V con resistencia serie representativa. Observar arranque, rizado, caída y reset.','Riel dentro de límites de cada integrado. Aviso antes del reinicio. Sin realimentación desde SWD.'],['Ensamble','Comparar contornos, pines, taladros y STEP. Ensayar recorrido de teclas, enchufe y extracción de pilas.','Sin interferencias imprevistas. Cada unión accesible con herramienta y orden de desarme definido.']],9.5)
h('Cómo interpretar la investigación previa')
p('El texto de Gemini aporta candidatos útiles, pero una referencia de componente no resuelve el circuito. Se conservaron el STM32, el electret y el jack. Se adoptó un operacional cuádruple para incluir referencia y ganancia, se eligió un visor concreto y se completó la cadena de potencia. Una FFT interpolada sigue siendo una alternativa válida. La separación entre bins no determina por sí sola el error.')
call('ESTADO DE REVISIÓN','Realizado: análisis documental, cálculos y prueba numérica aislada. Pendiente: esquemas ERC, PCB y DRC, firmware, simulación analógica, STEP validado, CAD y pruebas físicas. No se considera una lista de fabricación liberada.')
end()
page('10   /   Fuentes primarias','Referentes y electrónica','Cada fila abre el documento o la página técnica del fabricante. Las referencias entre corchetes identifican la base documental. Las dimensiones del gabinete y los valores propuestos son decisiones del anteproyecto.')
refs('K1 K2 K3 K4 K5 K6 A1 A2 E1 E2 E3 E4 E5 E6 E7 E8'.split())
end()
page('11   /   Documentación','Interfaz y modelos de proveedor','La revisión exacta importa tanto como el nombre comercial. Para cada pieza conviene conservar juntos la hoja de datos, la huella verificada, el cuerpo 3D y el código de compra.')
refs('M1 M2 M3 M4 M5 M6 D1 D2'.split())
h('Registro mínimo antes de pasar a Altium')
p('Aprobar una variante comprable por designador. Registrar fabricante, proveedor, código completo, encapsulado, revisión de hoja de datos y procedencia del STEP. Verificar orientación del pin 1, origen y altura con el plano. Si el fabricante solo ofrece un dibujo, modelar la envolvente y marcarla como simplificación.')
p('Faltan por seleccionar el cristal y sus capacitores, MOSFET de protección, diodos de entrada, pasivos concretos, contactos de crimpado, conector de batería y fijaciones finales. Validar además la disponibilidad de los modelos y el lote de la pantalla. Los vínculos sirven como índice de consulta, no constituyen el archivo de hojas de datos de la entrega escolar.')
call('OTROS INSUMOS','Consigna del Colegio Pío IX, PF_TP1_template_ 2026, tres páginas. Investigación previa aportada por Lorenzo Napoli, sin bibliografía enlazada en el texto recibido. Los datos de producto se contrastaron con las fuentes enumeradas.')
end();c.save()
start('02_Traste_T6_Proyecto_TP1_rev01','Memoria de proyecto · TP1')
cover('02 / 02','Afinador y metrónomo de bolsillo','Formulación de la interfaz de usuario    /    Memoria de proyecto','Una herramienta para afinar la guitarra y practicar el pulso en clase o en casa. La pantalla dice qué cuerda está sonando y en qué sentido corregirla.')
page('01   /   Formulación','La dificultad de afinar en clase','Una persona que recién aprende guitarra puede reconocer que el instrumento suena distinto y aun así no saber qué clavija tocar, cuánto moverla o cuándo detenerse.')
h('El problema aparece antes de empezar a practicar')
p('Pensemos en una clase en la que varias personas afinan al mismo tiempo. Una estudiante pulsa la sexta cuerda y ve una E en la pantalla. La primera también se llama mi. Si la lectura salta mientras suena la guitarra de al lado, esa letra aislada ayuda poco. Es una situación de diseño que habrá que observar con usuarios, no el resultado de una encuesta.')
p('La propuesta parte de esa escena. El equipo reúne la cuerda, la nota con octava y una instrucción breve en un mismo lugar. Una barra permite ver si cada movimiento acerca el tono al centro. La palabra SUBIR o BAJAR indica el cambio de altura buscado. Evitamos dibujar un giro de clavija porque el sentido mecánico depende del clavijero y de cómo se enrolló la cuerda.')
h('Una herramienta compartida por dos tipos de guitarra')
p('Una criolla o una acústica sin electrónica necesita un micrófono. En una sala ruidosa sigue siendo importante acercar el equipo y apagar las demás cuerdas. La entrada lateral permite conectar una eléctrica o electroacústica con salida compatible y reduce la dependencia del ruido ambiente. Para una criolla en esa misma sala se podría ensayar un captador de contacto externo compatible.')
p('El teléfono ya resuelve muy bien parte de esta tarea y puede no implicar ningún gasto adicional. El T6 se justifica cuando interesa dejar la lectura a la vista, enchufar directamente una guitarra y ajustar el tempo al tacto, incluso si el teléfono está ocupado con una clase o con material de estudio. Quien solo afina ocasionalmente en silencio puede preferir la aplicación.')
h('De la afinación al ensayo')
p('Una vez afinada la guitarra, el alumno suele pasar a practicar con un pulso regular. Un mismo aparato queda sobre la mesa, mantiene la referencia elegida y permite marcar el tempo con el dedo. Esta continuidad explica la presencia del parlante, la tecla TAP y los controles de acceso directo.')
call('IDENTIDAD PROPUESTA   /   TRASTE T6','Traste remite a una parte familiar de la guitarra. El seis identifica las cuerdas que guía el producto. La marca se usa como propuesta escolar, sin verificación de disponibilidad comercial. El verde menta destaca la tecla de inicio. La pantalla comunica el estado también con texto y forma.')
end()
page('02   /   Reformulación','Del primer bosquejo al frente elegido','Dos alternativas conceptuales exploran el mismo uso. Se conserva la lectura horizontal y se separan los controles que se tocan durante la práctica.')
box(42,y,511,154,paper,9)
x=57;z=y+20
box(x,z,172,112,'#B6CBC9',10);box(x+12,z+12,148,39,ink,5);t(x+86,z+39,'E    +08',20,'MB',sea,.5)
for i in range(4):dot(x+22+i*24,z+78,8,white)
dot(x+132,z+79,23,muted)
t(249,z+13,'A   /   Una placa rectangular',13,'B',ink)
para('La pantalla ocupa la parte superior. Cuatro botones comparten funciones mediante pulsaciones largas. El jack obliga a reservar altura y el usuario tiene que recordar cómo iniciar el pulso. El parlante queda cerca de la mano.',249,z+25,283,10.6,14.5)
y+=166
box(42,y,511,165,pale,9);face(54,y+24,1.51);t(249,y+32,'B   /   Controles a la vista',13,'B',teal)
para('La entrada se desplaza a la izquierda en su propia placa. El parlante queda a la derecha y el micrófono al otro extremo. TAP e INICIO se distinguen sin abrir ajustes. La pantalla gana espacio para mostrar cuerda y octava.',249,y+46,283,10.6,14.5)
y+=180
h('La geometría también cambia el circuito')
p('Un jack de 6,35 mm es profundo y recibe esfuerzos al enchufar. Montarlo en una placa auxiliar permite apoyar su cuerpo cerca de la base y dejar los pulsadores próximos al frente. Aparecen dos costos concretos, un mazo de tres vías y más fijaciones. Se aceptan para poder ajustar las alturas de ambas placas por separado.')
p('Las dos pilas se ubican alineadas a lo largo del borde inferior y se cambian por detrás. El cable del instrumento sale por la izquierda, lejos del botón de inicio. Cuatro apoyos de goma reducen el deslizamiento al presionar TAP sobre una mesa.')
call('REGISTRO DE LA REFORMULACIÓN','Estos dibujos se prepararon digitalmente para orientar el proyecto. La consigna pide además conservar y fotografiar los bosquejos realizados en papel. Conviene anotar en ellos la posición del jack, el visor y la justificación de cada cambio.')
end()
page('03   /   Plano preliminar','El frente y las reservas de espacio','Cotas en milímetros. Origen en la esquina superior izquierda del frente, X hacia la derecha e Y hacia abajo. El dibujo orienta el modelado y no sirve como plantilla de perforación.')
face(77,y+29,3.53,True);y+=321
table([121,167,223],[['Elemento','Cota o centro (X, Y)','Criterio'],['Envolvente','118 × 78 × 25. Esquinas R7.','Pared inicial 1,8. Espesor sin tuerca, patines ni teclas. Meta sujeta a interferencias.'],['Visor','Centro (58,5 / 23,5). Abertura útil inicial 31 × 17.','Área activa 29,42 × 14,70. Alinear con los píxeles reales del módulo, no con sus taladros.'],['Sonido','MIC (17 / 41). SPK (97 / 23).','Cinco aberturas de micrófono. Rejilla de parlante con orificios Ø1,4 y paso 2,45. Revisar área libre.'],['Seis teclas','Y = 52. X = 15, 32, 49, 66, 83, 101.','Caras 12 × 10 con R2,5. Juego lateral inicial 0,25 por lado. Verificar tolerancias.'],['Lateral izquierdo','Entrada a Y = 20. Corte Ø11,2 según Neutrik.','Altura del eje según el STEP y el apoyo de B. Reservar giro de tuerca y acceso del plug.']],9.4)
p('La franja inferior de la vista frontal coincide con el alojamiento trasero de las pilas. El deslizador de encendido se ubica en el canto superior derecho. La imagen representa una lectura de ejemplo a +8 cents.',10,14,muted)
end()
page('04   /   Operación','Lo que ve y toca el usuario','Deslizar el interruptor superior a ON. El equipo inicia en guitarra automática con A4 = 440 Hz de fábrica. MIC o JACK identifica la entrada que está escuchando.')
def screens():
 global y
 for j,(a,b,d) in enumerate([('MIC     A4 440','6  E2','−12   SUBIR'),('JACK    A4 440','6  E2','00   CENTRO'),('METRO     4','120','BPM    ACTIVO')]):
  x=42+j*173;box(x,y,165,90,ink,8);t(x+82,y+18,a,10,'M',sea,.5);t(x+82,y+51,b,26,'MB',white,.5);t(x+82,y+75,d,11,'MB',sea,.5)
 y+=103
screens()
h('Afinar una guitarra de seis cuerdas')
p('Pulsar una sola cuerda, dejar pasar el ataque y leer la indicación. Si aparece SUBIR, aumentar la tensión de a poco. Si aparece BAJAR, reducirla. Volver a pulsar después de cada corrección. CENTRO aparece al entrar en ±3 cents. Apagar la cuerda anterior antes de continuar. Si el número no corresponde, elegir la cuerda manualmente y comprobar la clavija antes de tensar.')
table([92,211,208],[['Control','En afinación','En metrónomo'],['MODO','Cambia entre guitarra, cromático, metrónomo y combinado.','Al salir se detiene el pulso, salvo al pasar al combinado.'],['AJUSTE','Alterna entre selección de cuerda y referencia A4. En cromático ajusta A4.','Recorre tempo, acento y volumen. En combinado incluye también A4.'],['− / +','Selecciona AUTO o cuerda 6 a 1. A4 varía de 430 a 450 Hz en pasos de 1.','Tempo 30–252 BPM. Acento apagado o cada 2, 3, 4 o 6 pulsos. Volumen 0–5.'],['TAP','Pasa a metrónomo y registra el primer toque.','Pulsar al menos dos veces. Cuatro toques permiten estimar tres intervalos.'],['INICIO','En guitarra vuelve a AUTO. En cromático restablece A4 a 440 Hz.','Inicia o detiene el pulso. En combinado con MIC solo se muestra el pulso visual.']],9.8)
h('Cuando la lectura no es confiable')
p('Guiones indican que falta una señal estable. Si aparece SAT, alejar el micrófono o bajar el volumen del instrumento. Al enchufar un cable se desconecta la lectura ambiental por software. Si se retira durante el uso combinado, el parlante se silencia antes de reactivar MIC. En OFF el deslizador deshabilita el convertidor.')
end()
page('05   /   Explicación técnica','Qué ocurre al pulsar una cuerda','La frecuencia indica cuántas veces por segundo se repite la vibración. El equipo estima ese período aunque la forma de la señal sea más compleja que una onda pura.')
flow([('Entrada','MIC o JACK'),('Adaptación','nivel y filtro'),('Medición','ADC + reloj'),('Cálculo','período y error'),('Lectura','OLED')])
h('Dos caminos de entrada')
p('El micrófono convierte los cambios de presión en una pequeña señal eléctrica. Su preamplificador la eleva unas cien veces. La entrada de guitarra presenta cerca de 1 MΩ para cargar poco una pastilla pasiva. Ambos caminos centran la señal alrededor de 1,65 V. Así se pueden medir las dos mitades de la oscilación con un conversor alimentado a 3,3 V.')
p('El microcontrolador compara cada fragmento con copias desplazadas en el tiempo. Si dos fragmentos coinciden al separarlos unos 12,1 milisegundos, la vibración ronda los 82,4 Hz. La electrónica compara ese resultado con la cuerda elegida y convierte la diferencia a cents. Cada semitono se divide en cien cents.')
table([87,95,97,113,119],[['Cuerda','Nota','Nombre','Hz a A4 = 440','Período aprox.'],['6','E2','Mi grave','82,41','12,13 ms'],['5','A2','La','110,00','9,09 ms'],['4','D3','Re','146,83','6,81 ms'],['3','G3','Sol','196,00','5,10 ms'],['2','B3','Si','246,94','4,05 ms'],['1','E4','Mi agudo','329,63','3,03 ms']],9.2)
h('La segunda función comparte la pantalla')
p('A 120 BPM, el temporizador dispara un pulso cada medio segundo. El amplificador alimenta el parlante y la pantalla muestra la marcha. En uso combinado con micrófono, solo se indica el pulso visual para que el equipo no se escuche a sí mismo.')
call('ALCANCE DE LOS RESULTADOS','Las 600 senoidales simuladas dieron errores de hasta ±1 cent. Con fundamental débil y ruido alto, 108 de 600 casos superaron 50 cents. Falta validar el equipo completo.')
end()
page('06   /   Integración mecánica','Dónde se ubica cada placa','Vista interna esquemática desde el frente. Las manchas de color son reservas de volumen. Las coordenadas se refieren a la misma esquina del plano preliminar.')
k=3.1;x=49;z=y+5
box(x,z,118*k,78*k,paper,14)
def rb(a,b,w,d,color,label):
 box(x+k*a,z+k*b,k*w,k*d,color,3)
 if label:t(x+k*(a+w/2),z+k*(b+d/2)+3,label,9,'MB',white,.5)
rb(4,4,110,55,teal,'');rb(3,3,31,31,paper,'');rb(3,6,29,26,coral,'B  /  JACK')
rb(40,6,37,35,ink,'OLED');rb(7,61,104,13,muted,'AAA     +      AAA    /    SERIE')
dot(x+17*k,z+41*k,5*k,ink);t(x+17*k,z+41*k+3,'MIC',8,'MB',white,.5)
dot(x+97*k,z+23*k,12.2*k,ink);t(x+97*k,z+23*k+3,'SPK',9,'MB',white,.5)
for a in [15,32,49,66,83,101]:rb(a-5,48,10,8,'#3E8F83','')
for j,(txt,col) in enumerate([('A  /  principal',teal),('B  /  jack',coral),('Periféricos',ink),('Pilas',muted)]):
 box(432,z+40+32*j,9,9,col,2);t(448,z+48+32*j,txt,10,'B')
y+=263
h('Corte de referencia en profundidad')
p('Con Z = 0 en la cara exterior del frente y sentido positivo hacia la base, la pared posterior empieza en Z = 23,2. Se propone la cara de componentes de A en Z = 9,5 y la de B en Z = 19,5. Ambas placas se estiman en 1,6 mm. El jack crece hacia el frente. Sus pines soldados por detrás de B exigen controlar la altura de corte.')
table([95,224,192],[['Zona','Reserva propuesta, en mm','Qué debe comprobarse'],['Placa A','X 4–114, Y 4–59. Retirar la esquina hasta X 34, Y 34. FR-4 de dos capas como inicio.','Visor de 6,2 de alto más pared de 1,8 deja 1,5 para montaje. Evitar cabeceras verticales.'],['Placa B','X 3–32, Y 6–32. Cuerpo del jack de unos 24 × 18,2 × 15,84.','Quedan 2,1 detrás del laminado y unos 1,86 delante del cuerpo. Revisar soldadura, pestañas y fijación.'],['Pilas','X 7–111, Y 61–74. Dos celdas de hasta 44,5 × Ø10,5 alineadas.','Quedan 15 longitudinales para contactos y recorrido. Verificar extracción de cada pila y resortes.']],9.7)
p('El mazo de B se suelda en el borde de la placa auxiliar y termina en un conector desmontable en A. Ajustar los apoyos a la huella del Neutrik. No perforar el lateral hasta fijar el eje del modelo oficial.',10,14,muted)
end()
page('07   /   Despiece','Piezas, materiales y terminación','Cada geometría distinta se modela por separado en SolidWorks. Las piezas repetidas se insertan como instancias del mismo archivo. La cantidad final depende de la comprobación del armado.')
table([107,180,224],[['Pieza del ensamble','Material y función','Detalle a documentar en el plano'],['01 · Frente','ABS grafito, pared de 1,8 mm. Integra guías y rejillas.','Cortes por ventana y teclas. Radios, aberturas acústicas, alojamientos y apoyos de placa.'],['02 · Base','ABS grafito. Contiene pilas, postes, pasos de cables y alojamiento lateral.','Tabiques entre pilas y PCB, apoyos de B y acceso a tornillos sin invadir la zona de contactos.'],['03 · Tapa de pilas','ABS deslizante con traba elástica.','Guías, sentido de extracción y rebaje de dedo. La traba debe liberarse sin abrir el gabinete.'],['04 · Visor','Policarbonato transparente de 0,8 mm en rebaje del frente.','Máscara opaca perimetral, cinta de fijación fuera del área activa y separación del OLED.'],['05 · Teclas ×6','ABS, pieza cautiva con ala y guía. INICIO en menta.','Vástago de empuje, tope, altura libre y holgura lateral. Repetir geometría con leyendas diferentes.'],['06 · Acústica','Aro de espuma de celda cerrada, soporte de parlante y conducto para MIC.','Apoyar en el marco sin presionar el cono. Evitar que la espuma selle la abertura del micrófono.'],['07 · Fijaciones','Cuatro tornillos de cierre para plástico de Ø2,2 nominal como punto de partida. Fijaciones propias de A y B.','Dimensionar piloto y longitud con el catálogo del tornillo. Controlar fondo ciego, espesor, cabeza y entrada de destornillador.'],['08 · Apoyo y arte','Cuatro patines de elastómero y calco frontal de PET mate con adhesivo.','Contorno de corte, espesor, orientación, contraste y zonas libres de adhesivo.']],9.4)
h('El detalle crítico es la tecla')
p('El Omron B3U-1000P tiene fuerza nominal de 1,50 N y recorrido previo nominal de 0,15 mm, con extremos de 0,05 a 0,35 mm [M2]. La holgura lateral evita roce, pero no resuelve el recorrido vertical. Calcular el mínimo y máximo entre frente, apoyos, placa, pulsador y vástago. Evaluar un apoyo flexible si el conjunto rígido no admite esa dispersión.')
call('VERIFICACIÓN DE EXTREMOS','En reposo ninguna tecla debe precargar el contacto. Al presionar debe actuar incluso el pulsador de mayor recorrido antes de llegar al tope. El tope debe transferir la fuerza al frente sin aplastar el pulsador. Confirmarlo con un corte y dos configuraciones extremas.')
end()
page('08   /   Documentación de hardware','Qué se incorpora al ensamble','La placa se proyecta a medida en Altium. Cada huella lleva un cuerpo 3D orientado con el pin 1 y la cara de apoyo reales. Las referencias son candidatas de diseño.')
table([101,201,209],[['Ubicación','Fabricante y modelo','Dato relevante para el montaje'],['A · Control','ST STM32F401CCU6 [E1] y TI TLV9064 [E5].','UFQFPN48 de 7 × 7 para el MCU. Cerrar sufijo de compra del operacional antes de dibujar la huella.'],['A · Micrófono','Same Sky CMC-9745-44P [E3].','Ø9,7 × 4,5, con pines. Controlar polaridad y alinear conducto hasta el frente.'],['B · Jack','Neutrik NMJ4HFD2 [E4].','Cuatro pines, tuerca exterior y contacto conmutado. Descargar su STP y superponer al plano.'],['A · Teclas','Seis Omron B3U-1000P [M2]. Deslizador C&K JS102011SAQN [M6] para EN.','Verificar ejes y carrera del deslizador. No hacer circular toda la corriente de las pilas por el mando de EN.'],['Frente · Visor','Adafruit 938, OLED 128 × 64, SSD1306, I²C [M1].','Placa publicada de 35,6 × 33 × 6,2. Revisar el contorno completo de la variante comprada y el conector.'],['A · Potencia','TI TPS63031 y TPA2005D1 [E6, E7].','Modelar el inductor, capacitores, conectores y pad térmico según variante. Revisar alturas por ambas caras.'],['Frente · Parlante','Same Sky CMS-2207-18SP [E8].','8 Ω, 1 W. Cuerpo Ø22,5 y altura 7. Considerar salientes hasta 24,09 y cables.'],['Base · Alimentación','Dos AAA, Keystone 5203 y 5225 [M3, M4]. JST PH [M5] para señales y parlante.','Modelar resortes y terminales con cable. Usar conexión de batería que no pueda intercambiarse con SPK.']],9.6)
h('El plano y el render cumplen funciones distintas')
p('El render muestra cómo se identifica y manipula cada elemento. El plano comunica cómo se fabrica y se controla. En la documentación final, colocar junto a cada pieza propia su vista 3D, un plano acotado y el material. Para cada componente comprado, identificar también al proveedor efectivo y conservar su hoja técnica.')
p('Los códigos entre corchetes remiten al índice de fuentes del informe de ingeniería. El fabricante indicado no acredita stock local ni una compra realizada.',10,14,muted)
end()
page('09   /   Ensamble y servicio','Cómo armarlo sin atrapar los cables','La secuencia propuesta permite revisar las dos mitades antes del cierre. La vista explotada definitiva tiene que seguir los mismos movimientos que el montaje físico.')
for j,(a,b) in enumerate([('Preparar el frente','Colocar el visor en su rebaje y las teclas desde atrás. Comprobar que cada ala quede retenida. Ubicar el OLED con sus apoyos, el aro acústico y el parlante con su retenedor.'),('Presentar la placa principal','Colocar A sobre sus referencias, alineando MIC, pulsadores y deslizador. Conectar el visor de perfil bajo y el par del parlante. Fijar la placa sin usar el vidrio como apoyo.'),('Preparar la base','Insertar contactos de pilas en sus guías y tender BAT. Introducir B con el jack inclinado hacia el corte lateral, desplazar hasta el asiento y fijar. Ajustar la tuerca sin forzar el laminado.'),('Unir ambos conjuntos','Con las mitades abiertas, enchufar el mazo de entrada y la alimentación. Guiarlos por canales separados, dejando reserva para servicio. Evitar el perímetro, tornillos y resortes.'),('Cerrar y comprobar','Verificar cada recorrido y el acceso de SWD. Unir las tapas, colocar tornillos desde atrás, luego las pilas y su tapa. Aplicar el arte frontal y los apoyos sin ocultar fijaciones.')]):
 box(42,y,36,34,teal,6);t(60,y+22,str(j+1).zfill(2),13,'MB',white,.5);t(91,y+12,a,12,'B')
 y+=19+para(b,91,y+18,457,10.8,14.6)+14
h('Del archivo electrónico a SolidWorks')
p('En Altium definir el contorno de A y B, revisar las redes y el DRC, y exportar un STEP por placa con componentes en ambas caras. Comparar una distancia conocida al importar. Fijar las placas por sus planos de apoyo y referencias de montaje. No arrastrarlas visualmente hasta que parezcan encajar. [D1]')
p('En SolidWorks realizar la detección de interferencias y medir los espacios libres [D2]. Repetir con plug insertado, teclas en ambos extremos, tapa de pilas retirada y mazos conectados. Revisar también el barrido necesario para sacar la placa B y la herramienta de la tuerca.')
call('DESARME','Retirar pilas y cable de instrumento. Abrir los tornillos posteriores y separar apenas las mitades hasta acceder a los conectores. Liberar los mazos por sus carcasas. Retirar la tuerca antes de desplazar B. Ningún cable debería sostener el peso de la tapa.')
end()
page('10   /   Cierre del TP1','Qué mostrar en la entrega','La propuesta permite comenzar el modelado. La entrega final deberá reemplazar las reservas geométricas por piezas y verificaciones obtenidas de los archivos reales.')
h('Responsabilidad de desarrollo')
p('Integrante informado: Lorenzo Napoli, 6.º B Electrónica. Se prevé que desarrolle los dos PCB, gabinete, teclas, sujeciones, calcomanías y ensamble. Registrar la autoría efectiva al finalizar y distinguir las piezas propias de los modelos comerciales descargados.')
h('Organización prevista del comprimido PF_TP1_Napoli.rar')
table([207,304],[['Carpeta o conjunto','Evidencia que debe quedar guardada'],['PF_TP1_Piezas_Napoli','SLDPRT por geometría, planos acotados con cortes, materiales y vistas. Archivos de calcomanías y su ubicación.'],['PF_TP1_Ensamble_Napoli','SLDASM con todas sus referencias, placas importadas, mazos, fijaciones, tornillos, contactos y pilas. Reabrir la copia empaquetada.'],['PF_TP1_Animación_Napoli','Video AVI o MP4 del montaje. Mostrar inserción lateral del jack y conexión antes del cierre.'],['Grupo · PF_TP1_PCB_Napoli','Proyectos de Altium, esquemas, PCB, librerías necesarias y STEP de A y B. Incorporar el número de grupo asignado.'],['PF_TP1_Explotado_Napoli','Imagen y secuencia explotada con identificación de piezas. Incluir descripción del proceso efectivamente realizado.'],['PF_Informe_TP1_Napoli','PDF con fotografías de bosquejos en papel, reformulación, manual, piezas, ensamble y conclusiones. Adjuntar ingeniería como anexo.'],['Datasheet','Hojas de datos, planos comerciales y cuerpos STEP de proveedor. Archivar revisión y origen.'],['Grupo · PF_TP1_Plano_Ensamble_Napoli','Plano general con dimensiones finales, vistas, cortes, globos y lista de materiales. Confirmar nomenclatura de grupo.']],9.5)
h('Conclusión de la propuesta')
p('El T6 da al guitarrista una indicación concreta para corregir la cuerda y le permite iniciar la práctica sin cambiar de equipo. Su principal compromiso es el espesor que exigen los componentes comerciales. El primer control de diseño será presentar en conjunto jack, visor, teclas y pilas, antes de definir la forma final de las tapas.')
p('Base documental: Colegio Pío IX, Proyecto Final, TP1 de 2026, pp. 1–3. La estructura adapta el ejemplo de carpetas de la consigna. No se informó número de grupo ni fecha formal de entrega.',9.6,13,muted)
end();c.save()
