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
