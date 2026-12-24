# Reglas de generación de datos sintéticos

## Proyecto: Control y análisis de operaciones bancarias con Excel

## 1. Objetivo

Generar un conjunto de transacciones bancarias ficticias
y reproducibles para analizar el comportamiento operativo
de un banco peruano mediante Excel y Power Query.

## 2. Parámetros generales

| Parámetro | Valor |
|---|---|
| Lenguaje | Python 3.12 |
| Semilla aleatoria | 20261111 |
| Fecha inicial | 2025-11-01 |
| Fecha final | 2026-10-31 |
| Transacciones base | 15 000 |
| Clientes ficticios disponibles | 3 000 |
| Moneda | PEN |
| Archivos CSV esperados | 12 |
| Columnas originales | 9 |
| Tasa base de fallos | 4% |

## 3. Distribuciones de probabilidad

### 3.1 Tipos de operación

| Tipo de operación | Probabilidad objetivo |
|---|---:|
| Transferencia | 40% |
| Pago de servicios | 30% |
| Retiro | 20% |
| Depósito | 10% |
| Total | 100% |

### 3.2 Canales bancarios

| Canal | Probabilidad |
|---|---:|
| App móvil | 45% |
| Banca web | 25% |
| Cajero ATM | 20% |
| Ventanilla | 10% |
| Total | 100% |

### 3.3 Compatibilidad entre canales y operaciones

La generación selecciona primero el canal y posteriormente
un tipo de operación compatible con dicho canal.

La siguiente tabla representa las probabilidades conjuntas
objetivo sobre el total de transacciones.

| Canal | Transferencia | Pago de servicios | Retiro | Depósito | Total |
|---|---:|---:|---:|---:|---:|
| App móvil | 27% | 18% | 0% | 0% | 45% |
| Banca web | 13% | 12% | 0% | 0% | 25% |
| Cajero ATM | 0% | 0% | 16% | 4% | 20% |
| Ventanilla | 0% | 0% | 4% | 6% | 10% |
| Total | 40% | 30% | 20% | 10% | 100% |

Esta matriz representa una simplificación del modelo
operativo y no todas las posibilidades de un banco real.

### 3.4 Agencias

| Agencia | Probabilidad |
|---|---:|
| Lima Centro | 30% |
| San Isidro | 25% |
| Miraflores | 20% |
| Arequipa | 15% |
| Trujillo | 10% |
| Total | 100% |

### 3.5 Estados

| Estado | Probabilidad |
|---|---:|
| Exitosa | 96% |
| Fallida | 4% |
| Total | 100% |

Las cantidades efectivas pueden variar respecto de las
probabilidades objetivo debido a la generación aleatoria.

## 4. Rangos de montos

Los montos se expresan en soles peruanos (PEN).

| Tipo de operación | Mínimo | Máximo |
|---|---:|---:|
| Transferencia | 10.00 | 10000.00 |
| Depósito | 20.00 | 15000.00 |
| Retiro | 20.00 | 2000.00 |
| Pago de servicios | 5.00 | 1000.00 |

Los montos se generan mediante una distribución uniforme
dentro del rango establecido y se exportan con dos decimales.

## 5. Rangos de tiempos de procesamiento

Los tiempos se expresan en segundos.

| Canal | Mínimo | Máximo |
|---|---:|---:|
| App móvil | 1.0 | 15.0 |
| Banca web | 2.0 | 25.0 |
| Cajero ATM | 15.0 | 90.0 |
| Ventanilla | 60.0 | 600.0 |

Los tiempos se generan mediante una distribución uniforme
dentro del rango establecido y se exportan con un decimal.

## 6. Identificadores

### Transacciones

- Formato: TX seguido de seis dígitos.
- Identificador inicial: TX000001.
- Identificador final: TX015000.
- Cada transacción base tiene un identificador único.

### Clientes

- Formato: CL seguido de cinco dígitos.
- Rango disponible: CL00001 a CL03000.
- Un cliente puede realizar varias transacciones.
- No se garantiza que todos los clientes disponibles
  aparezcan en el dataset.

## 7. Generación de fechas

- Las fechas se seleccionan aleatoriamente dentro del
  periodo establecido.
- Se utiliza una distribución uniforme por día.
- Se incluyen los días inicial y final del periodo
  como fechas posibles.
- No se establece una cantidad fija de operaciones por mes.
- El formato de exportación es AAAA-MM-DD.

## 8. Exportación de archivos

- Directorio: data/raw/.
- Formato: CSV.
- Codificación: UTF-8.
- Delimitador: coma.
- Separador decimal: punto.
- Primera fila: encabezados de columnas.
- Un archivo por cada mes del periodo.
- Nombre de archivo: transacciones_AAAA_MM.csv.
- Registros ordenados por fecha e identificador.

El campo derivado mes será generado posteriormente
mediante Power Query.

## 9. Reproducibilidad

El script scripts/generar_transacciones.py utiliza
una semilla aleatoria fija para reproducir el dataset.

La ejecución con el mismo código, versión de Python
y parámetros permite obtener los mismos resultados.

El script sobrescribe los archivos CSV mensuales
generados previamente.

## 10. Supuestos y limitaciones

- Todos los datos son completamente sintéticos.
- Las distribuciones y rangos son supuestos de simulación.
- No representan estadísticas reales de la banca peruana.
- Las agencias son unidades ficticias de atribución.
- No se modelan efectos de estacionalidad.
- La probabilidad de fallo es independiente del canal,
  agencia, fecha y tipo de operación.
- Los montos y tiempos utilizan distribuciones uniformes.
- La compatibilidad entre canales y operaciones
  representa una simplificación del negocio.
- Los errores de calidad serán incorporados posteriormente
  mediante un proceso controlado.

## 11. Privacidad

No se utilizan nombres, documentos de identidad, números
de cuenta ni información bancaria real.

## 12. Resultados de generación y validación

Fecha de ejecución: 23/12/2026.

| Indicador | Resultado |
|---|---:|
| Archivos CSV generados | 12 |
| Transacciones generadas | 15000 |
| Identificadores únicos | 15000 |
| Identificadores duplicados | 0 |
| Clientes únicos | 2975 |
| Operaciones exitosas | 14370 |
| Operaciones fallidas | 630 |
| Tasa de fallos | 4.20% |
| Errores de validación | 0 |

### Validación de datos

Se verificaron los archivos mediante el script
scripts/validar_transacciones.py.

Todos los registros cumplieron las reglas de validación
establecidas para el dataset base.

### Comprobación de reproducibilidad

Se calcularon los hashes SHA-256 de los 12 archivos CSV
antes y después de ejecutar nuevamente el generador.

No se encontraron diferencias entre los archivos,
confirmando la reproducibilidad del dataset base.

Estas verificaciones se realizaron antes de incorporar
los errores controlados de calidad de datos.
