from sandwich import Sandwich
from SandwichVegetariano import SandwichVegetariano
from SandwichCarne import SandwichCarne
from Ventas import Ventas

mi_sandwich = Sandwich("blanco", 2000)
ventas = Ventas()

vegetariano = SandwichVegetariano("integral", 2500, "lechuga, tomate, aguacate")
carne = SandwichCarne("frances", 3000, "roast beef")

#agregar ventas

ventas.agregar_venta(vegetariano)

ventas.mostrar_ventas() 