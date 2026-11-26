"""Promedio acumulado de lecturas térmicas simuladas (RTD PT100)."""

TEMPERATURAS = [110.5, 112.3, 115.8, 111.2, 118.4] * 2000


def filtrar_ruido_termico(temperaturas):
    """Referencia de complejidad O(N²), con estilo normalizado."""
    temperaturas_filtradas = []
    for indice in range(len(temperaturas)):
        suma_temporal = 0.0
        for posicion in range(indice + 1):
            suma_temporal += temperaturas[posicion]
        temperaturas_filtradas.append(suma_temporal / (indice + 1))
    return temperaturas_filtradas


def filtrar_ruido_termico_optimizado(temperaturas):
    """Calcula el promedio acumulado en una sola pasada: O(N)."""
    temperaturas_filtradas = []
    suma_acumulada = 0.0
    for indice, temperatura in enumerate(temperaturas, start=1):
        suma_acumulada += temperatura
        temperaturas_filtradas.append(suma_acumulada / indice)
    return temperaturas_filtradas


def mostrar_filtrado():
    """Muestra un ejemplo del procesamiento de la serie de prueba."""
    resultados = filtrar_ruido_termico_optimizado(TEMPERATURAS)
    print(f"Lecturas procesadas: {len(resultados)}")
    print("Primeros cinco promedios:", [round(x, 4) for x in resultados[:5]])
    print(f"Máximo promedio acumulado: {max(resultados):.2f} °C")


if __name__ == "__main__":
    mostrar_filtrado()
