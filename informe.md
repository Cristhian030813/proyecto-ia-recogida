# Proyecto de Curso: Optimización de Rutas de Recogida de Residuos mediante Búsqueda Heurística

**Autor:** [Cristhian Jesús Cabrera Castillo]
**Institución:** Universidad de Pinar del Río Hermanos Saíz Montes de Oca (UPR)
**Asignatura:** Inteligencia Artificial

---

## 1. Introducción

En el municipio de Pinar del Río, la recogida de residuos sólidos urbanos es un servicio fundamental que enfrenta desafíos logísticos diarios. Actualmente, las rutas de recogida suelen planificarse de forma empírica o basándose en recorridos fijos, lo que puede generar ineficiencias, mayor consumo de combustible y pérdida de tiempo. 

El presente proyecto propone modelar este problema logístico como un **Problema de Búsqueda en Inteligencia Artificial** (Tema 3 del curso). El papel de la IA en esta problemática se centra en la formulación formal del espacio de estados (los puntos de recogida y el depósito) y la aplicación de algoritmos de búsqueda para encontrar la ruta de menor costo (distancia total recorrida). Se busca comparar empíricamente el rendimiento de algoritmos de búsqueda no informada (Costo Uniforme) frente a algoritmos informados (Greedy y A*), evaluando su optimalidad y eficiencia computacional.

## 2. Desarrollo

### 2.1. Modelación del problema
El problema se modela como una variante del Problema del Viajante (TSP), adaptado a la recogida de residuos:
*   **Estado:** Una tupla `(posición_actual, puntos_visitados)` donde `posición_actual` es la coordenada actual del camión y `puntos_visitados` es un conjunto inmutable (`frozenset`) de los puntos ya recolectados.
*   **Estado Inicial:** `(depósito, conjunto_vacío)`.
*   **Acciones:** Moverse a cualquier punto de recogida no visitado. Si todos han sido visitados, la única acción válida es regresar al depósito.
*   **Costo:** La distancia euclidiana entre la posición actual y el punto destino.
*   **Meta:** Haber visitado todos los puntos y encontrarse de vuelta en el depósito.
*   **Heurística (para A* y Greedy):** Distancia euclidiana desde la posición actual hasta el punto no visitado más cercano.

### 2.2. Recolección de datos
Debido a la dificultad de acceder a un registro público digitalizado de las rutas reales de recogida, se desarrolló un **algoritmo propio de generación de datos sintéticos**. Este generador crea coordenadas aleatorias en una cuadrícula de 20x20 (simulando la zona urbana) utilizando una semilla fija (`semilla=42`) para garantizar la total reproducibilidad del experimento. Se generaron instancias con 5, 10 y 15 puntos de recogida. El depósito se fijó en la coordenada (0,0).

### 2.3. Revisión bibliográfica
La modelación y los algoritmos implementados se basan en los fundamentos teóricos del libro de texto *Artificial Intelligence: A Modern Approach* (Russell & Norvig), específicamente en el Capítulo 3 (Búsqueda y resolución de problemas). Se implementaron desde cero los algoritmos de Búsqueda de Costo Uniforme (UCS), Búsqueda Codiciosa (Greedy Best-First) y A*.

### 2.4. Proyecto de programación
El software fue desarrollado en **Python 3.15.2** sin dependencias de terceros para los algoritmos (usando la librería estándar `heapq` para las colas de prioridad). La estructura del proyecto es modular:
*   `datos/generador.py`: Generador de instancias en formato JSON.
*   `problema.py`: Clase que define el entorno, acciones, costos y heurística.
*   `algoritmos/`: Módulos independientes para UCS, Greedy y A*.
*   `experimento.py`: Script que ejecuta las pruebas y guarda los resultados.
*   `grafica.py`: Utiliza `matplotlib` para la visualización de datos.

### 2.5. Descripción del experimento
Se ejecutaron los tres algoritmos sobre las tres instancias generadas. Se midieron tres métricas: **Costo de la ruta** (calidad de la solución), **Nodos expandidos** (esfuerzo de búsqueda) y **Tiempo de ejecución** (en milisegundos).

Los resultados obtenidos fueron los siguientes:

| Instancia | Algoritmo | Costo | Nodos Expandidos | Tiempo (ms) |
| :--- | :--- | :--- | :--- | :--- |
| n=5 | UCS | 42.52 | 82 | 0.57 |
| n=5 | Greedy | 42.52 | 51 | 1.22 |
| n=5 | A* | 42.52 | 65 | 0.85 |
| n=10 | UCS | 73.15 | 5122 | 63.34 |
| n=10 | Greedy | 87.72 | 4184 | 80.29 |
| n=10 | A* | 73.15 | 5009 | 120.38 |
| n=15 | UCS | 75.35 | 245762 | 15046.18 |
| n=15 | Greedy | 97.20 | 212664 | 10800.98 |
| n=15 | A* | 75.35 | 242800 | 18210.11 |

## 3. Conclusiones y recomendaciones

Tras analizar los resultados experimentales, se llega a las siguientes conclusiones:

1.  **Optimalidad:** Los algoritmos **UCS** y **A\*** demostraron ser óptimos, encontrando las rutas de menor costo (73.15 y 75.35) en todos los casos. Por el contrario, **Greedy** sacrificó la optimalidad en favor de la velocidad (obteniendo costos de 87.72 y 97.20). Esto valida la teoría: Greedy se deja engañar por la heurística local y no garantiza la mejor ruta global.
2.  **Eficiencia y Explosión Combinatoria:** A medida que el número de puntos aumentó a 15, el espacio de estados creció factorialmente. UCS y A* exploraron más de 240,000 nodos, tardando más de 15 segundos. Esto demuestra que los algoritmos de búsqueda clásicos colapsan en problemas de alta dimensionalidad sin mecanismos de poda más agresivos.
3.  **Rendimiento de la Heurística:** Aunque A* encontró la solución óptima, no logró reducir significativamente los nodos expandidos respecto a UCS (242,800 vs 245,762). Esto indica que la heurística elegida (distancia al vecino más cercano) es **débil** para este problema. Una heurística más fuerte (como el Árbol de Expansión Mínima) sería necesaria para que A* demuestre su verdadero potencial en instancias mayores.

**Recomendaciones:** Para futuras versiones del proyecto, se recomienda implementar heurísticas más robustas para el problema TSP, o bien explorar metaheurísticas (como Templado Simulado o Algoritmos Genéticos) que puedan manejar grandes cantidades de puntos sin sufrir la explosión combinatoria. Asimismo, la incorporación de datos reales del terreno (distancias por calles) enriquecería el modelo.