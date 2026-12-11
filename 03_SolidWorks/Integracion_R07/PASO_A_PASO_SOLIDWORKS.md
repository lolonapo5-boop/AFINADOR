# TRST6 · preparación e integración en SolidWorks 2019

Esta guía usa el conjunto R07 como referencia geométrica. Cada STEP de `Piezas/` comparte coordenadas globales: X hacia la derecha del frente, Y hacia abajo y Z hacia el interior. La unidad es milímetro. `CONTROL_PRE_SOLID.json` confirma 81 piezas con nombres únicos, 13 reservas, archivos STEP completos y sustituciones de base R06, teclas de 7 mm y corredera R05. Es un control de archivos y cajas; la comprobación de contacto final se hace con las PCB pobladas y el ensamble nativo.

## 1. Preparar una copia de trabajo

Trabajar en una carpeta de SolidWorks dentro del repositorio, conservando sin modificar `Integracion_R07/Piezas` como fuente. Definir subcarpetas `Piezas_nativas`, `Subensambles`, `Planos` y `Renders`. Al guardar una pieza importada, asignar el mismo identificador de archivo más `.SLDPRT`. Mantener `Indice.json` y `Medidas_por_pieza.csv` a mano para localizar origen y caja. No convertir todas las piezas en un solo sólido: la apertura, los materiales y el despiece requieren piezas separadas.

## 2. Abrir y comprobar la geometría

Abrir `TRST6_conjunto_referencia.step` para orientación general; medir F01 = 138 × 90 mm, A01 = 118 × 67 × 1,6 mm y B01 = 29 × 25,2 × 1,6 mm. Si aparecen pulgadas o un factor 25,4, corregir las unidades de importación antes de seguir. El conjunto STEP es referencia sin relaciones de posición; no usarlo como ensamble editable final. Abrir las piezas individuales y guardar cada una como SLDPRT. Si una pieza llega como varios cuerpos, conservarlos juntos mientras representen una única pieza física.

## 3. Crear el ensamble nativo por subensambles

Crear `TRST6.SLDASM`. Fijar F01_frente en el origen global. Organizar: (a) frente, acrílico, cinta, OLED y sus cuatro separadores/tornillos; (b) placa A y seis teclas; (c) placa B y jack; (d) base R06, tapa de pilas, contactos, dos AAA y tornillos; (e) parlante, aro y apoyo de espuma; (f) micrófono y conducto; (g) soporte, patines y calcos. Insertar cada pieza por su sistema global para obtener la posición inicial; reemplazar la fijación rígida por relaciones de posición claras. Dejar independientes tapa, soporte, corredera y tornillos que aparecerán en el explotado.

## 4. Sustituir los sustratos por las PCB pobladas

A01 y B01 de R07 son sustratos de referencia, no exportaciones del PcbDoc. En AD21, exportar cada PcbDoc actual a STEP con placa, taladros y componentes 3D; comprobar que no se haya exportado sólo el contorno. Importar ambos STEP por separado en SolidWorks. Para A, usar X=u+10, Y=70−v, cara Top Z14. Para B, X=u+2, Y=36−v, cara Top Z19,5. Verificar los agujeros contra T02/T04 y que el espesor siga siendo 1,6 mm. Sustituir el sustrato de referencia por la placa poblada, sin sumar dos placas superpuestas.

Comprobar visualmente la posición de seis tact, SW1, MK1, J1, J3, J4 y J101. El modelo 3D embebido de SW1 representa OFF; para animar OFF/ON, ocultar ese cuerpo visual y usar `S01_cuerpo_fijo` + `S01_actuador_OFF/ON` separados. B02_jack de R07 sirve de referencia: si el STEP de B ya contiene el jack, ocultar B02 para evitar duplicación. Lo mismo vale para cualquier componente que venga en la placa y figure como pieza separada. Registrar cada ocultamiento en el árbol.

## 5. Encajar controles y elementos visibles

Verificar OLED D01 bajo F02_acrilico y la cinta F03 sin invadir el área visible. Alinear K1–K6 con los centros de los seis tact; las teclas revisadas terminan en contacto nominal Z7 con el pulsador original. No atribuirles un recorrido físico no medido. Comprobar SW1 en ambos extremos, sin choque con frente o corredera; usar la geometría nominal y dejar anotada la cota frente–pivotes de 1,25 mm asumida. Verificar micrófono centrado en M02 y el jack B02/J101 frente a la abertura lateral.

## 6. Completar energía, audio y cables

Usar R01_base_R06_cables, con dos canales para los conductores de pilas. Conservar P01 parlante, P02 aro y P03 apoyo: no suprimir la espuma para despejar cables. Las piezas `*_reserva.step` son corredores de comprobación y deben quedar ocultas en render y lista comercial. Modelar los cables reales como piezas separadas con aislación y curvas suaves, dejando servicio para desmontar. J4_PHR2_reserva es sólo envolvente; ubicar la contraparte PHR-2 con pin 1 SPK_P y pin 2 SPK_N. Medir el cable OLED incluido: los siete corredores prevén Ø0,60 mm por conductor. Si excede ese diámetro, actualizar ruta y repetir interferencias. Las longitudes de `Longitudes_nominales.csv` son ejes de referencia, no longitudes de corte.

## 7. Verificar ensamble y movimiento

En estado cerrado, ejecutar detección de interferencias entre piezas físicas, omitiendo las reservas. Clasificar contactos intencionales (tornillo/rosca, junta comprimida, tecla/tact) y choques reales; anotar pieza, coordenadas y corrección. Revisar secciones por pantalla, PCB A, parlante, pilas, jack y SW1. Comprobar salida y extracción de J1, J3 y J4 con la base abierta, acceso a tornillos y retirada de tapa de pilas. Repetir con SW1 en ON/OFF y con soporte cerrado/abierto. La revisión R04 registró pequeños volúmenes D01/T03 de ~0,65 mm³; inspeccionar si corresponden a fijación intencional antes de aceptarlos.

## 8. Terminar presentación y entregables

Asignar materiales coherentes por pieza: carcasa rígida, acrílico protector, silicona de botones, espuma, metal de tornillos/contactos, PCB y calcos L01–L03 como piezas propias. Crear configuraciones cerrado, abierto, sin tapa de pilas y explotado. Generar planos de cada pieza desarrollada con cotas útiles, vistas ortogonales, isométricas y secciones; plano de conjunto con globos y lista de materiales. Crear animación de apertura, desmontaje y cambio de SW1. Guardar SLDPRT, SLDASM y SLDDRW editables, más capturas y un registro de interferencias para el informe final.

## Criterio de salida y pendientes conocidos

El ensamble está listo para documentarse cuando A/B pobladas sustituyan a los sustratos, botones y puertos queden alineados, los cables no atraviesen piezas físicas, la tapa de pilas se retire, y los choques estén explicados o corregidos. Permanecen como hipótesis comerciales la cota frente–pivotes de SW1 y las dimensiones reales de algunos cables y contrapartes. No presentarlas como medidas certificadas. El informe del producto se actualiza después de cerrar Altium y este ensamble; su alcance está definido en `03_SolidWorks/INSTRUCTIVO_PARA_OTRA_IA.md`.
