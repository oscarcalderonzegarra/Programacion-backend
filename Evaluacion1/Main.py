from Tienda import Tienda
from Computadora import Computadora
from Celular import Telefono
from Tablet import Tablet

def main():
    tienda = Tienda()

    # Crear dispositivos
    compu = Computadora("Dell", "XPS 13", 1200000, 16)
    celular = Telefono("Samsung", "Galaxy S22", 800000, 108)
    tablet = Tablet("Apple", "iPad Air", 700000, 10.9)

    # Cambiar el precio de la tablet
    tablet.set_precio(750000)

    # Agregar dispositivos 
    tienda.agregar_dispositivo(compu)
    tienda.agregar_dispositivo(celular)
    tienda.agregar_dispositivo(tablet)

    # Mostrar catálogo
    tienda.mostrar_catalogo()

if __name__ == "__main__":
    main()