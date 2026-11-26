"""Simulación académica de presión; no controla equipos reales."""


def simular_presion(presion=1.5, cantidad=10):
    """Presenta las lecturas y acciones simuladas de la Tarea 2."""
    print("SIMULACIÓN DE PRESIÓN (sin conexión a equipos)")
    for lectura in range(cantidad):
        print(f"Lectura {lectura + 1}: {presion:.2f} bar")
        if presion >= 6.0:
            print("CRÍTICO: Ruptura inminente. Abortar (simulación).")
            break
        if presion < 2.0:
            print("Acción simulada: Inyectando presión a la red")
            presion += 0.5
        elif presion <= 4.5:
            print("Acción simulada: Flujo nominal estabilizado")
            presion += 0.1
        else:
            print("Acción simulada: Purga de emergencia abierta")
            presion -= 0.8
    print("Proceso de monitoreo finalizado.")


if __name__ == "__main__":
    simular_presion()
