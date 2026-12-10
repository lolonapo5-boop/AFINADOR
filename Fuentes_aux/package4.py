from pathlib import Path
import zipfile,re
d=Path('output/TRST6_R04')
lines=Path('tmp/result4.txt').read_text().splitlines()
audit=Path('tmp/audit4.txt').read_text()
rows=''
for l in lines[:73]:
 k,*v=l.split()
 assert (d/'Piezas'/(k+'.step')).exists()
 a=list(map(float,v[:6]))
 origin='R03' if k[:3] in ('A01','B01','B02','D01','P01','M01') else 'Adaptación' if k.startswith(('K','SW_')) else 'Prototipo'
 rows+=f'<tr><td><a href="Piezas/{k}.step">{k}</a><td>{origin}<td>'+' × '.join(f'{a[i+3]-a[i]:.2f}' for i in range(3))+ '<td>'+' / '.join(f'{n:.2f}' for n in a[:3])
html="""<!doctype html><meta charset=utf-8><title>TRST6 · Integración mecánica R04</title>
<style>body{max-width:960px;margin:5% auto;padding:0 4%;font:17px/1.55 Segoe UI,Arial;color:#21383c}h1,h2{font: bold 2em Georgia}h1{font-size:3em;margin:12px 0}h2{border-top:1px solid #91afa6;padding-top:20px}a,b{color:#006558}img{width:49%}table{font-size:14px;width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}td,th{text-align:left;padding:6px;border-bottom:1px solid #ccdcd7}th{background:#e3f3ef}p{max-width:78ch}small{letter-spacing:2px}tr{break-inside:avoid}</style>
<small>TRST6　 /　 MECÁNICA　 04　　 LORENZO NAPOLI　·　6.º B ELECTRÓNICA</small>
<h1>Del prototipo al ensamble</h1>
<a href="TRST6_R04_cerrado.step">Abrir conjunto cerrado</a>　·　<a href="TRST6_R04_abierto65.step">Soporte abierto a 65°</a>
<p>Para trabajar en SolidWorks 2019, abrí una variante en milímetros. Si la importación agrupa cuerpos, usá los STEP individuales en un ensamble vacío y hacé coincidir sus orígenes sin rotarlos. Las piezas sueltas corresponden a la posición cerrada. Para articular el soporte, liberá R03_soporte y usá el eje paralelo a X que pasa por Y 17 y Z 31. Los STEP no incluyen relaciones de posición nativas.</p>
<img src="Frente.png"><img src="Dorso.png">
<p><b>Espacio necesario.</b> El cuerpo mide 138 × 90 × 27 mm. Las orejas llegan a Z 33,5 y los cuatro patines a Z 34, dejando 0,5 mm para evitar que el equipo apoye sobre la bisagra. Con jack, corredera y teclas, el conjunto cerrado ocupa 144,85 × 91,50 × 35,35 mm. Usá esta última medida para una funda.</p>
<h2>Qué se aprovechó</h2>
<p>Del prototipo se conservan el labio que centra las dos mitades, las leyendas de los controles, el capuchón cautivo, los alojamientos de contactos y las marcas de polaridad. El soporte incorpora orejas, pilotos y tope de apertura. Los rebajes de 0,4 mm ubican topes y patines al pegarlos. R07 agrega dos superficies de agarre en el borde inferior cuando se usa de pie.</p>
<p>Se recuperan de la revisión anterior ambas placas, el jack y la OLED con sus modelos detallados, el parlante P01 y el micrófono M01. Para revisar la salida de sonido ocultá F01 y buscá P01 entre el aro P02 y el apoyo P03. Las tres etiquetas L01–L03 siguen separadas para aplicar el arte final.</p>
<p><b>Antes de fijar la placa A.</b> La corredera del prototipo lleva la llave S01 un milímetro hacia el interior. El cuerpo arranca en X 107,5 e Y 3,5 y el actuador llega a Y 1,5. Tomá estas cotas desde el gabinete, no desde el origen de la huella. Comprobá el recorrido en las dos posiciones antes de trasladar el cambio a Altium. Esta revisión no modifica la placa eléctrica.</p>
<p><b>Teclas provisionales.</b> Se mantienen las pestañas y leyendas. Se prolonga el empujador central de Ø2,4 hasta Z 8,85 para dejar 0,15 mm al actuador en Z 9. La cara de placa está en Z 14. Cada TL1105 de 5 mm es una envolvente sin terminales. Confirmar altura, carrera, retorno y tolerancias con la placa definitiva antes de cerrar el diseño de silicona.</p>
<h2>Control de montaje</h2>
<p>Se compararon los sólidos por pares en las dos posiciones mediante Open CASCADE. Se informan intersecciones mayores de 0,001 mm³. Las 21 coincidencias en cada posición corresponden a fijaciones. Los tornillos se representan sin hélice y entran en los pilotos. En particular, los cuatro T03 M2,5 × 8 penetran 2 mm en los insertos de la OLED. Verificar rosca y profundidad útil antes de aprobarlos.</p>
<p>El soporte y la base no comparten volumen a 0° ni a 65°. A 66° se superponen 1,69 mm³, coherente con el tope previsto. El control es estático. Quedan por validar el barrido completo, la flexión, las tolerancias, los cables y la importación en SolidWorks 2019. Las placas representan el espacio de montaje y no incluyen todos los componentes del futuro ruteo. Las imágenes muestran colores orientativos.</p>
<a href="Control.txt">Consultar cruces y medidas de las dos posiciones</a>
<h2>73 piezas en posición cerrada</h2>
<p>Medidas en mm de la caja que contiene cada pieza. El mínimo indica el extremo inferior de cada eje en el sistema común. No equivale al centro de una perforación.</p>
<table><thead><tr><th>Archivo STEP<th>Origen<th>Ancho × alto × fondo<th>Mínimo X / Y / Z</thead><tbody>"""+rows+'</tbody></table>'
(d/'Indice.html').write_text(html,encoding='utf8')
(d/'Control.txt').write_text('TRST6 R04   |   Coordenadas en mm y volúmenes en mm³\nCOMMON = volumen compartido entre las dos referencias. TOTAL = piezas y pares con cruce.\nCERRADO\n'+'\n'.join(lines[73:])+'\n\nRELECTURA STEP Y CONTROL ABIERTO\nMOV indica la pieza desplazada. ANGLE indica ángulo, límites XYZ mínimos y máximos del soporte y cruce con la base en mm³.\n'+audit,encoding='utf8')
with zipfile.ZipFile(d.with_suffix('.zip'),'w',8) as z:
 for f in d.rglob('*'):
  if f.is_file():z.write(f,f.relative_to(d.parent))
with zipfile.ZipFile(d.with_suffix('.zip')) as z:print(len(z.namelist()),z.testzip())

