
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



## Reglas de seguimiento

- No repetir actividades marcadas como COMPLETADO.
- Verificar cada actividad antes de avanzar.
- Registrar los errores encontrados y sus soluciones.
- Documentar cualquier cambio respecto a la guía original.
- No utilizar datos personales ni transacciones bancarias reales.
- No avanzar a la siguiente fase sin validar su puerta de salida.
