# algoritmos/greedy.py
import heapq

def busqueda_greedy(problema):
    """
    Greedy: Expande el nodo que parece más cercano a la meta evaluando solo h(n).
    """
    nodo_inicial = problema.estado_inicial()
    # Cola de prioridad: (heuristica_h, contador, estado, camino, costo_g)
    frontera = [(problema.heuristica(nodo_inicial), 0, nodo_inicial, [nodo_inicial], 0.0)]
    visitados = set()
    nodos_expandidos = 0
    contador = 1
    
    while frontera:
        _, _, estado_actual, camino, costo_g = heapq.heappop(frontera)
        
        if estado_actual in visitados:
            continue
        visitados.add(estado_actual)
        nodos_expandidos += 1
        
        if problema.es_meta(estado_actual):
            return camino, nodos_expandidos, costo_g
            
        for accion in problema.acciones(estado_actual):
            nuevo_estado = problema.resultado(estado_actual, accion)
            if nuevo_estado not in visitados:
                h = problema.heuristica(nuevo_estado)
                nuevo_costo_g = costo_g + problema.costo(estado_actual, accion)
                nuevo_camino = camino + [nuevo_estado]
                heapq.heappush(frontera, (h, contador, nuevo_estado, nuevo_camino, nuevo_costo_g))
                contador += 1
                
    return None, nodos_expandidos, float('inf')