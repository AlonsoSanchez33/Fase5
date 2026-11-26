"""Menú de integración de las simulaciones industriales académicas."""

from consulta_sdm630 import consultar_registros
from control_presion import simular_presion
from evaluacion_rendimiento import evaluar_rendimiento
from filtrado_termico import mostrar_filtrado


def main():
    """Ejecuta el menú hasta que el usuario seleccione salir."""
    acciones = {
        "1": simular_presion,
        "2": consultar_registros,
        "3": mostrar_filtrado,
        "4": evaluar_rendimiento,
    }
    while True:
        print("\nSISTEMA MODULAR DE MONITOREO INDUSTRIAL")
        print("1. Simulación de presión")
        print("2. Consulta de registros SDM630")
        print("3. Filtrado térmico RTD PT100")
        print("4. Evaluación de rendimiento")
        print("0. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "0":
            print("Sistema finalizado.")
            break
        accion = acciones.get(opcion)
        if accion is None:
            print("Opción inválida. Intente nuevamente.")
        else:
            accion()


if __name__ == "__main__":
    main()
