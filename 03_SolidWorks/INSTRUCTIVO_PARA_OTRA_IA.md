# TRST6 — tarea de ensamble en SolidWorks 2019

Objetivo: entregar un ensamble editable, pieza por pieza, con vistas cerrada, abierta y explotada, animación de apertura y corredera, planos acotados y comprobación de interferencias. Usar mm y el sistema global X derecha, Y hacia abajo, Z hacia el interior desde el frente.

1. Leer `ESTADO_ACTUAL.txt`, `03_SolidWorks/SW1/LEEME.txt` y `03_SolidWorks/Mazos/LEEME.txt`. R04 es la fuente de piezas; sustituir sólo R01 por `03_SolidWorks/Mazos/R01_base_R06_cables.step`, K1–K6 por `03_SolidWorks/Teclas_7mm` y S02 por una variante R05. No duplicar piezas que ya vengan en los STEP de las placas.
2. Tras terminar placement en Altium, importar los STEP de A y B exportados por Lorenzo. Fijar A por los tornillos T02 y B por T04. Comprobar posición real de pantalla, parlante, micrófono, jack, seis tact, SW1 y conectores. Altium sigue siendo la fuente para pads y componentes.
3. Crear subensambles: frente y pantalla; placa A y teclas; placa B y jack; base y pilas; parlante; mazos. Nombrar cada componente según el nombre de archivo. Separar cuerpo fijo y actuador de SW1 sólo si se hará la animación; el modelo embebido en la PCB contiene SW1 en OFF y entonces debe ocultarse para no duplicarlo.
4. Incorporar `03_SolidWorks/Mazos/*_reserva.step` como geometría de referencia, sin tratarlos como cables fabricados. Modelar mazos flexibles definitivos con longitud de servicio y curvas razonables. El alojamiento J4 es PHR-2; comprobar orientación de pin 1 y salida hacia Y decreciente. Conservar espuma del parlante y tapa de pilas libre.
5. Ejecutar detección de interferencias en cerrado, abierto y posiciones OFF/ON. Revisar también holguras de extracción de J1, J3 y J4, tornillos, tapa de pilas, aristas del gabinete y cableado al abrir. Registrar capturas y resultados. No borrar una pieza para ocultar un choque.
6. Generar vistas ortogonales, isométrica, sección por pantalla y parlante, explotada con globos y lista de materiales. Crear estudio de movimiento para apertura y cambio OFF/ON. Conservar los archivos nativos de pieza y ensamble, además de los STEP fuente.

Bloqueo documental: la distancia frente–pivotes de SW1 se asumió en 1,25 mm; ficha sin cota explícita. Si hay muestra o CAD certificado, medir y corregir huella/modelo/corredera juntos antes de dar por definitivo el plano. Comprobar también diámetro real del cable OLED y terminales de contrapartes. No afirmar validación física a partir de intersecciones digitales.

Cuando Altium y el ensamble queden terminados, actualizar el informe del producto con las medidas finales, BOM, decisiones, resultados de interferencias y fuentes. El informe anterior es preliminar.
