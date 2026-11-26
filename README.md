# Sistema modular de monitoreo y simulación de procesos industriales

**Estudiante:** Alonso Sánchez Álvarez  
**Grupo:** 18  
**Tutor:** Luis Fernando Salas Núñez  
**Curso:** Lenguajes Interpretados (202037696)  
**Programa:** Ingeniería Electrónica – UNAD

## Descripción

Proyecto académico que integra tres ejercicios independientes: simulación de presión en redes de gas natural, consulta de registros de un medidor Eastron SDM630 y filtrado térmico de lecturas RTD PT100. Los módulos comparten un menú de consola y se organizan según PEP 8. No hay conexión a dispositivos reales. Los umbrales son didácticos y no constituyen parámetros operativos ni de seguridad industrial.

## Archivos

- `main.py`: menú principal.
- `control_presion.py`: simulación de lecturas de presión.
- `consulta_sdm630.py`: diccionario y consultas por dirección o nombre.
- `filtrado_termico.py`: promedio acumulado original y optimizado.
- `evaluacion_rendimiento.py`: mediciones y validación de equivalencia.
- `test_modulos.py`: pruebas unitarias básicas.

## Ejecución

Requiere Python 3.8 o posterior. No requiere bibliotecas externas.

```bash
python main.py
python -m unittest -v
```

## Resultados históricos de la Tarea 4

| Indicador | Resultado |
|---|---:|
| Lecturas | 10.000 |
| Mediana original | 3072,135 ms |
| Mediana optimizada | 1,348 ms |
| Reducción | 99,96 % |
| Aceleración | 2279,3 veces |
| Diferencia máxima | 0 |
| Complejidad | O(N²) → O(N) |

Estos resultados fueron reportados en el informe de la Tarea 4 en Google Colab. Las mediciones nuevas pueden variar según el equipo y el intérprete. Se mide tiempo transcurrido de ejecución mediante `timeit`, no porcentaje de utilización de CPU.

[Cuaderno de Google Colab de la Tarea 4](https://colab.research.google.com/drive/1La79udRZ5LeJnEZpbQvmyx3BNkV6CRDk?usp=sharing)

## Referencias técnicas

- PEP 8: https://peps.python.org/pep-0008/
- timeit: https://docs.python.org/3/library/timeit.html
