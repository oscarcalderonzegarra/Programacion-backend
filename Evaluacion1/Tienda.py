

# Clase que representa la tienda
class Tienda:
    def __init__(self):
        self.dispositivos = []

    def agregar_dispositivo(self, dispositivo):
        self.dispositivos.append(dispositivo)

    def mostrar_catalogo(self):
        total = 0
        print("Catálogo de dispositivos:")
        for dispositivo in self.dispositivos:
            print(f"- {dispositivo.descripcion()} | Precio: ${dispositivo.get_precio():,.0f}")
            total += dispositivo.get_precio()
        print(f"\nValor total del inventario: ${total:,.0f}")


