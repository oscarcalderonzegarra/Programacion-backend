from sandwich import Sandwich
class SandwichCarne(Sandwich):
    def __init__(self, pan, precio, tipo_carne):
        super().__init__(pan, precio)
        self.tipo_carne = tipo_carne
        
    def descripcion(self):
        return f"Sandwich de carne de pan {self.pan} con carne {self.tipo_carne} y un precio de {self.get_precio()}"