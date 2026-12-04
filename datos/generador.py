# datos/generador.py
"""
Generador de instancias para el problema de recogida de residuos.
Simula puntos de recogida en una cuadrícula que representa una zona
de Pinar del Río. Usa semilla fija para reproducibilidad.
"""

import random
import json
import os

def generar_instancia(n_puntos, semilla=42, tamaño=20):
    """
    Genera una instancia con n_puntos de recogida + 1 depósito.
    """
    random.seed(semilla)
    
    # El depósito se coloca en una esquina fija (0, 0)
    deposito = (0, 0)
    
    # Generar puntos únicos
    puntos = set()
    while len(puntos) < n_puntos:
        p = (random.randint(0, tamaño - 1), random.randint(0, tamaño - 1))
        if p != deposito:
            puntos.add(p)
    
    return {
        "deposito": deposito,
        "puntos": sorted(list(puntos)),  # orden estable
        "tamaño": tamaño,
        "semilla": semilla,
        "n_puntos": n_puntos
    }

def guardar_instancia(instancia, ruta):
    """Guarda la instancia en JSON."""
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(instancia, f, indent=2, ensure_ascii=False)
    print(f"Instancia guardada en: {ruta}")

if __name__ == "__main__":
    # Generar 3 instancias de distinto tamaño para el experimento
    tamaños = [5, 10, 15]
    for n in tamaños:
        inst = generar_instancia(n_puntos=n, semilla=42)
        guardar_instancia(inst, f"datos/instancia_{n}.json")
    
    # Mostrar una de ejemplo
    print("\nEjemplo de instancia (n=10):")
    print(json.dumps(generar_instancia(10), indent=2, ensure_ascii=False))