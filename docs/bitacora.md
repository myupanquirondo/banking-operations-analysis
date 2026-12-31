# Bitácora del proyecto

## Proyecto 1: Control y análisis de operaciones bancarias con Excel

### Objetivo de la bitácora

Registrar las actividades realizadas, los resultados obtenidos,
las decisiones tomadas y las verificaciones de cada fase,
evitando repetir procesos y manteniendo la trazabilidad del proyecto.

## Registro de actividades

| Fecha | Fase | Actividad | Estado | Evidencia / decisión |
|---|---|---|---|---|
| 2026-12-19 | 0.1 | Verificación de herramientas | COMPLETADO | Excel, Power Query, VS Code, Git, GitHub y Python disponibles. |
| 2026-12-19 | 0.2.01 | Creación de carpetas | COMPLETADO | Estructura verificada mediante tree /F. |
| 2026-12-19 | 0.2.02 | Inicialización de Git | COMPLETADO | Repositorio local, rama main, README.md y .gitignore creados. |
| 2026-12-19 | 0.2.03 | Configuración de .gitignore | COMPLETADO | Exclusiones configuradas y estado de Git revisado. |
| 2026-12-19 | 0.2.04 | Creación de la bitácora | COMPLETADO | Archivo creado, contenido verificado y codificación UTF-8 confirmada. |
| 2026-12-20 | 0.2.05 | Commits iniciales | COMPLETADO | Se realizaron cuatro commits: 99023a0, e2ef777, 57b9be9 y 97d1d66. |
| 2026-12-20 | 0.2 | Creación y conexión del repositorio remoto | COMPLETADO | Se configuró origin y se publicaron los cuatro commits en GitHub. |
| 2026-12-20 | 0 | Validación de la puerta de salida | COMPLETADO | Estructura verificada, Git operativo, rama main sincronizada y sin datos bancarios reales. |
| 2026-12-21 | 1.1 | Definición de preguntas de negocio y alcance | COMPLETADO | Se actualizaron las cinco preguntas de negocio en README.md y se verificó el alcance del proyecto. |
| 2026-12-21 | 1.2 | Creación del diccionario de datos | COMPLETADO | Se documentaron nueve campos originales, un campo derivado, catálogos y reglas de negocio y calidad. |
| 2026-12-23 | 1.3.01 | Definición de reglas de generación | COMPLETADO | Se establecieron la semilla, distribuciones, rangos y supuestos de simulación. |
| 2026-12-23 | 1.3.02 | Desarrollo del generador de transacciones | COMPLETADO | Se creó y verificó el script generar_transacciones.py. |
| 2026-12-23 | 1.3.03 | Documentación de reglas de generación | COMPLETADO | Se documentaron los parámetros y supuestos en reglas_generacion.md. |
| 2026-12-23 | 1.3.04 | Generación de datos sintéticos | COMPLETADO | Se generaron 15000 transacciones distribuidas en 12 archivos CSV. |
| 2026-12-23 | 1.3.05 | Validación de transacciones | COMPLETADO | Se verificaron 15000 identificadores únicos, 0 duplicados y 0 errores de validación. |
| 2026-12-23 | 1.3.06 | Comprobación de reproducibilidad | COMPLETADO | Se compararon los hashes SHA-256 antes y después de regenerar los archivos, sin encontrar diferencias. |
| 2026-12-23 | 1.3 | Generación y validación del dataset base | COMPLETADO | Se obtuvieron 12 CSV reproducibles, 2975 clientes únicos y una tasa de fallos del 4.20%. |
| 2026-12-25 | 1.4.01 | Definición de errores controlados | COMPLETADO | Se establecieron seis tipos de errores y 110 incidencias previstas. |
| 2026-12-25 | 1.4.02 | Creación de archivos de trabajo | COMPLETADO | Se crearon inyectar_errores.py y reglas_inyeccion.md. |
| 2026-12-25 | 1.4.03 | Desarrollo del programa de inyección | COMPLETADO | Se desarrolló el programa y se comprobó su sintaxis. |
| 2026-12-25 | 1.4.04 | Documentación de reglas de inyección | COMPLETADO | Se documentaron las cantidades, modificaciones y tratamientos esperados. |
| 2026-12-25 | 1.4.05 | Ejecución de la inyección | COMPLETADO | Se obtuvieron 15030 registros y 110 incidencias. |
| 2026-12-25 | 1.4.06 | Validación independiente de errores | COMPLETADO | Se verificaron las cantidades mediante PowerShell. |
| 2026-12-25 | 1.4.07 | Comprobación de reproducibilidad | COMPLETADO | Se compararon los hashes SHA-256 de 13 archivos sin encontrar diferencias. |
| 2026-12-25 | 1.4.08 | Eliminación de la copia temporal | COMPLETADO | Se eliminó la copia de prueba sin modificar el proyecto principal. |
| 2026-12-25 | 1.4.09 | Documentación de resultados | COMPLETADO | Se registraron los resultados de ejecución, validación y reproducibilidad en reglas_inyeccion.md. |
| 2026-12-25 | 2.1 | Creación del libro de Excel | COMPLETADO | Se creó operaciones_bancarias.xlsx con las siete hojas del proyecto. |
| 2026-12-25 | 2.1 | Importación y consolidación de archivos CSV | COMPLETADO | Se creó q_raw y se consolidaron 12 archivos CSV con 15030 registros. |
| 2026-12-25 | 2.2 | Conversión de tipos de datos | COMPLETADO | Se creó q_staging y se convirtieron los campos de fecha, monto y tiempo de procesamiento. |
| 2026-12-25 | 2.2 | Validación de conversiones | COMPLETADO | Se identificaron 15 fechas inválidas, 20 montos inválidos o vacíos y 10 tiempos negativos. |
| 2026-12-25 | 2.3 | Identificación de duplicados | COMPLETADO | Se creó q_duplicados y se identificaron 30 copias duplicadas exactas y 0 conflictos de datos. |
| 2026-12-25 | 2.3 | Eliminación de copias duplicadas | COMPLETADO | Se retiraron 30 copias exactas y se conservaron 15000 registros. |
| 2026-12-25 | 2.3 | Normalización de agencias | COMPLETADO | Se creó tbl_agencias, se corrigieron 25 registros y no quedaron agencias sin equivalencia. |
| 2026-12-25 | 2.3 | Validación de reglas de negocio | COMPLETADO | Se incorporó el campo motivo_revision para identificar los registros inválidos. |
| 2026-12-25 | 2.3 | Separación de registros para revisión | COMPLETADO | Se creó q_revision con 55 registros inválidos y sus motivos de revisión. |
| 2026-12-25 | 2.3 | Creación de la base limpia | COMPLETADO | Se creó q_limpia con 14945 transacciones válidas y 11 campos finales. |
| 2026-12-25 | 2.3 | Creación del campo mes | COMPLETADO | Se generó el primer día del mes de cada transacción mediante Power Query. |
| 2026-12-26 | 2.3 | Configuración de carga de consultas | COMPLETADO | Se cargaron las tablas finales en las hojas BASE_LIMPIA y CALIDAD. |
| 2026-12-26 | 2.3 | Creación del resumen de calidad | COMPLETADO | Se creó q_calidad con 15 controles cuyos resultados coincidieron con los valores esperados. |
| 2026-12-26 | 2.3 | Publicación de los cambios en GitHub | COMPLETADO | Se registró la limpieza y validación mediante el commit 845bf53. |
| 2026-12-26 | 2.3 | Organización de las hojas de Excel | COMPLETADO | Se eliminaron cinco hojas auxiliares vacías y se conservaron las siete hojas del proyecto y las 11 consultas. |
| 2026-12-26 | 2.4 | Verificación de actualización de consultas | COMPLETADO | Se ejecutó Refresh All y los 15 controles de calidad conservaron el resultado CORRECTO. |
| 2026-12-26 | 2.4 | Conciliación de registros | COMPLETADO | Se verificó que 15030 registros originales corresponden a 30 copias retiradas, 55 registros para revisión y 14945 registros válidos. |
| 2026-12-26 | 2.4 | Verificación de integridad de archivos de origen | COMPLETADO | Se comprobó mediante Git que los archivos CSV y el registro de inyección no presentaban diferencias respecto al commit 196b7bc. |
| 2026-12-26 | 2.4 | Publicación del libro organizado | COMPLETADO | Se registraron los cambios mediante el commit af546f3. |
| 2026-12-26 | 2.4 | Actualización del diccionario de datos | COMPLETADO | Se documentaron los campos finales y las reglas de calidad mediante el commit 675e24a. |
| 2026-12-26 | 3.01 | Preparación del análisis | COMPLETADO | Se utilizó tbl_operaciones como origen de las tablas dinámicas en la hoja ANALISIS. |
| 2026-12-26 | 3.02 | Creación de TD_01 | COMPLETADO | Se analizó la cantidad de operaciones por mes durante los 12 meses del periodo. |
| 2026-12-26 | 3.03 | Creación de TD_02 | COMPLETADO | Se analizó la cantidad de operaciones por canal y se ordenaron los resultados de mayor a menor. |
| 2026-12-26 | 3.04 | Creación de TD_03 | COMPLETADO | Se analizaron las cantidades y montos por agencia, incorporando un filtro por estado de operación. |
| 2026-12-26 | 3.05 | Creación de TD_04 | COMPLETADO | Se analizaron las operaciones exitosas y fallidas según el tipo de operación. |
| 2026-12-26 | 3.06 | Creación de TD_05 | COMPLETADO | Se analizaron las operaciones exitosas y fallidas por mes. |
| 2026-12-26 | 3.07 | Creación de TD_06 | COMPLETADO | Se calculó el tiempo promedio de procesamiento por canal, obteniendo un promedio general de 48.73 segundos. |
| 2026-12-26 | 3.08 | Organización y formato de tablas dinámicas | COMPLETADO | Se asignaron nombres a las seis tablas y se establecieron encabezados en español y formatos numéricos y monetarios. |
| 2026-12-26 | 3.08 | Corrección de agrupación y superposición de tablas | COMPLETADO | Se desactivó la agrupación automática de fechas, se reorganizaron las tablas y se recuperaron los resultados. |
| 2026-12-26 | 3.08 | Configuración del cálculo automático | COMPLETADO | Se cambió el modo de cálculo de Excel de Manual a Automatic. |
| 2026-12-26 | 3.09 | Creación y conexión del segmentador | COMPLETADO | Se conectó el segmentador de canal a las seis tablas dinámicas y se verificó el funcionamiento de los cuatro canales. |
| 2026-12-26 | 3.09 | Conservación del formato al filtrar | COMPLETADO | Se desactivó el ajuste automático del ancho de las columnas y se conservó el formato de las seis tablas. |
| 2026-12-26 | 3 | Validación de la puerta de salida | COMPLETADO | Se verificaron seis tablas dinámicas funcionales, 14945 operaciones, 14320 exitosas, 625 fallidas y una actualización sin errores observados. |
| 2026-12-30 | 4.01 | Creación de la estructura de indicadores KPI | COMPLETADO | Se creó una tabla de control con indicador, definición, filtro, fórmula, resultado y comprobación. |
| 2026-12-30 | 4.02 | Cálculo de indicadores globales | COMPLETADO | Se utilizaron fórmulas estructuradas sobre tbl_operaciones para calcular los seis indicadores. |
| 2026-12-30 | 4.02 | Documentación automática de fórmulas | COMPLETADO | Se utilizó FORMULATEXT para visualizar las fórmulas empleadas en los indicadores. |
| 2026-12-30 | 4.03 | Creación de la tabla de evolución mensual | COMPLETADO | Se registraron los 12 meses consecutivos y sus montos exitosos. |
| 2026-12-30 | 4.03 | Cálculo de variaciones mensuales | COMPLETADO | Se calcularon las variaciones respecto al mes anterior y se estableció N/D para el primer mes. |
| 2026-12-30 | 4.03 | Conciliación del monto exitoso mensual | COMPLETADO | La suma de los montos mensuales coincidió con el KPI general de S/ 43,916,991.20. |
| 2026-12-30 | 4.03 | Comprobación independiente de montos mensuales | COMPLETADO | Se verificaron los montos de septiembre y octubre mediante la columna fecha, obteniendo una variación de -5.47%. |
| 2026-12-30 | 4.02 | Validación de los seis indicadores KPI | COMPLETADO | Las seis comprobaciones devolvieron el resultado OK. |
| 2026-12-30 | 4.04 | Tratamiento de indicadores no calculables | COMPLETADO | Se incorporó N/D para los promedios y porcentajes que no pueden calcularse por falta de datos. |
| 2026-12-30 | 4.02 | Publicación de indicadores KPI en GitHub | COMPLETADO | Se registraron los avances mediante el commit 80df917. |
| 2026-12-31 | 4.04 | Validación de un periodo sin operaciones | COMPLETADO | Se utilizó noviembre de 2026 como periodo de prueba, obteniendo cero operaciones, monto cero y N/D en los indicadores no calculables. |
| 2026-12-31 | 4.04 | Validación sin operaciones exitosas | COMPLETADO | Se evaluaron las 625 operaciones fallidas, obteniendo monto exitoso cero, ticket promedio N/D y tasa de fallos del 100%. |
| 2026-12-31 | 4.04 | Validación de variación con denominador cero | COMPLETADO | La fórmula devolvió N/D cuando el monto exitoso de referencia fue igual a cero. |
| 2026-12-31 | 4.04 | Creación del segmentador de tipo de operación | COMPLETADO | Se creó el segmentador tipo_operacion y se conectó a las seis tablas dinámicas. |
| 2026-12-31 | 4.04 | Validación de segmentación sin registros | COMPLETADO | Se seleccionó App móvil y Depósito, verificando que las seis tablas dinámicas no mostraran operaciones. |
| 2026-12-31 | 4.04 | Restauración de los filtros | COMPLETADO | Se eliminaron los filtros activos y se recuperaron las 14945 operaciones válidas. |
| 2026-12-31 | 4 | Organización y formato de la hoja KPI | COMPLETADO | Se aplicaron encabezados, formatos numéricos, alineación y una presentación visual uniforme. |
| 2026-12-31 | 4 | Aplicación de formato condicional | COMPLETADO | Se diferenciaron las comprobaciones correctas y las variaciones mensuales positivas y negativas mediante colores. |
| 2026-12-31 | 4.05 | Actualización del diccionario de datos | COMPLETADO | Se documentaron las definiciones de los KPI, las reglas de cálculo, los casos límite y los resultados de referencia. |
| 2026-12-31 | 4 | Validación de la puerta de salida | COMPLETADO | Se comprobaron los seis KPI globales, la evolución mensual, los casos límite y el funcionamiento de los segmentadores existentes. |


## Registro de decisiones

| ID | Fecha | Decisión | Justificación |
|---|---|---|---|
| D001 | 2026-12-19 | Utilizar banking-operations-analysis como nombre del proyecto. | Nombre en inglés para el portafolio profesional. |
| D002 | 2026-12-19 | Utilizar main como rama principal. | Mantener una convención estándar para GitHub. |
| D003 | 2026-12-19 | Utilizar Python para generar los datos sintéticos. | Automatizar la generación y garantizar su reproducibilidad. |
| D004 | 2026-12-19 | Mantener el periodo del 01/11/2025 al 31/10/2026. | Respetar los 12 meses establecidos en la guía del proyecto. |
| D005 | 2026-12-19 | Utilizar archivos .gitkeep en las carpetas vacías. | Permitir que Git conserve la estructura inicial del proyecto. |
| D006 | 2026-12-20 | Se dividió el commit inicial en cuatro commits independientes. | Mantener un historial organizado y separar los cambios según su propósito. |
| D007 | 2026-12-20 | Se creó y conectó el repositorio remoto durante la fase 0. | Publicar los avances del proyecto progresivamente en GitHub. |
| D008 | 2026-12-21 | Se documentaron las preguntas de negocio en README.md. | Centralizar la información y evitar duplicar documentos. |
| D009 | 2026-12-23 | Utilizar la semilla 20261111 para generar los datos sintéticos. | Garantizar la reproducibilidad del dataset. |
| D010 | 2026-12-23 | Establecer distribuciones ponderadas y compatibilidad entre canales y operaciones. | Simular un comportamiento operativo coherente. |
| D011 | 2026-12-23 | Eliminar el archivo .gitkeep de data/raw/. | Evitar interferencias durante la importación de archivos CSV. |
| D012 | 2026-12-23 | Implementar un script independiente de validación. | Comprobar automáticamente la calidad de los datos base. |
| D013 | 2026-12-23 | Utilizar hashes SHA-256 para comprobar la reproducibilidad. | Verificar que los archivos regenerados tengan contenido idéntico. |
| D014 | 2026-12-25 | Utilizar la semilla 20261225 para la inyección de errores. | Garantizar la reproducibilidad del proceso. |
| D015 | 2026-12-25 | Introducir 110 incidencias sin repetir identificadores afectados. | Facilitar la identificación y validación de los errores. |
| D016 | 2026-12-25 | Generar un registro independiente de incidencias. | Mantener la trazabilidad de las modificaciones. |
| D017 | 2026-12-25 | Conservar la versión limpia del dataset en el historial de Git. | Permitir la recuperación de los datos originales. |
| D018 | 2026-12-25 | Utilizar Git Worktree para comprobar la reproducibilidad. | Realizar pruebas independientes sin modificar el proyecto principal. |
| D019 | 2026-12-25 | Separar los registros inválidos sin inventar valores. | Mantener la integridad y transparencia del análisis. |
| D020 | 2026-12-25 | Utilizar Power Query para consolidar, limpiar y transformar los datos. | Automatizar el procesamiento sin modificar manualmente los archivos de origen. |
| D021 | 2026-12-25 | Conservar el nombre del archivo de origen en cada registro. | Mantener la trazabilidad de las transacciones. |
| D022 | 2026-12-25 | Utilizar la configuración regional en-US para las conversiones correspondientes. | Interpretar correctamente los formatos de fecha y los separadores decimales de los archivos CSV. |
| D023 | 2026-12-25 | Separar la importación y la transformación mediante consultas independientes. | Facilitar el mantenimiento y la revisión de cada etapa del procesamiento. |
| D024 | 2026-12-25 | Diferenciar las copias duplicadas exactas de los conflictos de datos. | Evitar la eliminación de registros con información contradictoria sin una revisión previa. |
| D025 | 2026-12-25 | Utilizar una tabla de equivalencias para normalizar las agencias. | Estandarizar los nombres de las agencias sin perder la trazabilidad de las correcciones. |
| D026 | 2026-12-25 | Conservar las operaciones fallidas que cumplan las reglas de calidad. | Diferenciar los fallos operativos de los errores de calidad de datos. |
| D027 | 2026-12-25 | Generar el campo mes mediante el primer día del mes de cada transacción. | Facilitar la agrupación cronológica y el análisis mensual. |
| D028 | 2026-12-26 | Mantener las consultas intermedias como conexiones. | Evitar tablas y hojas innecesarias dentro del libro de Excel. |
| D029 | 2026-12-26 | Cargar la base limpia y las tablas de auditoría en hojas independientes según su propósito. | Separar los datos destinados al análisis de los controles de calidad. |
| D030 | 2026-12-26 | Implementar 15 controles automáticos de calidad. | Comparar los resultados obtenidos con los valores esperados del dataset actual. |
| D031 | 2026-12-26 | Verificar el funcionamiento de las consultas mediante Refresh All. | Comprobar que el procesamiento conserva los resultados esperados al actualizar los archivos de origen actuales. |
| D032 | 2026-12-26 | Documentar la dependencia de la ruta local de los archivos CSV. | Será necesario configurar la ruta de origen al ejecutar la actualización de Power Query en otra computadora. |
| D033 | 2026-12-26 | Utilizar tbl_operaciones como origen común de las seis tablas dinámicas. | Mantener la consistencia de los resultados y facilitar el uso de segmentadores compartidos. |
| D034 | 2026-12-26 | Utilizar el recuento de id_transaccion para calcular la cantidad de operaciones. | Obtener el número de transacciones registradas en la base limpia. |
| D035 | 2026-12-26 | Desactivar la agrupación automática de fechas en las tablas dinámicas. | Conservar el análisis mensual en formato AAAA-MM y evitar la superposición de tablas. |
| D036 | 2026-12-26 | Utilizar el promedio del tiempo de procesamiento en lugar de la suma. | Comparar los tiempos de procesamiento entre los canales bancarios. |
| D037 | 2026-12-26 | Mantener el cálculo automático de Excel. | Permitir el recálculo automático de las fórmulas y los futuros indicadores KPI cuando cambien los datos de los que dependen. |
| D038 | 2026-12-26 | Conectar las seis tablas dinámicas mediante un segmentador de canal. | Permitir el filtrado simultáneo de los resultados y facilitar la implementación del dashboard interactivo. |
| D039 | 2026-12-26 | Desactivar el ajuste automático del ancho de las columnas al actualizar las tablas dinámicas. | Evitar cambios de tamaño y conservar la presentación de los resultados al aplicar filtros. |
| D040 | 2026-12-30 | Utilizar fórmulas estructuradas para calcular los indicadores globales. | Facilitar el recálculo y mantener una referencia directa a tbl_operaciones. |
| D041 | 2026-12-30 | Mantener los indicadores globales independientes de los segmentadores de ANALISIS. | Conservar valores de referencia para las comprobaciones y evitar mezclar resultados globales con resultados filtrados. |
| D042 | 2026-12-30 | Utilizar FORMULATEXT para mostrar las fórmulas de los indicadores. | Facilitar la revisión y documentación de los métodos de cálculo. |
| D043 | 2026-12-30 | Representar la variación mensual global mediante el último mes del periodo respecto al anterior. | Mostrar el cambio mensual más reciente del conjunto de datos. |
| D044 | 2026-12-30 | No sumar las variaciones porcentuales mensuales. | Evitar resultados que no representan una variación válida del periodo. |
| D045 | 2026-12-30 | Utilizar N/D cuando un indicador no pueda calcularse. | Diferenciar la ausencia de información suficiente de un resultado real igual a cero. |
| D046 | 2026-12-30 | Comprobar los montos mensuales utilizando la columna original fecha. | Contrastar los resultados obtenidos mediante el campo derivado mes. |
| D047 | 2026-12-31 | Realizar las pruebas de casos límite sin modificar la base limpia. | Preservar la integridad de las transacciones y mantener la reproducibilidad del análisis. |
| D048 | 2026-12-31 | Conectar el segmentador de tipo de operación a las seis tablas dinámicas. | Permitir la combinación de filtros por canal y tipo de operación. |
| D049 | 2026-12-31 | Utilizar formato condicional para las comprobaciones y variaciones mensuales. | Facilitar la identificación visual de resultados correctos, aumentos y disminuciones. |
| D050 | 2026-12-31 | Mantener una presentación visual uniforme entre las hojas KPI y ANALISIS. | Mejorar la legibilidad y la consistencia del libro de Excel. |



## Reglas de seguimiento

- No repetir actividades marcadas como COMPLETADO.
- Verificar cada actividad antes de avanzar.
- Registrar los errores encontrados y sus soluciones.
- Documentar cualquier cambio respecto a la guía original.
- No utilizar datos personales ni transacciones bancarias reales.
- No avanzar a la siguiente fase sin validar su puerta de salida.