TRST6   /   Abrir primero AUDITORIA.txt y marcar avances ahí.
Carpeta principal en esta PC: C:\Repositorios\AFINADOR. La carpeta homónima de OneDrive estaba vacía salvo .git. No alternar entre esas dos raíces.

02_Altium/A y B, 03_SolidWorks y 04_Informe son carpetas de trabajo. 05_Entrega se reserva para la versión final.
output/TRST6_R04/Indice.html abre la mecánica vigente. Piezas contiene STEP individuales en posición cerrada.
output/TRST6_R03/Electronica/Explorador.html abre la electrónica. Usar también los TSV, NET y esquemas. Referencias y Mecanica/Fuentes contienen fichas. DXF y planos R03 son antecedentes sujetos a la revisión 04.
output/pdf contiene las memorias antiguas. No entregar como finales. El ZIP de Claude es la fuente original. Fuentes_aux conserva scripts de trabajo, algunos dependen de tmp y rutas locales. No son necesarios para abrir los resultados.

Para trabajar entre equipos usar GitHub. Revisar git status al empezar. Con una rama ya vinculada y limpia, ejecutar git pull --ff-only. Antes de cambiar de equipo, confirmar y subir los cambios. Evitar editar el mismo archivo CAD en paralelo. Ejecutar python verificar.py para controlar la base R03/R04.
AltiumLib es externa y de solo lectura. En la otra PC configurar DBLib y sus rutas locales. En esta PC está en C:\BIBLIOTECA\AltiumLib. No se incluye la biblioteca. Mantener las nuevas bibliotecas del proyecto dentro de 02_Altium. Usar referencias relativas y Pack and Go para SolidWorks.

Para ubicar las PCB abrir 02_Altium/Interfaces/Interfaces.html. Los DXF PERFIL y GUIA están separados.
03 · Variante de llave y corredera en 02_Altium/A/SW1_R05/LEEME.txt. Revisar antes de capturar SW1. En R05 cambia la asignación de 1 y 3.
04 · Bibliotecas portables en 02_Altium/Libreria_TRST6. Ver LEEME.txt e Indice.csv antes de compilar TRST6.LibPkg. Para estas fuentes ya no se requiere DBLib instalada.
Continuación · abrir 02_Altium/B/CONTINUAR.txt para retomar el proyecto del jack en AD21.
