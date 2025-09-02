from sandwich import Sandwich
class Ventas:
    def __init__(self):
        self.lista_ventas = []

    def agregar_venta(self, sandwich):
        self.lista_ventas.append(sandwich)
        print(f"Agregado: {Sandwich.descripcion()} - precio: ${Sandwich.get_precio()}")

    def mostrar_ventas(self):
        print("Ventas realizadas:")
        for venta in self.lista_ventas:
            print(f"- {venta.descripcion()} (${venta.get_precio()})")
        

        