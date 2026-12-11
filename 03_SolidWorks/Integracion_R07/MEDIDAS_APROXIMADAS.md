# TRST6 · mediciones CAD de referencia (mm)

Medidas obtenidas de las cajas XYZ de los STEP R07. Son cotas aproximadas del modelo digital, no medidas de piezas físicas ni tolerancias de fabricación. El sistema global tiene X a la derecha, Y hacia abajo y Z hacia el interior. El conjunto incluye reservas de cables como referencia; no sumarlas al volumen del producto.

| Pieza | X × Y × Z | Ocupa X | Ocupa Y | Ocupa Z |
|---|---:|---:|---:|---:|
| F01 | 138.00 × 90.00 × 17.00 | -0.00–138.00 | -0.00–90.00 | -0.00–17.00 |
| R01 | 138.00 × 90.00 × 29.50 | -0.00–138.00 | -0.00–90.00 | 4.00–33.50 |
| R02 | 117.50 × 15.50 × 1.50 | 10.25–127.75 | 71.75–87.25 | 25.50–27.00 |
| R03 | 75.40 × 58.85 × 4.00 | 31.30–106.70 | 11.65–70.50 | 29.00–33.00 |
| A01 | 118.00 × 67.00 × 1.60 | 10.00–128.00 | 3.00–70.00 | 14.00–15.60 |
| B01 | 29.00 × 25.20 × 1.60 | 2.00–31.00 | 10.80–36.00 | 19.50–21.10 |
| D01 | 61.52 × 39.52 × 7.50 | 38.24–99.76 | 5.49–45.01 | 2.60–10.10 |
| F02 | 64.40 × 41.40 × 1.00 | 36.80–101.20 | 4.30–45.70 | 0.10–1.10 |
| P01 | 24.09 × 22.50 × 7.00 | 104.75–128.84 | 14.75–37.25 | 2.80–9.80 |
| P02 | 22.40 × 22.40 × 0.80 | 104.80–127.20 | 14.80–37.20 | 2.00–2.80 |
| P03 | 14.60 × 14.60 × 4.20 | 108.70–123.30 | 18.70–33.30 | 9.80–14.00 |
| M01 | 9.70 × 9.70 × 9.00 | 15.15–24.85 | 40.15–49.85 | 9.50–18.50 |
| B02 | 32.85 × 18.20 × 21.02 | -6.85–26.00 | 11.90–30.10 | 2.48–23.50 |
| S01 | 9.00 × 4.90 × 4.30 | 107.50–116.50 | 3.50–8.40 | 10.50–14.80 |
| S02 | 12.10 × 4.45 × 8.60 | 104.95–117.05 | -1.50–2.95 | 7.80–16.40 |
| BAT1 | 44.50 × 10.50 × 10.50 | 22.40–66.90 | 74.25–84.75 | 14.00–24.50 |
| BAT2 | 44.50 × 10.50 × 10.50 | 76.40–120.90 | 74.25–84.75 | 14.00–24.50 |
| J4_ | 5.80 × 6.85 × 4.50 | 114.15–119.95 | 38.70–45.55 | 16.45–20.95 |

## Referencias de montaje

Gabinete propuesto: 138 × 90 × 27 mm para el cuerpo frontal. La caja del STEP de base llega hasta Z33,5 por salientes/apoyos, mientras el frente ocupa Z0–17. La caja del conjunto no equivale al espesor comercial: revisar sección y apoyo antes de acotar una dimensión final.
Placa A: X10–128, Y3–70, Z14–15,6; caja 118 × 67 × 1,6, con recorte en L. Placa B: X2–31, Y10,8–36, Z19,5–21,1; caja 29 × 25,2 × 1,6.
SW1 nominal: cuerpo X107,5–116,5, Y3,5–7,1, Z10,5–14; pivotes X108,6/115,4, Y4,75. Actuador OFF X110,25–111,75; ON desplazado +2 mm. La distancia frente–pivotes 1,25 mm sigue asumida.
J4: reserva PHR-2 X114,15–119,95, Y38,70–45,55, Z16,45–20,95. Se comprobaron cinco posiciones estáticas de extracción en Y, hasta −8 mm. La geometría del engarce no está incluida.

## Longitudes de eje de mazos

| Reserva | Ø de reserva | Longitud de eje |
|---|---:|---:|
| BAT_NEG | 0.90 | 106.65 |
| BAT_POS | 0.90 | 27.60 |
| BAT_SERIE | 0.90 | 4.95 |
| ENTRADA | 2.00 | 35.03 |
| SPK | 2.20 | 43.01 |
| OLED_1 | 0.60 | 204.52 |
| OLED_2 | 0.60 | 202.09 |
| OLED_3 | 0.60 | 199.76 |
| OLED_4 | 0.60 | 197.52 |
| OLED_5 | 0.60 | 195.38 |
| OLED_6 | 0.60 | 193.32 |
| OLED_7 | 0.60 | 191.32 |

Estas longitudes describen polilíneas de reserva. No incluyen colas, holgura para desmontaje ni curvas reales; no son longitudes para cortar cables. La ruta OLED es larga y debe comprobarse con el cable que se consiga.

## Pendientes 3D que pueden afinarse

1. Sustituir A01/B01 de referencia por STEP poblados exportados desde AD21 y revisar interferencias de todos los componentes reales.
2. Comprobar diámetro del cable OLED, radios de curvatura, extremos de soldadura y espacio de extracción de J1/J3/J4. El juego comercial y la tolerancia del alojamiento no están modelados.
3. Verificar cota frente–pivotes de SW1 con muestra o CAD certificado; el conjunto nominal OFF/ON ya es coherente.
4. Resolver relaciones de posición, apertura, despiece y animación en SolidWorks 2019.
5. Asignar materiales, calcos, acabados y planos acotados de fabricación después de sustituir las placas.

R04 ya registró intersecciones D01/T03 de unos 0,65 mm³ por tornillo; pueden ser de contacto/rosca intencional, pero deben revisarse al crear las relaciones de posición. Ver `output/TRST6_R04/Control.txt`.

El inventario completo de 81 cajas está en `Medidas_por_pieza.csv`; el origen de cada geometría está en `Indice.json`.
