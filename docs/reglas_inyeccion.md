# Reglas de inyección de errores controlados

## 1. Objetivo

Simular problemas de calidad de datos que pueden presentarse
durante el procesamiento de operaciones bancarias, con la
finalidad de aplicar técnicas de limpieza, transformación
y validación mediante Power Query.

## 2. Configuración general

| Parámetro | Valor |
|---|---|
| Transacciones base | 15000 |
| Archivos CSV | 12 |
| Periodo | 01/11/2025 - 31/10/2026 |
| Semilla de inyección | 20261225 |
| Total de incidencias previstas | 110 |
| Registros finales esperados | 15030 |
| Lenguaje | Python 3.12 |
| Script | scripts/inyectar_errores.py |
| Directorio de datos | data/raw/ |
| Registro de incidencias | docs/registro_inyeccion.csv |

## 3. Tipos de errores

| Tipo de error | Cantidad | Campo afectado | Modificación |
|---|---:|---|---|
| Registro duplicado | 30 | Fila completa | Copia exacta de una transacción existente. |
| Monto vacío | 20 | monto | Eliminación del importe original. |
| Fecha inválida | 15 | fecha | Sustitución por 2026-02-30. |
| Agencia inconsistente | 25 | agencia | Variaciones de mayúsculas, minúsculas y espacios. |
| Estado desconocido | 10 | estado | Sustitución por Desconocido. |
| Tiempo negativo | 10 | tiempo_proceso_seg | Sustitución por -5.0. |
| Total | 110 | | |

## 4. Variantes de nombres de agencias

| Agencia original | Variante introducida |
|---|---|
| Lima Centro | ` lima centro ` |
| San Isidro | `SAN ISIDRO` |
| Miraflores | `miraflores` |
| Arequipa | `AREQUIPA` |
| Trujillo | ` trujillo ` |

## 5. Reglas de inyección

- Utilizar una semilla fija para garantizar la reproducibilidad.
- Seleccionar aleatoriamente las transacciones afectadas.
- No seleccionar una misma transacción para distintos errores.
- Mantener los nueve campos originales del dataset.
- Conservar los 12 archivos CSV mensuales.
- Mantener cada transacción en su archivo mensual original.
- Crear exactamente 30 registros duplicados.
- Registrar todas las incidencias introducidas.
- Impedir una segunda inyección accidental mediante
  las comprobaciones del dataset y del registro de incidencias.

## 6. Registro de incidencias

El archivo registro_inyeccion.csv permitirá identificar
las modificaciones realizadas durante la simulación.

| Campo | Descripción |
|---|---|
| archivo | Archivo CSV donde se introdujo el error. |
| id_transaccion | Identificador de la transacción afectada. |
| tipo_error | Categoría del error introducido. |
| campo | Campo afectado por la modificación. |
| valor_original | Valor anterior a la modificación. |
| valor_modificado | Valor posterior a la modificación. |

Este archivo se utilizará como evidencia para comprobar
los resultados de limpieza con Power Query.

En el caso de los duplicados, se registrará la cantidad
de copias en lugar del contenido completo de la fila.

## 7. Tratamiento esperado en Power Query

| Tipo de error | Tratamiento |
|---|---|
| Registro duplicado | Eliminar la copia duplicada y conservar el registro original. |
| Monto vacío | Separar el registro para revisión. |
| Fecha inválida | Separar el registro para revisión. |
| Agencia inconsistente | Normalizar el nombre de la agencia. |
| Estado desconocido | Separar el registro para revisión. |
| Tiempo negativo | Separar el registro para revisión. |

No se inventarán valores para corregir los datos faltantes
o inválidos.

## 8. Resultados esperados

| Indicador | Cantidad esperada |
|---|---:|
| Transacciones base | 15000 |
| Registros duplicados adicionales | 30 |
| Registros después de la inyección | 15030 |
| Incidencias introducidas | 110 |
| Registros duplicados por eliminar | 30 |
| Registros que requieren revisión | 55 |
| Registros con agencias por normalizar | 25 |
| Registros válidos después de la limpieza | 14945 |

Las cantidades anteriores corresponden a resultados
esperados y deberán confirmarse después de la ejecución
del programa y del proceso de limpieza.

## 9. Trazabilidad y recuperación

La versión limpia del dataset se encuentra disponible
en el historial de Git, específicamente en el commit
2848187.

Los archivos CSV con errores serán utilizados como
fuente de datos para Power Query.

La generación y la inyección deberán ejecutarse en
el orden establecido para evitar modificaciones
accidentales o inconsistencias.

## 10. Privacidad

Todas las transacciones son completamente sintéticas.
Los errores introducidos no corresponden a operaciones
bancarias reales ni a información personal de clientes.

## 11. Resultados de ejecución y validación

Fecha de ejecución: 25/12/2026.

El programa de inyección se ejecutó correctamente y los
resultados obtenidos coincidieron con las cantidades
establecidas durante la planificación.

| Indicador | Esperado | Obtenido | Estado |
|---|---:|---:|---|
| Archivos CSV | 12 | 12 | Correcto |
| Registros totales | 15030 | 15030 | Correcto |
| Identificadores únicos | 15000 | 15000 | Correcto |
| Registros duplicados adicionales | 30 | 30 | Correcto |
| Montos vacíos | 20 | 20 | Correcto |
| Fechas inválidas introducidas | 15 | 15 | Correcto |
| Agencias inconsistentes | 25 | 25 | Correcto |
| Estados desconocidos | 10 | 10 | Correcto |
| Tiempos negativos | 10 | 10 | Correcto |
| Incidencias registradas | 110 | 110 | Correcto |
| Identificadores únicos afectados | 110 | 110 | Correcto |

La validación independiente se realizó mediante PowerShell,
comprobando directamente los archivos CSV y el registro
de incidencias generado.

## 12. Comprobación de reproducibilidad

Se creó una copia temporal del proyecto mediante Git
Worktree utilizando el commit e8d24a4.

El programa de inyección se ejecutó nuevamente en la copia
temporal con la semilla 20261225.

Se calcularon y compararon los hashes SHA-256 de los
siguientes archivos:

- Los 12 archivos CSV de transacciones mensuales.
- El archivo registro_inyeccion.csv.

Resultado: los 13 archivos presentaron hashes idénticos,
sin diferencias entre ambas ejecuciones.

La prueba confirmó la reproducibilidad del proceso de
inyección bajo las condiciones verificadas, sin modificar
los archivos del proyecto principal.

## 13. Estado de los datos

Los archivos ubicados en data/raw/ contienen las incidencias
controladas y serán utilizados como fuente de datos para
la limpieza mediante Power Query.

La versión limpia original permanece disponible en el
historial de Git, en el commit 2848187.

Los registros válidos esperados después de la limpieza
son 14945. Esta cantidad deberá comprobarse posteriormente
en Excel.