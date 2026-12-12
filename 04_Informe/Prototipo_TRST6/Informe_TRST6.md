# TRST6
Afinador y metrónomo para guitarra

Memoria de diseño de producto

Lorenzo Napoli
6.º B Electrónica
Colegio Pío IX
12 de diciembre de 2026

## 1. Presentación
### Resumen
TRST6 es una propuesta de afinador y metrónomo portátil para acompañar la práctica de guitarra. Reúne la lectura de afinación y una referencia rítmica audible en un equipo autónomo, alimentado por dos pilas AAA. Su interfaz combina una pantalla OLED de 2,42 pulgadas, seis teclas físicas y un parlante integrado. La señal del instrumento se obtiene mediante un micrófono incorporado o una entrada de jack de 6,35 mm.

El proyecto relaciona la electrónica con la forma de uso: la pantalla ocupa la zona superior del frente; los botones se ubican debajo para que la mano no tape la lectura; el gabinete incorpora una ventana protectora, soporte, tapa de pilas y uniones desmontables. Las dos placas se diseñan para este alojamiento, con posiciones coordinadas para los controles y las conexiones.

La propuesta se desarrolla como un producto digital: comprende circuitos, placas, piezas mecánicas, interconexiones e identidad visual. Esta memoria presenta la solución y las razones que la sostienen. Los valores geométricos corresponden al modelo CAD; la exactitud de afinación, la autonomía y la respuesta acústica no se presentan como resultados medidos, porque no se construyó ni ensayó un equipo físico.

### Alcance
El objetivo es definir un equipo coherente que pueda implementarse mediante programación y completarse en su diseño electrónico y mecánico. El documento describe el comportamiento previsto, la arquitectura, los componentes y los criterios de evaluación. El modelo tridimensional y los planos constituyen la documentación geométrica complementaria. El alcance académico no incluye producción en serie, homologación ni ensayos ambientales.

## 2. La necesidad durante la práctica
### Afinación y ritmo
Antes de tocar, el guitarrista necesita comprobar que las cuerdas corresponden a las notas deseadas. Durante el estudio también necesita sostener un pulso regular. Son tareas distintas, pero aparecen en la misma sesión: se afina, se practica un ejercicio y se vuelve a comprobar la afinación si la tensión de las cuerdas cambió.

Un equipo que reúne ambas funciones reduce la cantidad de objetos necesarios en el lugar de práctica. Debe poder leerse a cierta distancia, permanecer estable sobre una mesa y responder a acciones simples. Cuando el usuario tiene la guitarra en las manos, localizar un control físico resulta más cómodo que recorrer pantallas o menús extensos.

El destinatario principal es quien estudia o practica guitarra en su casa, en clase o en un espacio de ensayo moderadamente silencioso. El micrófono permite usar el afinador con guitarras acústicas y clásicas; el jack permite recibir una señal eléctrica del instrumento. La adaptación a cualquier pastilla, nivel de salida o ambiente ruidoso requiere verificación y no se presupone por disponer del conector.

### Por qué un dispositivo dedicado
Una aplicación de teléfono puede resolver correctamente la afinación y el metrónomo. TRST6 propone otra experiencia de uso: controles siempre disponibles, pantalla dedicada, soporte propio y alimentación independiente del celular. Así, consultar una notificación o recibir una llamada no interrumpe la referencia de práctica. La entrada por cable ofrece además un camino de señal que no depende del micrófono del teléfono ni de sus accesorios.

Estas ventajas son de acceso y organización de la práctica. No permiten afirmar por sí solas que TRST6 sea más preciso que una aplicación. La precisión depende del acondicionamiento analógico, del reloj, del procesamiento y de las condiciones de la señal. También existe una contrapartida: el usuario debe transportar otro objeto y reemplazar sus pilas.

## 3. Antecedentes y referencia de diseño
El Korg TMR-50 se toma como referencia por integrar afinador, metrónomo y grabador en un dispositivo portátil con pantalla, controles físicos y reproducción sonora. Su presentación muestra cómo una herramienta de práctica puede reunir funciones relacionadas sin depender de una computadora. La información utilizada corresponde a la descripción pública del fabricante; no se realizó un desmontaje del equipo ni se dispone de su circuito interno. [B1]

TRST6 conserva la combinación de afinación y ritmo que interesa al proyecto y concentra la interfaz en seis teclas y una pantalla OLED. No incorpora grabación, conexión con celular ni carga de baterías. Esta delimitación permite dedicar el espacio y la complejidad al circuito de entrada, a la lectura visual y al metrónomo con parlante.

| Alternativa | Aporte para la práctica | Criterio adoptado en TRST6 |
|---|---|---|
| Afinador dedicado | Acceso inmediato a la indicación de nota | Lectura principal visible y controles físicos |
| Metrónomo independiente | Referencia de pulso audible | Parlante integrado y control de inicio |
| Aplicación móvil | Reúne funciones en un equipo ya disponible | Autonomía de uso respecto del celular |
| Korg TMR-50 | Integra varias herramientas de estudio | Afinador y metrónomo como núcleo del producto |

La referencia comercial se emplea para estudiar necesidades y distribución funcional. La forma del gabinete, el reparto entre placas y la elección de componentes de TRST6 responden al desarrollo propio del proyecto.

## 4. Propuesta de producto
TRST6 se plantea como un equipo de sobremesa transportable, con contorno rectangular curvo y lectura frontal. La forma deja una superficie suficiente para separar pantalla, botones y salida acústica, evitando que el gabinete se reduzca hasta dificultar el ensamble. Se adopta un cuerpo nominal de 138 × 90 × 27 mm; patas, soporte y otras salientes se consideran por separado al evaluar la envolvente total.

La solución funciona como una cadena completa. Un transductor o una entrada por cable recibe la señal de la guitarra; los circuitos analógicos la adaptan; el microcontrolador obtiene la información de afinación y la presenta en pantalla. En modo metrónomo, el mismo microcontrolador establece los intervalos del pulso y genera una señal que el amplificador entrega al parlante. Las teclas permiten cambiar de función y ajustar el comportamiento sin recurrir a un dispositivo externo.

Las dos pilas AAA facilitan el reemplazo de la fuente de energía. Se evita incorporar un circuito de carga y un puerto adicional. El usuario accede al compartimiento de pilas sin desmontar la electrónica; los tornillos del gabinete quedan disponibles para mantenimiento, pero no forman parte de la operación habitual.

La división en dos placas responde a una necesidad física. La placa principal concentra procesamiento, alimentación, interfaz y audio. La placa secundaria sostiene el jack y sus elementos de protección, de modo que su posición lateral y sus esfuerzos de conexión se resuelvan sin imponer la misma orientación al resto del circuito.

## 5. Identidad de TRST6
El nombre TRST6 remite a los trastes y a las seis cuerdas de la guitarra. La grafía compacta funciona como identificación de modelo y permite una marca breve en el frente. La identidad acompaña un instrumento de práctica: busca ser reconocible y legible sin competir con la información de la pantalla.

La propuesta cromática combina un gabinete neutro, teclas grises y un acento menta en INICIO. Ese acento señala la acción principal del metrónomo y sirve como recurso de reconocimiento de marca. El significado de los controles se mantiene escrito; el color no es el único medio para distinguir una función.

Las pegatinas se consideran piezas del producto, con espesor y ubicación propios. La etiqueta frontal identifica TRST6; la posterior reúne modelo y alimentación; la del compartimiento indica la colocación de las pilas. No se incorporan sellos de certificación, grados de protección ni datos de fabricación que no se hayan obtenido.

| Pieza gráfica | Dimensión nominal | Contenido previsto |
|---|---|---|
| L01, marca frontal | 20 × 7 × 0,15 mm | TRST6 |
| L02, identificación posterior | 58 × 24 × 0,15 mm | Modelo, afinador/metrónomo, alimentación 2 × AAA |
| L03, indicación de pilas | 72 × 8 × 0,15 mm | Orientación y polaridad según contactos del alojamiento |

Se propone una impresión de alto contraste sobre película adhesiva fina. La elección definitiva del adhesivo debe considerar el material del gabinete, el roce de la mano y la posibilidad de limpieza. El espesor del modelo representa su presencia en el ensamble, no una especificación de proveedor ya contratada.

## 6. Interfaz y experiencia de uso
### Organización del frente
La OLED se sitúa en la parte superior y las seis teclas en una fila inferior. Esta separación permite pulsar sin tapar la información de afinación. La ventana transparente protege la superficie de la pantalla; su fijación se resuelve mediante una cinta periférica, sin apoyar elementos opacos sobre el área útil de lectura.

Las teclas de silicona constituyen la superficie que toca el usuario. Debajo se ubican los pulsadores táctiles de la placa. El diseño adopta la altura de 7 mm del modelo de biblioteca y lleva cada tecla hasta el actuador en contacto nominal. La evaluación de fuerza y recorrido no está incluida en este modelo geométrico.

| Control | Acción prevista |
|---|---|
| Encendido lateral, SW1 | Habilitar o deshabilitar la alimentación regulada |
| MODO | Alternar entre afinador y metrónomo |
| AJUSTE | Seleccionar el parámetro disponible en el modo activo |
| − y + | Disminuir o aumentar el valor seleccionado |
| TAP | Proponer un tempo a partir de pulsaciones sucesivas |
| INICIO | Iniciar o detener el pulso del metrónomo |

### Información en pantalla
En el afinador, la nota detectada debe tener mayor jerarquía que los datos secundarios. Una indicación de desviación permite reconocer si la cuerda está por debajo o por encima de la frecuencia objetivo. En ausencia de una señal estable, la interfaz debe evitar conservar una lectura que parezca una medida nueva. El modo metrónomo muestra el tempo y el estado de marcha o pausa.

Estos criterios definen el comportamiento esperado de la interfaz. Los límites numéricos de ajuste y los detalles de los menús se fijarán al implementar el programa, conservando la correspondencia entre textos, botones y funciones. No se atribuyen al producto opciones de calibración, subdivisiones o memorias que todavía no se hayan definido.

## 7. Funcionamiento general
### Del sonido a la indicación de afinación
La vibración de una cuerda genera una señal periódica que contiene una frecuencia fundamental y armónicos. El micrófono convierte la presión sonora en una señal eléctrica; el jack recibe directamente una señal del instrumento. Los circuitos de entrada amplifican, filtran y desplazan el nivel de la señal para que pueda ser adquirida dentro del margen del conversor analógico-digital del microcontrolador.

Mediante la programación del microcontrolador se leen las entradas, se procesa la señal para estimar su frecuencia y se compara el resultado con una referencia musical. La pantalla comunica la nota y el sentido de la corrección. Las teclas y la detección del jack también se leen por programación. Este procesamiento necesita distinguir una nota estable de ruido, transitorios o armónicos; la presencia de un micrófono y un microcontrolador no resuelve automáticamente esa tarea.

Como referencia inicial se utiliza la afinación estándar de seis cuerdas y La4 = 440 Hz. Las frecuencias siguientes son valores teóricos de temperamento igual, redondeados a dos decimales; no constituyen mediciones del prototipo.

| Cuerda al aire | Nota | Frecuencia de referencia |
|---|---|---|
| 6.ª, más grave | Mi2, E2 | 82,41 Hz |
| 5.ª | La2, A2 | 110,00 Hz |
| 4.ª | Re3, D3 | 146,83 Hz |
| 3.ª | Sol3, G3 | 196,00 Hz |
| 2.ª | Si3, B3 | 246,94 Hz |
| 1.ª, más aguda | Mi4, E4 | 329,63 Hz |

La desviación puede expresarse en cents mediante 1200 × log₂(f medida / f objetivo). Un resultado negativo indica una frecuencia menor que la referencia y uno positivo, mayor. Esta relación explica la lectura de afinación sin establecer una exactitud que aún no fue ensayada.

### Del tempo al parlante
En el metrónomo, la programación establece intervalos regulares y genera un pulso de audio. Para un pulso por unidad de tempo, el intervalo en segundos es 60 dividido por los pulsos por minuto: a 60 BPM transcurre un segundo entre pulsos; a 120 BPM, medio segundo. La señal de salida se filtra y se amplifica antes de llegar al parlante.

Se propone un uso alternado de los modos para que el sonido del metrónomo no se interprete como una nota de guitarra captada por el micrófono. El control del amplificador permite habilitar la reproducción cuando corresponde. La verificación del ritmo exige medir los intervalos reales y no solamente observar la cifra mostrada en pantalla.

## 8. Ficha técnica
| Característica | Definición del proyecto |
|---|---|
| Producto | TRST6, afinador y metrónomo para guitarra |
| Alimentación | Dos AAA reemplazables en serie; 3 V nominales con pilas de 1,5 V |
| Tensión regulada | 3,3 V, mediante TPS63031 |
| Procesamiento | STM32F401CCU6, encapsulado UFQFPN48 |
| Reloj externo previsto | Cristal NDK NX8045GB de 8 MHz |
| Pantalla | Waveshare 2,42 pulgadas, SKU 25742, 128 × 64 píxeles, SSD1309 |
| Comunicación de pantalla | I²C; módulo configurado para ese modo |
| Entrada acústica | Micrófono electret CMC-9745-44P |
| Entrada eléctrica | Jack de 6,35 mm Neutrik NMJ4HFD2, con detección de conexión |
| Audio de salida | TPA2005D1 y parlante CMS-2207-18SP |
| Operación | Seis teclas de silicona sobre tact switches; encendido lateral |
| Placa A | 118 × 67 × 1,6 mm, envolvente del sustrato |
| Placa B | 29 × 25,2 × 1,6 mm, envolvente del sustrato |
| Gabinete | Cuerpo nominal 138 × 90 × 27 mm, contorno rectangular curvo |
| Ventana | Acrílico nominal 64,4 × 41,4 × 1 mm |
| Mantenimiento | Tapa independiente para pilas y gabinete atornillado |
| Herramientas de diseño | Altium Designer 21 y preparación de piezas para SolidWorks 2019 |

La envolvente CAD de referencia, incluyendo salientes, se extiende aproximadamente entre X = −6,85 y 138 mm, Y = −1,5 y 90 mm y Z = −1,35 y 34 mm. Por tanto, los 27 mm describen el cuerpo nominal, no el espesor máximo del conjunto con patas, soporte y teclas. Las dimensiones de fabricación y sus tolerancias deben establecerse en los planos definitivos.

No se especifican como prestaciones garantizadas la autonomía, la precisión en cents, el rango total de frecuencias, el volumen acústico ni la resistencia a golpes o humedad. Su determinación requiere completar el diseño y evaluar el conjunto bajo condiciones definidas. La potencia indicada en la hoja de datos de un amplificador no equivale a la potencia disponible en este equipo con dos AAA. [D-TPS63031, D-STM32, D-OLED, D-TPA2005D1]

## 9. Diseño electrónico
### Alimentación y protección
Las pilas ingresan por J1. F1 es un protector rearmable y Q1 es un MOSFET de canal P utilizado en la protección de polaridad. SW1 gobierna la señal RUN, que habilita el regulador; el interruptor no desconecta físicamente todas las conexiones con la batería. Por esa razón no se afirma que el consumo con el equipo apagado sea nulo.

El TPS63031 regula la salida a 3,3 V mediante una topología reductora-elevadora. Esta elección permite trabajar con una tensión de pilas que cambia durante su descarga. L1 y los capacitores de entrada y salida forman parte de la etapa de conversión; su colocación y sus retornos deben seguir las recomendaciones del fabricante. La señal PS/SYNC está conectada a VBAT en el circuito documentado, por lo que no se puede atribuir al diseño el ahorro de corriente del modo de baja carga. [D-TPS63031]

R3 y R4, ambos de 100 kΩ, dividen por dos la tensión de RUN para su lectura analógica cuando el equipo está encendido. C5 filtra esa medida. Con una alimentación de 3 V, el valor ideal en el divisor es 1,5 V. La conversión de esa lectura en una indicación de batería debe considerar la caída de tensión bajo carga y el tipo de pila; una simple escala lineal no demuestra el porcentaje de capacidad restante.

### Microcontrolador y reloj
U2 coordina la adquisición de audio, las teclas, la pantalla y la generación del metrónomo. El STM32F401CCU6 dispone de conversión analógico-digital, temporizadores y comunicación I²C que permiten implementar estas funciones. El conector J2 expone la interfaz de programación y depuración SWD. [D-STM32]

La alimentación digital se desacopla cerca de los pines del encapsulado. La rama analógica incorpora R5 de 10 Ω y capacitores para reducir la transferencia de perturbaciones desde la alimentación común. C11 de 4,7 µF se conecta a VCAP, la salida del regulador interno del microcontrolador; no es un punto para alimentar otros circuitos.

El cristal Y1 de 8 MHz se acompaña de C14 y C15 de 12 pF. Dos capacitores iguales aportan aproximadamente 6 pF de carga equivalente, a lo que se suman las capacidades parásitas. Esa estimación debe contrastarse con la carga especificada por el cristal y con el diseño físico. Los lazos del oscilador se mantienen cortos y alejados de la etapa de potencia. [D-NDK]

### Entrada por micrófono
El micrófono electret recibe polarización a través de su red de alimentación. El acoplamiento capacitivo separa la componente continua del audio y la referencia intermedia VM permite amplificar una señal alterna con una única alimentación de 3,3 V. VM se obtiene de un divisor y un seguidor de tensión, evitando cargar directamente el punto medio del divisor.

Dos etapas con TLV9062 acondicionan la señal del micrófono. Los pares resistivos de 1 kΩ/20 kΩ y 10 kΩ/39 kΩ dan ganancias ideales de 21 y 4,9, respectivamente; el producto es aproximadamente 103 en la banda donde los capacitores no modifican la respuesta. Es una estimación del circuito, no una ganancia medida. Los filtros limitan componentes no deseadas antes de la adquisición. [D-TLV9062, D-MIC]

El margen útil depende de la intensidad sonora y de la distancia a la guitarra. Una señal demasiado pequeña dificulta la detección; una demasiado grande satura la cadena y puede alterar la estimación de frecuencia. El conducto mecánico del micrófono se incorpora para comunicar la cápsula con el exterior sin confundirla con el alojamiento del parlante.

### Entrada por jack
La placa B recibe la conexión del instrumento y transmite señal, masa y detección hacia J3 de la placa A. Los varistores RV101 y RV102 limitan transitorios en las líneas protegidas. En A se agregan resistencia de entrada, acoplamiento, polarización, diodos y un seguidor analógico antes del ADC. La protección externa no reemplaza la comprobación de tensiones admisibles del microcontrolador. [D-JACK, D-MLA, D-BAV199]

El jack y su fijación deben absorber la inserción del cable sin usar el mazo como soporte estructural. La detección permite al programa reconocer la conexión y seleccionar el camino adecuado. La respuesta con pastillas pasivas o activas debe verificarse: la amplitud, la impedancia de fuente y los componentes de protección influyen en la señal recibida.

### Pantalla, teclas y reproducción
La OLED usa alimentación de 3,3 V, datos SDA, reloj SCL y una línea de reinicio. Las señales CS y DC se llevan al estado previsto para la configuración I²C del módulo. El montaje debe concordar con la selección de interfaz indicada por Waveshare y con la identificación del pin 1 de su cable; un nombre parecido de conector no garantiza compatibilidad. [D-OLED]

Cada tecla cierra su entrada a masa y dispone de una resistencia externa de polarización. La programación debe eliminar el efecto del rebote del contacto para interpretar una pulsación como una acción. La altura mecánica de los seis tact se toma de la biblioteca elegida; la antigua referencia comercial de la lista de materiales no se utiliza como confirmación de esa altura.

El audio sale del microcontrolador mediante PWM, pasa por dos redes de 2,2 kΩ y 10 nF y se acopla al TPA2005D1. Cada red RC aislada tiene una frecuencia de corte aproximada de 7,23 kHz; al estar conectadas entre sí, esa cifra no describe por sí sola toda la respuesta. El amplificador acciona el parlante por dos conductores diferenciales. SPK_N no es masa y no debe conectarse a ella. [D-TPA2005D1, D-SPK]

## 10. Organización de las placas y conexiones
La placa A concentra 100 referencias y la placa B, seis, según la lista de materiales del diseño. La separación permite ubicar el jack en el lateral y mantener el conjunto principal alineado con pantalla y teclas. La documentación eléctrica se conserva en proyectos separados de Altium, con sus bibliotecas locales, para que símbolos, huellas y modelos acompañen al diseño.

| Interfaz | Elemento | Función y correspondencia |
|---|---|---|
| Alimentación | J1, Molex 53398 de 2 vías | Pin 1: BAT_RAW; pin 2: GND |
| Programación | J2, Harwin de 5 vías | 1: V33; 2: SWDIO; 3: SWCLK; 4: GND; 5: NRST |
| Entrada desde B | J3, Molex 53398 de 3 vías | 1: señal IN_RAW; 2: GND; 3: DET_RAW |
| Salida al parlante | J4, JST PH de 2 vías | 1: SPK_P; 2: SPK_N; contraparte PHR-2 |
| Pantalla | W1 a W7 | V33, GND, SDA, SCL, GND para CS, GND para DC y reinicio, en ese orden lógico |
| Salida de B | W101, W102 y W103 | Señal, masa y detección hacia J3.1, J3.2 y J3.3 |

La tabla expresa las conexiones lógicas del proyecto. No sustituye el orden físico del cable comercial de la pantalla ni autoriza invertir un conector. Las contrapartes de J1 y J3 corresponden a la familia Molex PicoBlade; J4 utiliza la familia JST PH. Deben mantenerse identificados los extremos para evitar errores durante el ensamble.

El ruteo debe priorizar la etapa conmutada de alimentación, el desacoplamiento del microcontrolador, el cristal y los caminos analógicos. Los retornos de corriente del parlante y del convertidor no deben circular por recorridos que degraden la referencia de las entradas. Los taladros, apoyos y pasos de cable establecen zonas donde no basta con comprobar la separación entre pistas: también debe respetarse la presencia de tornillos y cuerpos mecánicos.

El estado documentado conserva las redes y las huellas, pero no constituye una placa terminada para fabricar. La colocación de algunos pasivos, el ruteo y la comprobación de reglas de diseño forman parte del cierre del circuito impreso. El informe no incluye capturas antiguas como si fueran el resultado final.

## 11. Diseño mecánico
### Gabinete y materiales
El gabinete se divide en frente, base y tapa de pilas. Se propone ABS para las piezas rígidas por permitir una carcasa ligera con apoyos y fijaciones integrados; la selección de grado y proceso de fabricación queda fuera del prototipo digital. La ventana se propone en PMMA transparente, las teclas en silicona y los apoyos acústicos en espuma. Estos materiales cumplen funciones diferentes: estructura, visibilidad, tacto y adaptación de contacto.

Los tornillos visibles permiten desmontar el producto cuando es necesario. La tapa de pilas tiene acceso independiente. El soporte posterior orienta la pantalla hacia el usuario; los apoyos y elementos antideslizantes separan la superficie del gabinete de la mesa y contribuyen a su estabilidad. La estabilidad con el cable conectado debe comprobarse en el ensamble completo.

### Posición de las placas
Se utiliza un sistema de coordenadas común al conjunto. X e Y recorren el frente y Z representa la profundidad desde su plano nominal. Las posiciones siguientes son envolventes del modelo digital, en milímetros, y permiten relacionar las placas con el gabinete sin confundir sus coordenadas locales de Altium con las del ensamble.

| Elemento | Intervalo X | Intervalo Y | Intervalo Z |
|---|---|---|---|
| Placa A | 10 a 128 | 3 a 70 | 14 a 15,6 |
| Placa B | 2 a 31 | 10,8 a 36 | 19,5 a 21,1 |
| Módulo OLED | 38,239 a 99,761 | 5,489 a 45,011 | 2,6 a 10,1 |
| Ventana transparente | 36,8 a 101,2 | 4,3 a 45,7 | 0,1 a 1,1 |
| Parlante, envolvente CAD | 104,75 a 128,84 | 14,75 a 37,25 | 2,8 a 9,8 |

La orientación de las huellas debe conservarse al trasladar las placas al conjunto. La cota Z = 14 mm de A sirve como referencia para el contacto nominal entre los tact de 7 mm y las teclas. Las reservas de cable no son material rígido del producto: representan espacios que deben quedar disponibles para conductores y contrapartes.

### Parlante, micrófono y cables
El parlante ocupa una zona propia detrás de la rejilla frontal. Un aro de espuma adapta su apoyo y otra pieza define el soporte posterior. Se evita que tornillos o cables invadan la membrana. El micrófono dispone de un conducto separado para recibir sonido exterior; su posición no se deduce de la del parlante.

La base incorpora recorridos de alimentación y se reservan pasos para el cable de entrada, el parlante y las siete líneas de la OLED. El tendido de pantalla bordea el apoyo del parlante por el lateral derecho. Las reservas permiten comprobar disponibilidad de espacio, pero no demuestran radios mínimos de curvatura, fuerza de extracción ni posibilidad de montaje de un conector comercial exacto.

### Encendido lateral
SW1 utiliza una corredera exterior que transmite el movimiento al actuador. El modelo separa cuerpo fijo, actuador y capuchón para representar su funcionamiento. La referencia comercial es JS102011SAQN. El encaje calculado es nominal: la distancia de 1,25 mm adoptada entre frente y pivotes debe contrastarse con el componente definitivo antes de considerar cerradas las tolerancias de esta interfaz. [D-SW1]

## 12. Piezas y documentación dimensional
El desarrollo por piezas permite asignar material, función y fijación a cada elemento. Las piezas comerciales se representan con su envolvente o modelo disponible, mientras que las piezas propias se definen para el conjunto. Los modelos de reserva se distinguen de las piezas reales para no contarlos como componentes fabricables.

| Familia | Material o naturaleza propuesta | Función |
|---|---|---|
| F01 y R01 | ABS | Frente y base estructural |
| F02 y F03 | PMMA y cinta adhesiva | Ventana transparente y fijación |
| K1 a K6 | Silicona | Superficie de contacto de las seis teclas |
| R02 y R03 | Plástico rígido | Tapa de pilas y soporte posterior |
| M02 | Pieza de adaptación acústica | Conducto hacia el micrófono |
| P02 y P03 | Espuma | Aro y apoyo del parlante |
| R04 a R07 | Según función: topes, apoyos y arandelas | Estabilidad y articulación del soporte |
| S02 | Plástico rígido | Accionamiento exterior de SW1 |
| T01 a T06 | Elementos metálicos de fijación | Cierre, unión de placas, pantalla y soporte |
| L01 a L03 | Película impresa autoadhesiva | Marca e identificación de uso |

Las dimensiones de la tabla dimensional siguiente se extraen de las envolventes CAD. Expresan ancho X, alto Y y profundidad Z, no diámetros ni longitudes comerciales de tornillos. Una envolvente no sustituye un plano de fabricación: los planos de cada pieza deben indicar también taladros, espesores, radios, referencias de medida, material y tolerancias compatibles con el proceso elegido.

{{PIEZAS}}

La documentación dimensional se utiliza junto con los archivos individuales y el ensamble tridimensional. Los sólidos importados pueden servir de referencia en SolidWorks, pero no equivalen a un historial paramétrico de operaciones. La identificación de cada pieza se conserva para que su plano, su material y su posición correspondan al mismo elemento.

## 13. Producto ensamblado
La vista muestra la organización exterior del producto: pantalla superior, botonera inferior, entrada lateral y salida acústica. Se incluye una sola representación del equipo cerrado; el análisis espacial y los movimientos se desarrollan en el modelo tridimensional complementario.

{{VISTA}}

El ensamble se organiza desde el frente hacia la base. Primero se incorporan la ventana y las piezas de interfaz; se posicionan pantalla, parlante y micrófono con sus apoyos; se fijan las placas y se conectan los mazos; finalmente se cierra la base y se monta la tapa de pilas. Los cables deben quedar contenidos en sus pasos sin pinzarse entre las mitades del gabinete.

La ilustración representa la propuesta CAD de referencia. La aceptación definitiva del ensamble requiere insertar las placas pobladas del diseño final, conservar los componentes que efectivamente les pertenecen y evitar duplicarlos como piezas externas.

## 14. Manual de usuario
### Preparación y encendido
Colocar el equipo sobre una superficie estable y orientar el soporte para ver la pantalla. Con el interruptor apagado, abrir la tapa de pilas e insertar dos AAA respetando las marcas de polaridad. Cerrar la tapa antes de usar el equipo. No mezclar pilas usadas con nuevas ni intentar recargarlas dentro del producto.

Desplazar el interruptor de encendido y comprobar que la pantalla responde. Este manual describe la interacción prevista del diseño; las secuencias deben contrastarse con el programa que se implemente antes de acompañar a un equipo físico.

### Afinar por micrófono
Seleccionar el modo afinador. Colocar el equipo cerca de la guitarra, sin cubrir el orificio del micrófono. Pulsar una sola cuerda y esperar una lectura estable. Si la indicación está por debajo de la nota deseada, aumentar gradualmente la tensión; si está por encima, disminuirla. Repetir la comprobación después de cada ajuste y recorrer las seis cuerdas.

Evitar tocar varias cuerdas a la vez. Si la nota cambia de manera errática, apagar otras fuentes de sonido, acercar el instrumento y volver a pulsar con intensidad moderada. El afinador interpreta la señal recibida: no puede distinguir siempre la guitarra de otro sonido fuerte presente en el mismo ambiente.

### Afinar por cable
Conectar la salida del instrumento al jack de 6,35 mm. Usar la entrada como conexión de señal de instrumento, nunca como entrada de potencia desde un amplificador. Seleccionar el afinador y tocar una cuerda a la vez. Comprobar que el cable no tira del gabinete ni compromete la estabilidad del soporte.

La detección del jack permite seleccionar la entrada conectada mediante programación. Si no aparece señal, verificar primero el cable y el nivel de salida del instrumento. Una guitarra con electrónica activa puede necesitar su propia batería, independientemente de las pilas del afinador.

### Usar el metrónomo
Seleccionar el modo metrónomo con MODO. Ajustar el tempo con − y +; AJUSTE permite seleccionar el parámetro activo si la pantalla ofrece más de uno. Para establecer un tempo de manera gestual, pulsar TAP varias veces siguiendo el ritmo deseado. Comprobar el valor mostrado antes de comenzar.

Pulsar INICIO para activar el pulso sonoro y volver a pulsarlo para detenerlo. Mantener libre la rejilla del parlante. El cambio al afinador debe detener la reproducción para que el pulso no interfiera con la captación por micrófono.

### Cuidado y resolución de problemas
Limpiar el exterior con un paño suave, evitando que ingrese líquido por la rejilla, el micrófono o el jack. No presionar directamente la pantalla ni usar solventes sobre la ventana y las pegatinas. Retirar las pilas si el equipo permanecerá sin uso durante un período prolongado.

| Síntoma | Comprobación del usuario |
|---|---|
| La pantalla no enciende | Revisar posición del interruptor, polaridad y estado de ambas pilas |
| La lectura de nota es inestable | Tocar una sola cuerda, reducir ruido externo y ajustar la distancia |
| No se detecta la señal por cable | Revisar inserción del jack, cable y alimentación propia del instrumento |
| El metrónomo no suena | Verificar modo seleccionado y estado de INICIO; comprobar pilas |
| El equipo se reinicia al sonar | Reemplazar las pilas; si continúa, suspender el uso y revisar alimentación |
| Una tecla no responde | Evitar forzarla; comprobar su montaje durante el mantenimiento |

El usuario no necesita abrir las mitades del gabinete para operar el producto. Una revisión interna se realiza con las pilas retiradas y respetando las conexiones del parlante, la pantalla y el compartimiento de alimentación.

## 15. Verificación y evaluación
El proyecto se evalúa en tres niveles: consistencia documental, compatibilidad geométrica y comportamiento eléctrico. En esta etapa se dispone de circuitos y modelos digitales; no se dispone de resultados de funcionamiento medidos sobre un prototipo físico. Esta distinción permite valorar el trabajo realizado sin atribuirle prestaciones todavía no demostradas.

La lectura de los archivos de placa conservó la correspondencia de 287 pines y 55 redes de A, y 11 pines y tres redes de B. La biblioteca local cubre las 106 referencias del diseño; los pads de cable no requieren un cuerpo STEP comercial. Estos controles comprueban inventario y conectividad guardada, pero no sustituyen una compilación actualizada del esquema ni las reglas de diseño del PCB.

La revisión geométrica detectó dos correcciones necesarias antes de cerrar A: separación insuficiente entre los pads C14.1 y C10.1, y ocupación de un taladro de fijación de OLED por los pads de C19. Son problemas de colocación de pasivos que deben corregirse sin desplazar arbitrariamente las fijaciones de la pantalla. El conjunto mecánico de referencia tampoco contiene todavía todos los cuerpos de las placas pobladas.

| Aspecto | Verificación que corresponde | Evidencia disponible |
|---|---|---|
| Conectividad | Correspondencia entre esquema y placa; ERC/DRC actualizado | Comparación de redes guardadas; cierre final pendiente |
| Fijaciones | Separación de cobre, cuerpos, tornillos y taladros | Coordenadas y modelos; conflictos de pasivos identificados |
| Interfaz mecánica | Teclas sobre actuadores y corredera sobre SW1 | Contacto nominal; referencia comercial del tact y cota de SW1 por confirmar |
| Cables | Continuidad, polaridad y espacio de contrapartes | Rutas de reserva, sin validación de mazos fabricados |
| Afinación | Señales conocidas, desviación y estabilidad con guitarra | Criterio definido; sin ensayo de precisión |
| Metrónomo | Medición de intervalos y salida audible | Arquitectura definida; sin ensayo temporal/acústico |
| Energía | Corriente por modo y funcionamiento con pilas descargadas | Alimentación diseñada; autonomía no medida |

La evaluación final de afinación debe registrar señal aplicada, frecuencia de referencia, lectura obtenida y variación temporal. La del metrónomo debe comparar intervalos medidos con el tempo seleccionado. La autonomía exige medir consumo con pantalla y audio en condiciones representativas; no se obtiene únicamente de dividir una capacidad típica de pila por una corriente supuesta.

## 16. Conclusiones
TRST6 responde a dos necesidades recurrentes de la práctica de guitarra mediante una interfaz dedicada: comprobar afinación y sostener un pulso. La propuesta vincula estas funciones con una distribución física concreta, un sistema de alimentación reemplazable y una electrónica organizada en dos placas. Pantalla, botones, parlante, jack y gabinete se consideran partes de un mismo producto.

Las decisiones de diseño tienen consecuencias visibles. Los botones debajo de la pantalla conservan la lectura durante el uso; la entrada lateral y la placa secundaria resuelven el volumen del jack; las piezas de silicona separan el contacto de la mano del componente electrónico; la tapa de pilas evita abrir el conjunto para una tarea habitual. La marca y las pegatinas completan la identificación sin reemplazar la información funcional.

El resultado es una definición digital desarrollada, con límites identificados para su cierre. La integración de las placas pobladas, la finalización del ruteo y la implementación del programa permitirán avanzar hacia una verificación completa. Hasta entonces, las dimensiones y conexiones constituyen datos de diseño, mientras que precisión, autonomía y respuesta sonora permanecen como prestaciones a evaluar.

## 17. Bibliografía y fuentes
Las referencias técnicas se identifican mediante códigos D y se relacionan con los componentes en el catálogo de hojas de datos. Los documentos de fabricante respaldan características y condiciones de aplicación; no demuestran por sí mismos el funcionamiento del conjunto TRST6.

{{BIBLIO}}

## 18. Hojas de datos de componentes
El catálogo reúne las 106 referencias eléctricas de las dos placas, agrupando las que comparten componente o familia documental. Se agregan pantalla, parlante y elementos comerciales externos al conteo de referencias de PCB. Las hojas completas disponibles se entregan en la carpeta Datasheets que acompaña al informe; los enlaces permiten consultar su procedencia.

Cuando la lista de materiales contiene solamente un valor, no existe una hoja de datos comercial única que pueda atribuirse a ese elemento. En esos casos se conserva la especificación y se identifica la falta de una referencia de fabricante. Para los seis tact se mantiene la geometría de 7 mm adoptada; no se incorpora la hoja del antiguo TL1105AF160Q como si describiera el pulsador actual.

{{CATALOGO}}
