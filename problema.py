# problema.py
"""
Modelación formal del problema de recogida de residuos.
Define los estados, acciones, costos, meta y heurística.
"""

import math

class ProblemaRecogida:
    def __init__(self, deposito, puntos):
        """
        deposito: tupla (x, y) del punto de partida.
        puntos: lista de tuplas (x, y) de los puntos a visitar.
        """
        self.deposito = tuple(deposito)
        self.puntos = frozenset(tuple(p) for p in puntos)  # frozenset permite usarlo en sets
        self.todos_los_puntos = self.puntos
        
    def estado_inicial(self):
        # Estado: (posición_actual, puntos_ya_visitados)
        return (self.deposito, frozenset())
    
    def es_meta(self, estado):
        pos, visitados = estado
        # Es meta si hemos visitado todos y estamos de vuelta en el depósito
        return visitados == self.todos_los_puntos and pos == self.deposito
    
    def acciones(self, estado):
        pos, visitados = estado
        # Podemos ir a cualquier punto que no hayamos visitado aún.
        # Si ya visitamos todos, la única acción válida es volver al depósito.
        if visitados == self.todos_los_puntos:
            return [self.deposito]
        
        acciones_posibles = []
        for p in self.todos_los_puntos:
            if p not in visitados:
                acciones_posibles.append(p)
        return acciones_posibles
    
    def resultado(self, estado, accion):
        pos, visitados = estado
        # Si la acción es el depósito (porque ya terminamos), no marcamos nada nuevo
        if accion == self.deposito and visitados == self.todos_los_puntos:
            nuevos_visitados = visitados
        else:
            nuevos_visitados = visitados | {accion}
        
        return (accion, nuevos_visitados)
    
    def costo(self, estado, accion):
        pos, _ = estado
        # Costo de movernos de 'pos' a 'accion' (distancia euclidiana)
        return self.distancia(pos, accion)
    
    def distancia(self, p1, p2):
        """Distancia euclidiana entre dos puntos."""
        return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)
    
    def heuristica(self, estado):
        """
        Heurística: distancia al punto no visitado más cercano.
        Si ya visitamos todos, es la distancia al depósito.
        """
        pos, visitados = estado
        no_visitados = self.todos_los_puntos - visitados
        
        if not no_visitados:
            # Si ya visitamos todos, falta volver al depósito
            return self.distancia(pos, self.deposito)
        
        # Distancia al no visitado más cercano
        return min(self.distancia(pos, p) for p in no_visitados)