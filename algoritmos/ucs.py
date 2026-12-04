# algoritmos/ucs.py
import heapq

def busqueda_costo_uniforme(problema):
    """
    UCS: Expande el nodo con el menor costo acumulado g(n).
    Retorna (camino, nodos_expandidos, costo_total).
    """
    nodo_inicial = problema.estado_inicial()
    # La cola de prioridad guarda tuplas: (costo_g, contador, estado, camino)
    # Usamos un contador para evitar comparar estados si los costos son iguales
    frontera = [(0.0, 0, nodo_inicial, [nodo_inicial])]
    visitados = set()
    nodos_expandidos = 0
    contador = 1
    
    while frontera:
        costo_g, _, estado_actual, camino = heapq.heappop(frontera)
        
        if estado_actual in visitados:
            continue
        visitados.add(estado_actual)
        nodos_expandidos += 1
        
        if problema.es_meta(estado_actual):
            return camino, nodos_expandidos, costo_g
            
        for accion in problema.acciones(estado_actual):
            nuevo_estado = problema.resultado(estado_actual, accion)
            if nuevo_estado not in visitados:
                nuevo_costo_g = costo_g + problema.costo(estado_actual, accion)
                nuevo_camino = camino + [nuevo_estado]
                heapq.heappush(frontera, (nuevo_costo_g, contador, nuevo_estado, nuevo_camino))
                contador += 1
                
    return None, nodos_expandidos, float('inf')