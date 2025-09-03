from Dispositivo import Dispositivo

# Clase hija que representa un teléfono
class Telefono(Dispositivo):
    def __init__(self, marca, modelo, precio, camara):
        super().__init__(marca, modelo, precio)
        self.camara = camara

    def descripcion(self):
        return f"Teléfono marca {self.marca}, modelo {self.modelo}, Cámara: {self.camara} MP"