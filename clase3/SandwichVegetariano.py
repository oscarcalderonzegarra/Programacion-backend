from sandwich import Sandwich
class SandwichVegetariano(Sandwich):
    def __init__(self, pan, precio, tipo_vegetales):
        super().__init__(pan, precio)
        self.tipo_vegetales = tipo_vegetales
        
    def descripcion(self):
        return f"Sandwich vegetariano de pan {self.pan} con vegetales {self.tipo_vegetales} y un precio de {self.get_precio()}"