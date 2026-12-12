# Informe de TRST6

El entregable es `TRST6_Informe_editable.docx`. Contiene la memoria redactada para el profesor, no un instructivo interno: problemática, propuesta, identidad, interfaz, funcionamiento, ficha técnica, electrónica, placas, mecánica, piezas, una vista del producto cerrado, manual, evaluación, conclusiones, fuentes y hojas de datos.

## Editar

Abrir el DOCX en Word, o subirlo a Google Drive y abrirlo con Documentos de Google. El texto y las tablas son editables. Los títulos usan estilos nativos para facilitar la navegación y la actualización del índice. En Word: seleccionar el documento y actualizar campos con F9; en Google Docs, actualizar o volver a insertar la tabla de contenido después de la conversión. Guardar una copia antes de editar.

El PDF es una composición de lectura del mismo contenido, generada directamente por script. No se obtuvo convirtiendo el DOCX: el entorno no dispone de LibreOffice/Word para renderizarlo. La paginación puede diferir entre formatos. Después de editar en Word o Docs, exportar el PDF desde esa aplicación para que corresponda exactamente a la copia editada.

## Documentación técnica

`Datasheets` contiene las copias completas que se pudieron obtener. El capítulo 18 identifica también las fuentes accesibles por enlace y los valores sin MPN definido. No atribuye una ficha de 5 mm al tact de biblioteca de 7 mm. La documentación de contactos Keystone no se presenta como una hoja de datos de pila AAA.

El catálogo cubre los 106 designadores de PCB. Esto significa cobertura del inventario, no que haya 106 PDFs: varios componentes comparten documento, los pads de cable no tienen datasheet y algunos valores aún carecen de referencia comercial. Se agregan la OLED y el parlante como elementos externos.

## Reproducir sin perder las ediciones

`Informe_TRST6.md` es el manuscrito del generador. `generar_informe.py` produce ambos documentos e inserta las tablas dimensionales y de componentes desde los archivos del proyecto. Ejecutarlo sobrescribe el DOCX y el PDF; no recoge cambios hechos a mano en Word o Docs. Elegir una fuente de edición y conservar las versiones antes de regenerar.

`recopilar_datasheets.py` y `completar_fuentes.py` descargan documentación pública y registran procedencia y fallos en `Fuentes.json`. No modifican bibliotecas, placas ni piezas. `Cobertura_documental.json` permite comprobar la correspondencia del catálogo con la BOM.

## Límites de esta edición

Es el prototipo del informe entregable. Expone los datos del diseño y distingue los ensayos todavía no realizados. La vista es la referencia CAD del gabinete cerrado; los sustratos y reservas de integración no se presentan como placas pobladas verificadas. La corrección del placement, el ruteo, las cotas comerciales pendientes y el ensamble final deben reflejarse en una revisión posterior del documento.

Se revisó visualmente el PDF. La estructura OOXML del DOCX se comprobó por script; su composición final en Word/Docs requiere abrirlo y actualizar el índice. No se modificaron archivos de Altium ni SolidWorks durante esta redacción.
