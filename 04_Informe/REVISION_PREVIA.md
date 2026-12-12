# TRST6 · Revisión previa al informe

Revisión sobre 9f57015. La placa A presenta dos conflictos físicos que deben corregirse antes del ruteo. La fuente para las coordenadas fue el flujo Pads6/Data de TRST6_Main.PcbDoc guardado. Los valores están en mm locales de A, cara Bottom. Los controles de redes pueden pasar aun si dos pads de redes distintas ocupan el mismo cobre.

| Prioridad | Evidencia en el diseño | Consecuencia y criterio de cierre |
|---|---|---|
| 1. C14.1 y C10.1 | XIN en (58,75; 50,00), tamaño orientado 0,80 × 0,95. V33 en (58,95; 49,00), tamaño 1,00 × 1,30. Las huellas rectangulares comparten aproximadamente 0,70 × 0,125 mm. | El cobre uniría la entrada del oscilador a 3,3 V y comprometería el arranque del cristal Y1. Mover C14 o C10 conservando los lazos cortos. Verificar separación entre redes y cortocircuitos en AD21 antes de conectar pistas. |
| 2. C19 y fijación OLED | Los dos pads de C19 están en (31,95; 27,00) y (30,05; 27,00). El centro del taladro sin metalizar Ø2,80 es (31,25; 28,50). La distancia del centro del taladro al punto más próximo de cada rectángulo de cobre es aproximadamente 0,87 y 1,10 mm, ambas inferiores al radio de 1,40 mm. | El taladro atraviesa ambas superficies de soldadura. Mover C19 completo fuera del taladro y de la proyección de la fijación. Conservar la posición de la OLED. Comprobar cobre, cuerpo y tornillo. |
| 3. Cobertura del ensamble | R07 agrupa 81 archivos, incluidos 13 volúmenes de reserva. A01 y B01 son sustratos R04. El generador excluye SW_K y el índice incorpora seis teclas de silicona, pero no sus seis tact. | El conjunto sirve para trabajar la carcasa. Para aceptar el encaje de la interfaz hay que sustituir los sustratos por las placas pobladas, comprobar tecla por tecla el contacto con el actuador y suprimir las piezas que queden duplicadas. |

## Controles que sí pasaron

- La lectura directa de ambos PcbDoc con preruteo.py en modo de consulta coincidió con los 287 pines y 55 redes de A y los 11 pines y 3 redes de B. Se contaron 9 y 2 agujeros libres respectivamente. El comparativo de esquema compilado guardado es evidencia histórica. No se ejecutó una compilación nueva en AD21.
- verificar_lib.py comprobó 106 referencias, 40 símbolos y 20 huellas. 19 huellas tienen STEP. La restante corresponde al pad de cable. verificar.py también reprodujo las comparaciones históricas de R03 y el inventario de R04.
- En la comprobación puntual del regulador fijo, FB está unido a V33 y EN a RUN. En la salida de audio, los pines 5 y 8 de U5 van a los dos hilos independientes del parlante. Fuentes de pinout: [TPS63031](https://www.ti.com/lit/ds/symlink/tps63031.pdf) y [TPA2005D1](https://www.ti.com/lit/ds/symlink/tpa2005d1.pdf). Esto verifica esas conexiones concretas. El funcionamiento del afinador y el metrónomo requiere firmware y pruebas.
- Los cuatro cruces históricos de D01 con tornillos T03, de unos 0,65 mm³ por tornillo, requieren inspección en sección para distinguir contacto de fijación de interferencia. La distancia frente–pivotes de SW1 sigue documentada como nominal en 1,25 mm. Ninguno de esos datos justifica mover automáticamente la pantalla o SW1.

## Estado de la entrega

La consigna pide la propuesta explicada, cada pieza desarrollada con imagen, plano y material, el ensamble explotado en orden de montaje, los PCB y su exportación a SolidWorks, video y paquete final. El repositorio contiene memorias anteriores y un conjunto STEP de referencia. En los archivos versionados faltan las dos exportaciones pobladas del diseño actual, el ensamble nativo y el paquete final con animación. Los PDF rev01 preceden al cambio de pantalla, botonera y electrónica. Para el informe usar las decisiones de 04_Informe/ACTUALIZACION.txt y las imágenes del ensamble que efectivamente se valide.

La revisión fue documental y geométrica sobre archivos guardados. No se modificaron PCB, biblioteca ni piezas. Repetir el DRC de separación, cortocircuitos y taladros en el placement corregido y comprobar el conjunto con las placas pobladas antes de presentar esos resultados como definitivos.
