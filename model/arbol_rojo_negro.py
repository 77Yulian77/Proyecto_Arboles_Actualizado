class NodoMario:
    """
    Nodo del Reino Rojo (Árbol Rojo-Negro).
    Mario siempre lleva su gorra roja.
    """
    def __init__(self, valor_hongo):
        self.valor_hongo = valor_hongo
        self.hijo_izquierdo = None
        self.hijo_derecho = None
        self.padre = None
        self.color = 'ROJO'

class MarioArbolRojoNegro:
    """
    Implementación del Reino Rojo: Árbol Rojo-Negro funcional.
    Cumple con la Fase 2 del proyecto.
    """
    def __init__(self):
        self.NIL = NodoMario(None)
        self.NIL.color = 'NEGRO'
        self.raiz = self.NIL

    def insertar_hongo(self, valor_hongo):
        """Mario inserta un hongo y corrige el equilibrio."""
        nuevo = NodoMario(valor_hongo)
        nuevo.hijo_izquierdo = self.NIL
        nuevo.hijo_derecho = self.NIL

        padre = None
        actual = self.raiz
        while actual != self.NIL:
            padre = actual
            if nuevo.valor_hongo < actual.valor_hongo:
                actual = actual.hijo_izquierdo
            else:
                actual = actual.hijo_derecho

        nuevo.padre = padre
        if padre is None:
            self.raiz = nuevo
        elif nuevo.valor_hongo < padre.valor_hongo:
            padre.hijo_izquierdo = nuevo
        else:
            padre.hijo_derecho = nuevo

        nuevo.color = 'ROJO'
        self._corregir_insercion(nuevo)

    def _corregir_insercion(self, nodo):
        """Aplica reglas de color y rotaciones para mantener el balance."""
        while nodo != self.raiz and nodo.padre.color == 'ROJO':
            if nodo.padre == nodo.padre.padre.hijo_izquierdo:
                tio = nodo.padre.padre.hijo_derecho
                if tio.color == 'ROJO':
                    nodo.padre.color = 'NEGRO'
                    tio.color = 'NEGRO'
                    nodo.padre.padre.color = 'ROJO'
                    nodo = nodo.padre.padre
                else:
                    if nodo == nodo.padre.hijo_derecho:
                        nodo = nodo.padre
                        self._rotar_izquierda(nodo)
                    nodo.padre.color = 'NEGRO'
                    nodo.padre.padre.color = 'ROJO'
                    self._rotar_derecha(nodo.padre.padre)
            else:
                tio = nodo.padre.padre.hijo_izquierdo
                if tio.color == 'ROJO':
                    nodo.padre.color = 'NEGRO'
                    tio.color = 'NEGRO'
                    nodo.padre.padre.color = 'ROJO'
                    nodo = nodo.padre.padre
                else:
                    if nodo == nodo.padre.hijo_izquierdo:
                        nodo = nodo.padre
                        self._rotar_derecha(nodo)
                    nodo.padre.color = 'NEGRO'
                    nodo.padre.padre.color = 'ROJO'
                    self._rotar_izquierda(nodo.padre.padre)
        self.raiz.color = 'NEGRO'

    def _rotar_izquierda(self, x):
        """Rotación izquierda para mantener propiedades de BST."""
        y = x.hijo_derecho
        x.hijo_derecho = y.hijo_izquierdo
        if y.hijo_izquierdo != self.NIL:
            y.hijo_izquierdo.padre = x
        y.padre = x.padre
        if x.padre is None:
            self.raiz = y
        elif x == x.padre.hijo_izquierdo:
            x.padre.hijo_izquierdo = y
        else:
            x.padre.hijo_derecho = y
        y.hijo_izquierdo = x
        x.padre = y

    def _rotar_derecha(self, x):
        """Rotación derecha para mantener propiedades de BST."""
        y = x.hijo_izquierdo
        x.hijo_izquierdo = y.hijo_derecho
        if y.hijo_derecho != self.NIL:
            y.hijo_derecho.padre = x
        y.padre = x.padre
        if x.padre is None:
            self.raiz = y
        elif x == x.padre.hijo_derecho:
            x.padre.hijo_derecho = y
        else:
            x.padre.hijo_izquierdo = y
        y.hijo_derecho = x
        x.padre = y

    def buscar_estrella(self, valor):
        """Mario busca una estrella en su reino."""
        return self._buscar_rec(self.raiz, valor)

    def _buscar_rec(self, nodo, valor):
        if nodo == self.NIL or nodo.valor_hongo == valor:
            return nodo != self.NIL
        if valor < nodo.valor_hongo:
            return self._buscar_rec(nodo.hijo_izquierdo, valor)
        return self._buscar_rec(nodo.hijo_derecho, valor)

    def recorrer_por_niveles(self):
        """Recorre el árbol por niveles usando una cola (BFS)."""
        from collections import deque
        if self.raiz == self.NIL:
            return []
        cola = deque([self.raiz])
        resultado = []
        while cola:
            nodo = cola.popleft()
            if nodo != self.NIL:
                resultado.append(nodo.valor_hongo)
                if nodo.hijo_izquierdo != self.NIL:
                    cola.append(nodo.hijo_izquierdo)
                if nodo.hijo_derecho != self.NIL:
                    cola.append(nodo.hijo_derecho)
        return resultado