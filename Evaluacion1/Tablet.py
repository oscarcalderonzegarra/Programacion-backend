from Dispositivo import Dispositivo
class Tablet(Dispositivo):
    def __init__(self, marca, modelo, precio, pulgadas):
        super().__init__(marca, modelo, precio)
        self.pulgadas = pulgadas

    def descripcion(self):
        return f"Tablet marca {self.marca}, modelo {self.modelo}, Pantalla: {self.pulgadas} pulgadas"


