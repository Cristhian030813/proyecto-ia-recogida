# grafica.py
import csv
import matplotlib.pyplot as plt
import os

def leer_resultados():
    datos = {"UCS": {"n": [], "costo": [], "nodos": [], "tiempo": []},
             "Greedy": {"n": [], "costo": [], "nodos": [], "tiempo": []},
             "A*": {"n": [], "costo": [], "nodos": [], "tiempo": []}}
    
    with open("resultados/resultados.csv", "r", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            alg = fila["algoritmo"]
            datos[alg]["n"].append(int(fila["instancia"]))
            datos[alg]["costo"].append(float(fila["costo"]))
            datos[alg]["nodos"].append(int(fila["nodos_expandidos"]))
            datos[alg]["tiempo"].append(float(fila["tiempo_ms"]))
    return datos

def crear_graficas():
    datos = leer_resultados()
    os.makedirs("resultados", exist_ok=True)
    
    # 1. Gráfica de Costo
    plt.figure(figsize=(10, 6))
    ancho = 0.25
    instancias = datos["UCS"]["n"]
    x = range(len(instancias))
    
    plt.bar([i - ancho for i in x], datos["UCS"]["costo"], width=ancho, label="UCS", color="blue")
    plt.bar(x, datos["Greedy"]["costo"], width=ancho, label="Greedy", color="orange")
    plt.bar([i + ancho for i in x], datos["A*"]["costo"], width=ancho, label="A*", color="green")
    
    plt.title("Comparación de Costo de Ruta por Algoritmo")
    plt.xlabel("Número de puntos (n)")
    plt.ylabel("Costo total de la ruta")
    plt.xticks(x, [f"n={n}" for n in instancias])
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig("resultados/grafica_costo.png")
    plt.show()

    # 2. Gráfica de Nodos Expandidos (Escala Logarítmica para ver bien las diferencias)
    plt.figure(figsize=(10, 6))
    plt.bar([i - ancho for i in x], datos["UCS"]["nodos"], width=ancho, label="UCS", color="blue")
    plt.bar(x, datos["Greedy"]["nodos"], width=ancho, label="Greedy", color="orange")
    plt.bar([i + ancho for i in x], datos["A*"]["nodos"], width=ancho, label="A*", color="green")
    
    plt.title("Comparación de Nodos Expandidos por Algoritmo")
    plt.xlabel("Número de puntos (n)")
    plt.ylabel("Nodos Expandidos (escala logarítmica)")
    plt.yscale('log') # Escala logarítmica por la gran diferencia
    plt.xticks(x, [f"n={n}" for n in instancias])
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig("resultados/grafica_nodos.png")
    plt.show()

if __name__ == "__main__":
    crear_graficas()