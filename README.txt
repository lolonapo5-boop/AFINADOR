TRST6 · Entrada del repositorio · 10/12/2026
Lorenzo Napoli · 6.º B Electrónica · Pío IX

QUÉ ABRIR
Placa principal       02_Altium/A/TRST6_Main.PrjPcb
Placa del jack       02_Altium/B/TRST6_Jack.PrjPcb
Bibliotecas locales  02_Altium/Libreria_TRST6/TRST6.LibPkg
Guía mecánica        02_Altium/Interfaces/Interfaces.html
Piezas del gabinete  output/TRST6_R04/Indice.html
Reparto de tareas    02_Altium/AUDITORIA_REPARTO.txt
Próxima sesión       ESTADO_ACTUAL.txt
Informe editable     04_Informe/Prototipo_TRST6/TRST6_Informe_editable.docx
Informe PDF          04_Informe/Prototipo_TRST6/TRST6_Informe.pdf

Ambos proyectos CAD existen y contienen un esquemático y una PCB sin rutear. Las interfaces nominales y los recorridos están documentados en 03_SolidWorks; quedan los límites comerciales y la integración de PCB pobladas enumerados en ESTADO_ACTUAL.txt. Para continuar, usar los PcbDoc guardados. Los informes antiguos y los scripts de generación no deben sustituir cambios hechos después.

Las bibliotecas portables contienen símbolos y huellas locales con STEP embebidos. Para abrir estos proyectos no hace falta conectar gl_LIB.mdb. La DBLib externa se conserva de solo lectura y sirve como procedencia. No modificar sus archivos.

Trabajo entre computadoras mediante GitHub. Antes de cambiar de equipo, guardar Altium y revisar git status. Confirmar y subir los cambios. En la otra PC actualizar una copia limpia con git pull --ff-only. Evitar edición paralela de binarios. No sobrescribir documentos abiertos desde scripts.
La raíz de trabajo de esta PC es C:\Repositorios\AFINADOR. Los scripts de automatización aún contienen rutas absolutas y deben revisarse si cambia la raíz.

output/TRST6_R03 conserva el esquema documentado y los planos de referencia. Para SW1 prevalece 02_Altium/A/SW1_R05. output/TRST6_R04 contiene el gabinete nominal, sin la placa poblada definitiva ni el mazo. Su S02 se sustituye por una sola variante R05 al cerrar el ensamble.
output/pdf contiene memorias antiguas. No son la entrega final. El ZIP de Claude es fuente histórica. Fuentes_aux y tmp contienen scripts auxiliares, no son requisitos para abrir Altium. tmp no se versiona.
AUDITORIA.txt conserva la lista original de 22 puntos. ESTADO_ACTUAL.txt y AUDITORIA_REPARTO.txt actualizan su alcance y evitan repetir trabajo ya realizado.

11/12 · SW1 embebido actualizado y mazos/base R06 en 03_SolidWorks. Leer ESTADO_ACTUAL.txt antes de continuar; prevalece sobre notas históricas. No instalar la IntLib anterior sin recompilar las PcbLib actualizadas.

12/12 · Prototipo del informe entregable redactado en 04_Informe/Prototipo_TRST6. DOCX editable, PDF, manuscrito y catálogo documental de las 106 referencias. Una sola vista CAD del producto cerrado. Leer LEEME.md antes de regenerar: el script no recupera ediciones manuales del DOCX. No se modificaron PCB ni piezas. El estado de los ensayos y del ensamble se diferencia de los valores de diseño.
