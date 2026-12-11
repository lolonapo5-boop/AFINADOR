# TRST6 R07: conjunto de referencia

Contiene 81 STEP individuales y `TRST6_conjunto_referencia.step`, todos en coordenadas globales del gabinete. `Indice.json` registra origen y caja de cada pieza. Se usó R04 con base R06, teclas de 7 mm, corredera R05 OFF, SW1 separado y reservas de cables/J4. Las reservas son geometría de comprobación: ocultarlas en la vista comercial. El sustrato A01 y B01 procede de R04; NO contiene el placement actual de Altium ni sus componentes embebidos. El conjunto sirve para orientar el ensamble, no es todavía la exportación de ambas PCB pobladas.

## Sustitución de placas

En AD21, cerrar cambios pendientes y exportar `TRST6_Main.PcbDoc` y `TRST6_Jack.PcbDoc` a STEP con Board + Components y origen de placa. A: convertir local (u,v) a global X=u+10, Y=70-v, Top Z=14; B: X=u+2, Y=36-v, Top Z=19,5. Comprobar cuatro agujeros de fijación de A, los dos de B, seis tact, SW1, J1/J3/J4, micrófono y jack. Importar a SolidWorks y sustituir A01/B01; no duplicar SW1 ni jack porque estarán dentro de los STEP de PCB. Guardar ambos STEP originales además del ensamble nativo. No aceptar un STEP vacío o sin cuerpos. Si el placement de pasivos cambia después, volver a exportar y verificar interferencias, aunque los componentes funcionales ya estén fijados.

## Qué falta afinar en 3D, por prioridad

1. Comprobar los PCB poblados reales y sus cuerpos contra base, frente, pantalla, parlante, pilas y tornillos. Es el mayor vacío actual.
2. Completar las contrapartes comerciales y los extremos reales de cables J1, J3, J4 y OLED. Las reservas nominales pasan pruebas estáticas, pero el diámetro del cable incluido, curvaturas y extracción siguen sin medición.
3. Revisar SW1 en ensamble SolidWorks OFF/ON. La cota frente–pivotes de 1,25 mm es nominal; marcarla como asumida en plano hasta medir pieza o conseguir CAD certificado.
4. Crear relaciones de posición nativas, subensambles y estados cerrado/abierto/explotado. El STEP de referencia no trae relaciones ni movimiento.
5. Afinar materiales, colores, silicona de teclas, acrílico, calcos, espuma y representación de cableado como piezas distintas; comprobar que la tapa de pilas se retire libremente.
6. Emitir planos de fabricación y ensamble, secciones, tolerancias y lista de materiales tras fijar las piezas. Comprobar montaje, acceso a tornillos y reemplazo de pilas.

Según la auditoría eléctrica actual, en Altium quedan placement de pasivos, máscara/serigrafía, ruteo y DRC final. La integración 3D de componentes sólo se puede cerrar con los STEP poblados exportados de AD21. Los pasivos cercanos a tornillos y pantalla merecen revisión aunque sus redes estén bien.
