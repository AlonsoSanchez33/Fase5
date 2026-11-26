"""Compara el tiempo de ejecución de los dos algoritmos térmicos."""

from statistics import median
from timeit import repeat

from filtrado_termico import (
    TEMPERATURAS,
    filtrar_ruido_termico,
    filtrar_ruido_termico_optimizado,
)


def evaluar_rendimiento():
    """Realiza tres mediciones por versión y verifica equivalencia."""
    originales = repeat(
        lambda: filtrar_ruido_termico(TEMPERATURAS), repeat=3, number=1
    )
    optimizados = repeat(
        lambda: filtrar_ruido_termico_optimizado(TEMPERATURAS),
        repeat=3,
        number=1,
    )
    tiempo_original = median(originales) * 1000
    tiempo_optimizado = median(optimizados) * 1000
    original = filtrar_ruido_termico(TEMPERATURAS)
    optimizado = filtrar_ruido_termico_optimizado(TEMPERATURAS)
    diferencia = max(abs(a - b) for a, b in zip(original, optimizado))
    equivalentes = len(original) == len(optimizado) and diferencia < 1e-9
    reduccion = (1 - tiempo_optimizado / tiempo_original) * 100
    print(f"Lecturas: {len(TEMPERATURAS)}")
    print(f"Mediana original: {tiempo_original:.3f} ms")
    print(f"Mediana optimizada: {tiempo_optimizado:.3f} ms")
    print(f"Reducción: {reduccion:.2f} %")
    print(f"Aceleración: {tiempo_original / tiempo_optimizado:.1f} veces")
    print(f"Validación: {equivalentes}; diferencia máxima: {diferencia}")


if __name__ == "__main__":
    evaluar_rendimiento()
