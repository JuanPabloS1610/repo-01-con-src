class Pila:
    def __init__(self):
        self._datos = []

    def apilar(self, valor):
        self._datos.append(valor)

    def desapilar(self):
        return self._datos.pop()
    def tamanio(self): return len(self._datos)
