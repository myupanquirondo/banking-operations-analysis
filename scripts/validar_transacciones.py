import csv
import re
import sys
from collections import Counter
from datetime import date
from decimal import Decimal
from pathlib import Path


# 1. Configuración general

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
CARPETA_DATOS = RAIZ_PROYECTO / "data" / "raw"

TOTAL_ESPERADO = 15000
FECHA_INICIO = date(2025, 11, 1)
FECHA_FIN = date(2026, 10, 31)

CAMPOS_ESPERADOS = [
    "id_transaccion",
    "fecha",
    "id_cliente",
    "tipo_operacion",
    "canal",
    "monto",
    "estado",
    "agencia",
    "tiempo_proceso_seg",
]

ARCHIVOS_ESPERADOS = {
    f"transacciones_{anio}_{mes:02d}.csv"
    for anio, meses in [
        (2025, range(11, 13)),
        (2026, range(1, 11)),
    ]
    for mes in meses
}


# 2. Catálogos y reglas de validación

OPERACIONES_POR_CANAL = {
    "App móvil": {"Transferencia", "Pago de servicios"},
    "Banca web": {"Transferencia", "Pago de servicios"},
    "Cajero ATM": {"Retiro", "Depósito"},
    "Ventanilla": {"Retiro", "Depósito"},
}

RANGOS_MONTOS = {
    "Transferencia": (10, 10000),
    "Depósito": (20, 15000),
    "Retiro": (20, 2000),
    "Pago de servicios": (5, 1000),
}

RANGOS_TIEMPOS = {
    "App móvil": (1, 15),
    "Banca web": (2, 25),
    "Cajero ATM": (15, 90),
    "Ventanilla": (60, 600),
}

ESTADOS = {"Exitosa", "Fallida"}

AGENCIAS = {
    "Lima Centro",
    "San Isidro",
    "Miraflores",
    "Arequipa",
    "Trujillo",
}


# 3. Validación individual de transacciones

def validar_transaccion(registro, nombre_archivo):
    errores = []

    id_transaccion = registro["id_transaccion"]
    id_cliente = registro["id_cliente"]
    tipo_operacion = registro["tipo_operacion"]
    canal = registro["canal"]
    monto = registro["monto"]
    tiempo = registro["tiempo_proceso_seg"]

    # Identificador de transacción
    if not re.fullmatch(r"TX[0-9]{6}", id_transaccion):
        errores.append("Identificador de transacción inválido")

    # Identificador de cliente
    if not re.fullmatch(r"CL[0-9]{5}", id_cliente):
        errores.append("Identificador de cliente inválido")
    elif not 1 <= int(id_cliente[2:]) <= 3000:
        errores.append("Identificador de cliente fuera del rango")

    # Fecha y correspondencia con el archivo mensual
    try:
        fecha = date.fromisoformat(registro["fecha"])

        if fecha.isoformat() != registro["fecha"]:
            errores.append("Formato de fecha incorrecto")

        if not FECHA_INICIO <= fecha <= FECHA_FIN:
            errores.append("Fecha fuera del periodo")

        archivo_esperado = (
            f"transacciones_{fecha.year}_{fecha.month:02d}.csv"
        )

        if nombre_archivo != archivo_esperado:
            errores.append("Fecha no corresponde al archivo mensual")

    except ValueError:
        errores.append("Fecha inválida")

    # Tipo de operación y canal
    if tipo_operacion not in RANGOS_MONTOS:
        errores.append("Tipo de operación desconocido")

    if canal not in OPERACIONES_POR_CANAL:
        errores.append("Canal desconocido")
    elif tipo_operacion not in OPERACIONES_POR_CANAL[canal]:
        errores.append("Operación incompatible con el canal")

    # Monto
    if not re.fullmatch(r"[0-9]+\.[0-9]{2}", monto):
        errores.append("Monto con formato incorrecto")
    else:
        valor_monto = Decimal(monto)

        if valor_monto <= 0:
            errores.append("Monto menor o igual a cero")

        if tipo_operacion in RANGOS_MONTOS:
            minimo, maximo = RANGOS_MONTOS[tipo_operacion]

            if not minimo <= valor_monto <= maximo:
                errores.append("Monto fuera del rango establecido")

    # Estado
    if registro["estado"] not in ESTADOS:
        errores.append("Estado desconocido")

    # Agencia
    if registro["agencia"] not in AGENCIAS:
        errores.append("Agencia desconocida")

    # Tiempo de procesamiento
    if not re.fullmatch(r"[0-9]+\.[0-9]", tiempo):
        errores.append("Tiempo con formato incorrecto")
    else:
        valor_tiempo = Decimal(tiempo)

        if canal in RANGOS_TIEMPOS:
            minimo, maximo = RANGOS_TIEMPOS[canal]

            if not minimo <= valor_tiempo <= maximo:
                errores.append("Tiempo fuera del rango establecido")

    return errores


# 4. Validación de archivos CSV

def validar_archivos():
    errores = []
    transacciones = []

    archivos = sorted(CARPETA_DATOS.glob("*.csv"))
    nombres_archivos = {archivo.name for archivo in archivos}

    faltantes = ARCHIVOS_ESPERADOS - nombres_archivos
    adicionales = nombres_archivos - ARCHIVOS_ESPERADOS

    if faltantes:
        errores.append(f"Archivos faltantes: {sorted(faltantes)}")

    if adicionales:
        errores.append(f"Archivos adicionales: {sorted(adicionales)}")

    if len(archivos) != 12:
        errores.append("La cantidad de archivos CSV no es 12")

    print("VALIDACIÓN DE ARCHIVOS CSV")
    print("-" * 50)

    for archivo in archivos:
        cantidad = 0

        try:
            with archivo.open(
                mode="r",
                encoding="utf-8",
                newline="",
            ) as contenido:

                lector = csv.DictReader(contenido, strict=True)

                if lector.fieldnames != CAMPOS_ESPERADOS:
                    errores.append(
                        f"{archivo.name}: encabezados incorrectos"
                    )
                    continue

                for numero_fila, registro in enumerate(lector, start=2):
                    cantidad += 1

                    if None in registro or None in registro.values():
                        errores.append(
                            f"{archivo.name}, fila {numero_fila}: "
                            "Cantidad incorrecta de columnas"
                        )
                        continue

                    errores_fila = validar_transaccion(
                        registro,
                        archivo.name,
                    )

                    for error in errores_fila:
                        errores.append(
                            f"{archivo.name}, fila {numero_fila}: "
                            f"{error}"
                        )

                    transacciones.append(registro)

        except (OSError, UnicodeError, csv.Error) as error:
            errores.append(f"{archivo.name}: {error}")

        if cantidad == 0:
            errores.append(f"{archivo.name}: archivo sin registros")

        print(f"{archivo.name}: {cantidad} registros")

    return transacciones, errores, len(archivos)


# 5. Validaciones generales del dataset

def validar_dataset(transacciones, errores):
    total = len(transacciones)

    if total != TOTAL_ESPERADO:
        errores.append(
            f"Total incorrecto: {total}, "
            f"esperado: {TOTAL_ESPERADO}"
        )

    identificadores = [
        registro["id_transaccion"]
        for registro in transacciones
    ]

    conteo_ids = Counter(identificadores)

    duplicados = sum(
        cantidad - 1
        for cantidad in conteo_ids.values()
        if cantidad > 1
    )

    if duplicados:
        errores.append(
            f"Identificadores duplicados: {duplicados}"
        )

    ids_esperados = {
        f"TX{numero:06d}"
        for numero in range(1, TOTAL_ESPERADO + 1)
    }

    if set(identificadores) != ids_esperados:
        errores.append(
            "Los identificadores no coinciden con la secuencia esperada"
        )

    estados = Counter(
        registro["estado"]
        for registro in transacciones
    )

    exitosas = estados["Exitosa"]
    fallidas = estados["Fallida"]

    tasa_fallos = fallidas / total if total else 0

    if not 0.03 <= tasa_fallos <= 0.05:
        errores.append("Tasa de fallos fuera del rango de 3% a 5%")

    clientes = {
        registro["id_cliente"]
        for registro in transacciones
    }

    return {
        "total": total,
        "ids_unicos": len(conteo_ids),
        "duplicados": duplicados,
        "clientes": len(clientes),
        "exitosas": exitosas,
        "fallidas": fallidas,
        "tasa_fallos": tasa_fallos,
    }


# 6. Presentación de resultados

def main():
    transacciones, errores, cantidad_archivos = validar_archivos()

    resumen = validar_dataset(transacciones, errores)

    print("\nRESUMEN DE VALIDACIÓN")
    print("-" * 50)
    print(f"Archivos CSV: {cantidad_archivos}")
    print(f"Total de registros: {resumen['total']}")
    print(f"Identificadores únicos: {resumen['ids_unicos']}")
    print(f"Identificadores duplicados: {resumen['duplicados']}")
    print(f"Clientes únicos: {resumen['clientes']}")
    print(f"Operaciones exitosas: {resumen['exitosas']}")
    print(f"Operaciones fallidas: {resumen['fallidas']}")
    print(f"Tasa de fallos: {resumen['tasa_fallos']:.2%}")
    print(f"Errores detectados: {len(errores)}")

    if errores:
        print("\nDETALLE DE ERRORES")
        print("-" * 50)

        for error in errores[:20]:
            print(f"- {error}")

        if len(errores) > 20:
            print(f"... y {len(errores) - 20} errores adicionales")

        print("\nRESULTADO: VALIDACIÓN NO SUPERADA")
        return 1

    print("\nRESULTADO: VALIDACIÓN SUPERADA")
    print("Todos los registros cumplen las reglas establecidas.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
