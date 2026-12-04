# experimento.py
import json
import os
import time
from problema import ProblemaRecogida
from algoritmos.ucs import busqueda_costo_uniforme
from algoritmos.greedy import busqueda_greedy
from algoritmos.astar import busqueda_astar

def cargar_instancia(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        data = json.load(f)
    # Convertimos las listas a tuplas como espera nuestro problema
    deposito = tuple(data["deposito"])
    puntos = [tuple(p) for p in data["puntos"]]
    return deposito, puntos

def ejecutar_experimento():
    # Tamaños de las instancias que generamos
    tamanos = [5, 10, 15]
    algoritmos = [
        ("UCS", busqueda_costo_uniforme),
        ("Greedy", busqueda_greedy),
        ("A*", busqueda_astar)
    ]
    
    resultados = []
    
    print("Iniciando experimento...\n")
    print(f"{'Instancia':<12} | {'Algoritmo':<10} | {'Costo':<8} | {'Nodos Expandidos':<16} | {'Tiempo (ms)':<12}")
    print("-" * 70)

    for n in tamanos:
        ruta = f"datos/instancia_{n}.json"
        deposito, puntos = cargar_instancia(ruta)
        problema = ProblemaRecogida(deposito, puntos)
        
        for nombre_alg, funcion_alg in algoritmos:
            inicio = time.perf_counter()
            camino, nodos, costo = funcion_alg(problema)
            fin = time.perf_counter()
            
            tiempo_ms = (fin - inicio) * 1000
            
            resultados.append({
                "instancia": n,
                "algoritmo": nombre_alg,
                "costo": round(costo, 2) if costo != float('inf') else "Inf",
                "nodos": nodos,
                "tiempo_ms": round(tiempo_ms, 2)
            })
            
            print(f"n={n:<10} | {nombre_alg:<10} | {costo:<8.2f} | {nodos:<16} | {tiempo_ms:<12.2f}")

    # Guardar resultados en CSV para el informe
    os.makedirs("resultados", exist_ok=True)
    ruta_csv = "resultados/resultados.csv"
    with open(ruta_csv, "w", encoding="utf-8") as f:
        f.write("instancia,algoritmo,costo,nodos_expandidos,tiempo_ms\n")
        for r in resultados:
            f.write(f"{r['instancia']},{r['algoritmo']},{r['costo']},{r['nodos']},{r['tiempo_ms']}\n")
            
    print(f"\n¡Experimento completado! Resultados guardados en: {ruta_csv}")

if __name__ == "__main__":
    ejecutar_experimento()