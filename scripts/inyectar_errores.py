import csv
import random
from pathlib import Path
from collections import Counter

# Configuración general
RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
DIRECTORIO_RAW = RAIZ_PROYECTO / "data" / "raw"
ARCHIVO_REGISTRO = RAIZ_PROYECTO / "docs" / "registro_inyeccion.csv"

SEMILLA = 20261225
TOTAL_BASE = 15000
TOTAL_ARCHIVOS = 12

CAMPOS = [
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

ERRORES = {
    "duplicado": 30,
    "monto_vacio": 20,
    "fecha_invalida": 15,
    "agencia_inconsistente": 25,
    "estado_desconocido": 10,
    "tiempo_negativo": 10,
}

VARIANTES_AGENCIAS = {
    "Lima Centro": " lima centro ",
    "San Isidro": "SAN ISIDRO",
    "Miraflores": "miraflores",
    "Arequipa": "AREQUIPA",
    "Trujillo": " trujillo ",
}


def cargar_transacciones():
    """Carga los archivos CSV mensuales."""

    archivos = sorted(
        DIRECTORIO_RAW.glob("transacciones_*.csv")
    )

    if len(archivos) != TOTAL_ARCHIVOS:
        raise ValueError(
            "Se esperaban exactamente 12 archivos CSV."
        )

    transacciones = {}

    for archivo in archivos:
        with archivo.open(
            "r", encoding="utf-8-sig", newline=""
        ) as entrada:

            lector = csv.DictReader(entrada)

            if lector.fieldnames != CAMPOS:
                raise ValueError(
                    f"Estructura incorrecta: {archivo.name}"
                )

            transacciones[archivo.name] = list(lector)

    return transacciones


def validar_datos_base(transacciones):
    """Comprueba la cantidad y unicidad de los datos base."""

    registros = [
        fila
        for filas in transacciones.values()
        for fila in filas
    ]

    if len(registros) != TOTAL_BASE:
        raise ValueError(
            "El dataset no contiene las 15000 filas base."
        )

    identificadores = [
        fila["id_transaccion"] for fila in registros
    ]

    if (
        "" in identificadores
        or len(set(identificadores)) != TOTAL_BASE
    ):
        raise ValueError(
            "Existen identificadores vacíos o duplicados."
        )

    if ARCHIVO_REGISTRO.exists():
        raise ValueError(
            "Ya existe un registro de inyección. "
            "No se realizará una segunda inyección."
        )


def registrar_error(
    registro,
    archivo,
    identificador,
    tipo_error,
    campo,
    valor_original,
    valor_modificado,
):
    """Registra la evidencia de cada error introducido."""

    registro.append({
        "archivo": archivo,
        "id_transaccion": identificador,
        "tipo_error": tipo_error,
        "campo": campo,
        "valor_original": valor_original,
        "valor_modificado": valor_modificado,
    })


def inyectar_errores(transacciones):
    """Introduce los errores sin reutilizar transacciones."""

    generador = random.Random(SEMILLA)

    referencias = [
        (archivo, indice)
        for archivo, filas in transacciones.items()
        for indice in range(len(filas))
    ]

    seleccionadas = generador.sample(
        referencias, sum(ERRORES.values())
    )

    registro = []
    posicion = 0

    for tipo_error, cantidad in ERRORES.items():

        grupo = seleccionadas[
            posicion:posicion + cantidad
        ]

        posicion += cantidad

        for archivo, indice in grupo:

            fila = transacciones[archivo][indice]
            identificador = fila["id_transaccion"]

            if tipo_error == "duplicado":

                transacciones[archivo].append(fila.copy())

                registrar_error(
                    registro,
                    archivo,
                    identificador,
                    tipo_error,
                    "fila_completa",
                    "1 registro",
                    "2 registros idénticos",
                )

                continue

            if tipo_error == "monto_vacio":
                campo = "monto"
                nuevo_valor = ""

            elif tipo_error == "fecha_invalida":
                campo = "fecha"
                nuevo_valor = "2026-02-30"

            elif tipo_error == "agencia_inconsistente":
                campo = "agencia"
                nuevo_valor = VARIANTES_AGENCIAS[
                    fila[campo]
                ]

            elif tipo_error == "estado_desconocido":
                campo = "estado"
                nuevo_valor = "Desconocido"

            elif tipo_error == "tiempo_negativo":
                campo = "tiempo_proceso_seg"
                nuevo_valor = "-5.0"

            valor_original = fila[campo]
            fila[campo] = nuevo_valor

            registrar_error(
                registro,
                archivo,
                identificador,
                tipo_error,
                campo,
                valor_original,
                nuevo_valor,
            )

    return registro


def validar_inyeccion(transacciones, registro):
    """Comprueba las cantidades antes de guardar."""

    total = sum(
        len(filas)
        for filas in transacciones.values()
    )

    conteo = Counter(
        fila["tipo_error"] for fila in registro
    )

    if total != TOTAL_BASE + ERRORES["duplicado"]:
        raise ValueError(
            "El total de registros no coincide."
        )

    if conteo != Counter(ERRORES):
        raise ValueError(
            "Las cantidades de errores no coinciden."
        )

    identificadores = {
        fila["id_transaccion"] for fila in registro
    }

    if len(identificadores) != sum(ERRORES.values()):
        raise ValueError(
            "Se seleccionaron transacciones repetidas."
        )


def guardar_transacciones(transacciones):
    """Guarda los archivos CSV con los errores introducidos."""

    for nombre, filas in transacciones.items():

        ruta = DIRECTORIO_RAW / nombre

        with ruta.open(
            "w", encoding="utf-8", newline=""
        ) as salida:

            escritor = csv.DictWriter(
                salida, fieldnames=CAMPOS
            )

            escritor.writeheader()
            escritor.writerows(filas)

        print(f"{nombre}: {len(filas)} registros")


def guardar_registro(registro):
    """Exporta el registro de errores para su auditoría."""

    campos_registro = [
        "archivo",
        "id_transaccion",
        "tipo_error",
        "campo",
        "valor_original",
        "valor_modificado",
    ]

    with ARCHIVO_REGISTRO.open(
        "w", encoding="utf-8", newline=""
    ) as salida:

        escritor = csv.DictWriter(
            salida, fieldnames=campos_registro
        )

        escritor.writeheader()
        escritor.writerows(registro)


def main():

    print("INYECCIÓN DE ERRORES CONTROLADOS")
    print("-" * 50)

    transacciones = cargar_transacciones()

    validar_datos_base(transacciones)

    registro = inyectar_errores(transacciones)

    validar_inyeccion(transacciones, registro)

    guardar_transacciones(transacciones)

    guardar_registro(registro)

    print("\nRESUMEN DE INYECCIÓN")
    print("-" * 50)

    print(f"Semilla: {SEMILLA}")
    print(f"Transacciones base: {TOTAL_BASE}")
    print(f"Total de incidencias: {len(registro)}")

    for tipo_error, cantidad in ERRORES.items():
        print(f"  {tipo_error}: {cantidad}")

    total_final = sum(
        len(filas)
        for filas in transacciones.values()
    )

    print(f"\nTotal de registros: {total_final}")
    print(f"Registro generado: {ARCHIVO_REGISTRO.name}")

    print("\nInyección finalizada correctamente.")


if __name__ == "__main__":
    main()