# Diccionario de datos

## Proyecto: Control y análisis de operaciones bancarias con Excel

## 1. Descripción del dataset

El dataset representa operaciones bancarias ficticias realizadas
a través de diferentes canales y agencias de un banco peruano.

- Periodo: 01/11/2025 al 31/10/2026.
- Cantidad base: 15 000 transacciones.
- Registros después de la inyección de errores: 15 030.
- Registros separados para revisión: 55.
- Transacciones válidas después de la limpieza: 14 945.
- Moneda: PEN (soles peruanos).
- Fuente: datos sintéticos.
- Formato de origen: CSV.
- Codificación: UTF-8.
- Granularidad: una fila por transacción en los datos base.

## 2. Estructura de los datos

| Campo | Tipo de dato | Descripción | Regla de validación | Ejemplo |
|---|---|---|---|---|
| id_transaccion | Texto | Identificador de la transacción. | Obligatorio y único en los datos base. | TX000001 |
| fecha | Fecha | Fecha de la operación bancaria. | Formato AAAA-MM-DD y dentro del periodo establecido. | 2025-11-15 |
| id_cliente | Texto | Identificador ficticio del cliente. | Obligatorio y no representa a una persona real. | CL00125 |
| tipo_operacion | Categoría | Tipo de operación realizada. | Debe pertenecer al catálogo de operaciones. | Transferencia |
| canal | Categoría | Canal utilizado para realizar la operación. | Debe pertenecer al catálogo de canales. | App móvil |
| monto | Decimal | Importe de la operación en soles. | Mayor que cero, con dos decimales y sin símbolo monetario en el CSV. | 850.50 |
| estado | Categoría | Resultado de la operación. | Exitosa o Fallida. | Exitosa |
| agencia | Categoría | Unidad bancaria de atribución de la operación. | Debe pertenecer al catálogo de agencias. | Lima Centro |
| tiempo_proceso_seg | Decimal | Tiempo de procesamiento en segundos. | Mayor o igual a cero, con un decimal. | 12.5 |

## 3. Catálogos de valores permitidos

### 3.1 Tipos de operación

- Transferencia
- Depósito
- Retiro
- Pago de servicios

### 3.2 Canales

- App móvil
- Banca web
- Cajero ATM
- Ventanilla

### 3.3 Estados

- Exitosa
- Fallida

### 3.4 Agencias

- Lima Centro
- San Isidro
- Miraflores
- Arequipa
- Trujillo

## 4. Campos derivados y técnicos

| Campo | Tipo de dato | Descripción | Regla | Ejemplo |
|---|---|---|---|---|
| archivo_origen | Texto | Nombre del archivo CSV del que proviene la transacción. | Debe identificar el archivo de origen del registro. | transacciones_2025_11.csv |
| mes | Fecha | Mes correspondiente a la transacción. | Primer día del mes de la fecha de la operación. | 2025-11-01 |

El campo archivo_origen se incorporó durante la importación de
los archivos CSV mediante Power Query para mantener la trazabilidad
de las transacciones.

El campo mes se generó mediante Power Query utilizando el primer
día del mes de cada transacción válida.

La base limpia contiene 11 campos: nueve campos originales,
un campo técnico y un campo derivado.

## 5. Reglas de negocio

- Cada transacción base tendrá un identificador único.
- Un cliente ficticio puede realizar varias transacciones.
- Las operaciones exitosas y fallidas se incluyen en el
  recuento de operaciones válidas.
- El monto exitoso considera únicamente las operaciones
  cuyo estado sea Exitosa.
- Las operaciones fallidas se consideran para calcular
  la tasa de fallos, pero no el monto exitoso.
- El ticket promedio exitoso se calcula dividiendo el
  monto exitoso entre la cantidad de operaciones exitosas.
- La agencia representa una unidad de atribución ficticia,
  incluso cuando la operación se realiza por canales digitales.
- Los datos originales no deben modificarse manualmente.

## 6. Reglas de calidad de datos

- Identificadores de transacción obligatorios y únicos en la base limpia.
- Identificadores de cliente no vacíos.
- Fechas válidas dentro del periodo establecido.
- Montos numéricos y mayores que cero.
- Categorías pertenecientes a los catálogos permitidos.
- Tiempos de procesamiento mayores o iguales a cero.
- Identificación y eliminación de copias duplicadas exactas.
- Identificación de conflictos entre registros con el mismo identificador.
- Separación de registros inválidos y documentación de sus motivos de revisión.
- Normalización de nombres inconsistentes de agencias.
- Conservación del archivo de origen para garantizar la trazabilidad.
- Ausencia de valores nulos y errores en la base limpia.
- Conciliación entre los registros originales, las copias duplicadas
  retiradas, los registros para revisión y las transacciones válidas.

Estas reglas se aplicaron mediante Power Query durante el proceso
de limpieza y transformación de los datos.

Los registros inválidos fueron separados de la base limpia sin
inventar ni sustituir valores cuya información no podía recuperarse.

## 7. Privacidad

Todos los registros son sintéticos y no representan
información real de clientes ni de entidades bancarias.

## 8. Indicadores clave de desempeño (KPI)

Los indicadores se calculan a partir de las transacciones válidas
contenidas en tbl_operaciones, después del proceso de limpieza
y validación realizado mediante Power Query.

### 8.1 Definición de indicadores

| Indicador | Método de cálculo | Operaciones consideradas | Unidad |
|---|---|---|---|
| Cantidad de operaciones | Recuento de identificadores de transacción válidos. | Todas | Operaciones |
| Monto exitoso | Suma de los montos de las operaciones exitosas. | Exitosas | PEN |
| Ticket promedio exitoso | Monto exitoso dividido entre la cantidad de operaciones exitosas. | Exitosas | PEN |
| Tasa de fallos | Cantidad de operaciones fallidas dividida entre la cantidad total de operaciones válidas. | Todas | Porcentaje |
| Variación mensual del monto exitoso | Monto exitoso del mes actual dividido entre el monto exitoso del mes anterior, menos uno. | Exitosas | Porcentaje |
| Tiempo medio de procesamiento | Promedio del tiempo de procesamiento de las operaciones válidas. | Todas | Segundos |

### 8.2 Reglas de cálculo

- Los indicadores globales de la hoja KPI consideran la totalidad
  de la base limpia y no dependen de los segmentadores de la
  hoja ANALISIS.
- Las operaciones fallidas no se incluyen en el monto exitoso
  ni en el ticket promedio exitoso.
- La tasa de fallos considera las operaciones fallidas respecto
  al total de operaciones válidas.
- La variación mensual se calcula utilizando meses consecutivos
  ordenados cronológicamente.
- El indicador global de variación mensual representa la variación
  del último mes del periodo respecto al mes anterior.
- Para el periodo actual, se compara octubre de 2026 con
  septiembre de 2026.
- Las variaciones porcentuales mensuales no deben sumarse.
- El tiempo medio de procesamiento se expresa en segundos.

### 8.3 Tratamiento de casos límite

| Escenario | Resultado esperado |
|---|---|
| Sin operaciones válidas | Cantidad de operaciones igual a 0. |
| Sin operaciones exitosas | Monto exitoso igual a S/ 0.00. |
| Sin operaciones exitosas | Ticket promedio exitoso igual a N/D. |
| Sin operaciones totales | Tasa de fallos igual a N/D. |
| Todas las operaciones son fallidas | Tasa de fallos igual a 100%. |
| Primer mes del periodo | Variación mensual igual a N/D. |
| Monto exitoso del mes anterior igual a cero | Variación mensual igual a N/D. |
| Sin registros de tiempo de procesamiento | Tiempo medio igual a N/D. |
| Segmentación sin registros | Las tablas dinámicas no muestran operaciones asociadas a la combinación seleccionada. |

N/D significa no disponible y se utiliza cuando no existen
datos suficientes para calcular un indicador.

No debe confundirse un resultado igual a cero con un indicador
que no puede calcularse.

### 8.4 Resultados de referencia

Periodo: noviembre de 2025 a octubre de 2026.

| Indicador | Resultado | Comprobación |
|---|---:|---|
| Cantidad de operaciones | 14 945 | OK |
| Monto exitoso | S/ 43,916,991.20 | OK |
| Ticket promedio exitoso | S/ 3,066.83 | OK |
| Tasa de fallos | 4.18% | OK |
| Variación mensual del monto exitoso | -5.47% | OK |
| Tiempo medio de procesamiento | 48.73 segundos | OK |

Los resultados corresponden al conjunto de datos actual,
sin filtros activos.

Las seis comprobaciones se realizaron mediante valores de
referencia, recuentos, sumas y cálculos de contraste.

La variación mensual también se verificó utilizando la columna
original fecha para calcular los montos exitosos de septiembre
y octubre de 2026.

### 8.5 Formatos de presentación

- Cantidad de operaciones: número entero.
- Montos monetarios: soles peruanos con dos decimales.
- Porcentajes: dos decimales en la hoja de control KPI.
- Tiempo de procesamiento: segundos con dos decimales.
- Meses: formato AAAA-MM.
- Comprobaciones correctas: color verde.
- Comprobaciones que requieren revisión: color rojo.
- Variaciones mensuales positivas: color verde.
- Variaciones mensuales negativas: color rojo.
