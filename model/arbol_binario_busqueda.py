class NodoBowser:
    """
    Nodo del Reino Negro (Árbol Binario de Búsqueda).
    Bowser no tiene reglas de color; su reino crece de forma caótica.
    """
    def __init__(self, valor_hongo):
        self.valor_hongo = valor_hongo
        self.hijo_izquierdo = None
        self.hijo_derecho = None

class BowserArbolBinario:
    """
    Implementación del Reino Negro: Árbol Binario de Búsqueda sin balanceo.
    Cumple con la Fase 1 del proyecto.
    """
    def __init__(self):
        self.castillo_bowser = None

    def tragar_hongo(self, valor_hongo):
        """Bowser traga un hongo y lo guarda en su castillo."""
        self.castillo_bowser = self._tragar_hongo_recursivo(self.castillo_bowser, valor_hongo)

    def _tragar_hongo_recursivo(self, castillo, valor_hongo):
        if castillo is None:
            return NodoBowser(valor_hongo)
        if valor_hongo < castillo.valor_hongo:
            castillo.hijo_izquierdo = self._tragar_hongo_recursivo(castillo.hijo_izquierdo, valor_hongo)
        elif valor_hongo > castillo.valor_hongo:
            castillo.hijo_derecho = self._tragar_hongo_recursivo(castillo.hijo_derecho, valor_hongo)
        return castillo

    def buscar_estrella(self, valor_estrella):
        """Bowser busca una estrella en su reino caótico."""
        return self._buscar_estrella_recursiva(self.castillo_bowser, valor_estrella)

    def _buscar_estrella_recursiva(self, castillo, valor_estrella):
        if castillo is None or castillo.valor_hongo == valor_estrella:
            return castillo is not None
        if valor_estrella < castillo.valor_hongo:
            return self._buscar_estrella_recursiva(castillo.hijo_izquierdo, valor_estrella)
        return self._buscar_estrella_recursiva(castillo.hijo_derecho, valor_estrella)

    def escupir_hongo(self, valor_hongo):
        """Bowser escupe un hongo (eliminación)."""
        self.castillo_bowser = self._escupir_hongo_recursivo(self.castillo_bowser, valor_hongo)

    def _escupir_hongo_recursivo(self, castillo, valor_hongo):
        if castillo is None:
            return castillo
        if valor_hongo < castillo.valor_hongo:
            castillo.hijo_izquierdo = self._escupir_hongo_recursivo(castillo.hijo_izquierdo, valor_hongo)
        elif valor_hongo > castillo.valor_hongo:
            castillo.hijo_derecho = self._escupir_hongo_recursivo(castillo.hijo_derecho, valor_hongo)
        else:
            if castillo.hijo_izquierdo is None:
                return castillo.hijo_derecho
            if castillo.hijo_derecho is None:
                return castillo.hijo_izquierdo
            sucesor = self._encontrar_hongo_minimo(castillo.hijo_derecho)
            castillo.valor_hongo = sucesor.valor_hongo
            castillo.hijo_derecho = self._escupir_hongo_recursivo(castillo.hijo_derecho, sucesor.valor_hongo)
        return castillo

    def _encontrar_hongo_minimo(self, castillo):
        while castillo.hijo_izquierdo is not None:
            castillo = castillo.hijo_izquierdo
        return castillo

    def calcular_altura_castillo(self, castillo=None):
        """Calcula la altura del castillo de Bowser (número de niveles)."""
        if castillo is None:
            castillo = self.castillo_bowser
        if castillo is None:
            return 0
        izq = self.calcular_altura_castillo(castillo.hijo_izquierdo)
        der = self.calcular_altura_castillo(castillo.hijo_derecho)
        return 1 + max(izq, der)

    def recorrer_por_niveles(self):
        """Recorre el árbol por niveles usando una cola (BFS)."""
        from collections import deque
        if self.castillo_bowser is None:
            return []
        cola = deque([self.castillo_bowser])
        resultado = []
        while cola:
            nodo = cola.popleft()
            resultado.append(nodo.valor_hongo)
            if nodo.hijo_izquierdo is not None:
                cola.append(nodo.hijo_izquierdo)
            if nodo.hijo_derecho is not None:
                cola.append(nodo.hijo_derecho)
        return resultado