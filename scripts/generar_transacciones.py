import csv
import random
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path


# 1. Configuración general

SEMILLA = 20261111
TOTAL_TRANSACCIONES = 15000
TOTAL_CLIENTES = 3000
FECHA_INICIO = date(2025, 11, 1)
FECHA_FIN = date(2026, 10, 31)
TASA_FALLOS = 0.04

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
CARPETA_SALIDA = RAIZ_PROYECTO / "data" / "raw"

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


# 2. Distribuciones y catálogos

CANALES = {
    "App móvil": 45,
    "Banca web": 25,
    "Cajero ATM": 20,
    "Ventanilla": 10,
}

AGENCIAS = {
    "Lima Centro": 30,
    "San Isidro": 25,
    "Miraflores": 20,
    "Arequipa": 15,
    "Trujillo": 10,
}

OPERACIONES_POR_CANAL = {
    "App móvil": {
        "Transferencia": 27,
        "Pago de servicios": 18,
    },
    "Banca web": {
        "Transferencia": 13,
        "Pago de servicios": 12,
    },
    "Cajero ATM": {
        "Retiro": 16,
        "Depósito": 4,
    },
    "Ventanilla": {
        "Retiro": 4,
        "Depósito": 6,
    },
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


# 3. Funciones de generación

def seleccionar_ponderado(opciones):
    return random.choices(
        population=list(opciones.keys()),
        weights=list(opciones.values()),
        k=1,
    )[0]


def generar_fecha():
    dias_periodo = (FECHA_FIN - FECHA_INICIO).days
    dias_aleatorios = random.randint(0, dias_periodo)

    return FECHA_INICIO + timedelta(days=dias_aleatorios)


def generar_transaccion(numero):
    fecha = generar_fecha()
    canal = seleccionar_ponderado(CANALES)
    tipo_operacion = seleccionar_ponderado(
        OPERACIONES_POR_CANAL[canal]
    )

    monto_minimo, monto_maximo = RANGOS_MONTOS[tipo_operacion]
    tiempo_minimo, tiempo_maximo = RANGOS_TIEMPOS[canal]

    monto = random.randint(
        monto_minimo * 100,
        monto_maximo * 100,
    ) / 100

    tiempo = random.randint(
        tiempo_minimo * 10,
        tiempo_maximo * 10,
    ) / 10

    estado = (
        "Fallida"
        if random.random() < TASA_FALLOS
        else "Exitosa"
    )

    return {
        "id_transaccion": f"TX{numero:06d}",
        "fecha": fecha.isoformat(),
        "id_cliente": f"CL{random.randint(1, TOTAL_CLIENTES):05d}",
        "tipo_operacion": tipo_operacion,
        "canal": canal,
        "monto": f"{monto:.2f}",
        "estado": estado,
        "agencia": seleccionar_ponderado(AGENCIAS),
        "tiempo_proceso_seg": f"{tiempo:.1f}",
    }


def generar_dataset():
    random.seed(SEMILLA)

    return [
        generar_transaccion(numero)
        for numero in range(1, TOTAL_TRANSACCIONES + 1)
    ]


# 4. Exportación de archivos CSV mensuales

def exportar_csv_mensuales(transacciones):
    CARPETA_SALIDA.mkdir(parents=True, exist_ok=True)

    transacciones_por_mes = defaultdict(list)

    for transaccion in transacciones:
        mes = transaccion["fecha"][:7].replace("-", "_")
        transacciones_por_mes[mes].append(transaccion)

    for mes, registros in sorted(transacciones_por_mes.items()):
        nombre_archivo = f"transacciones_{mes}.csv"
        ruta_archivo = CARPETA_SALIDA / nombre_archivo

        registros.sort(
            key=lambda registro: (
                registro["fecha"],
                registro["id_transaccion"],
            )
        )

        with ruta_archivo.open(
            mode="w",
            encoding="utf-8",
            newline="",
        ) as archivo:
            escritor = csv.DictWriter(
                archivo,
                fieldnames=CAMPOS,
                delimiter=",",
            )

            escritor.writeheader()
            escritor.writerows(registros)

        print(f"{nombre_archivo}: {len(registros)} registros")

    return len(transacciones_por_mes)


# 5. Resumen de resultados

def mostrar_distribucion(titulo, transacciones, campo):
    conteo = Counter(
        transaccion[campo]
        for transaccion in transacciones
    )

    print(f"\n{titulo}")

    for valor, cantidad in conteo.most_common():
        porcentaje = cantidad / len(transacciones) * 100

        print(f"  {valor}: {cantidad} ({porcentaje:.2f}%)")


def mostrar_resumen(transacciones, archivos_generados):
    print("\nRESUMEN DE GENERACIÓN")
    print("-" * 45)
    print(f"Semilla: {SEMILLA}")
    print(f"Total de transacciones: {len(transacciones)}")
    print(f"Archivos CSV generados: {archivos_generados}")

    clientes = {
        transaccion["id_cliente"]
        for transaccion in transacciones
    }

    print(f"Clientes únicos: {len(clientes)}")

    mostrar_distribucion(
        "Estados de las operaciones:",
        transacciones,
        "estado",
    )

    mostrar_distribucion(
        "Tipos de operación:",
        transacciones,
        "tipo_operacion",
    )

    mostrar_distribucion(
        "Canales bancarios:",
        transacciones,
        "canal",
    )

    mostrar_distribucion(
        "Agencias bancarias:",
        transacciones,
        "agencia",
    )

    print("\nGeneración finalizada correctamente.")


# 6. Ejecución principal

def main():
    print("GENERACIÓN DE TRANSACCIONES BANCARIAS")
    print("-" * 45)

    transacciones = generar_dataset()
    archivos_generados = exportar_csv_mensuales(transacciones)

    mostrar_resumen(transacciones, archivos_generados)


if __name__ == "__main__":
    main()
