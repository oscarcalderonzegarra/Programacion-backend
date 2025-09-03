from Dispositivo import Dispositivo

# Clase hija que representa una computadora
class Computadora(Dispositivo):
    def __init__(self, marca, modelo, precio, ram):
        super().__init__(marca, modelo, precio)
        self.ram = ram

    def descripcion(self):
        return f"Computadora marca {self.marca}, modelo {self.modelo}, RAM: {self.ram} GB"