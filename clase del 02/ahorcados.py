#juego del ahorcado
import random
palabras = ["manzana","banana","naranja","pera","uva","kiwi","melon","cereza","fresa","mango","papaya","piña","coco","limon","lima","durazno","ciruela","albaricoque","frambuesa","zarzamora"]

print("Bienvenido al juego del ahorcado")
print("Tienes 6 intentos para adivinar la palabra")
palabra = random.choice(palabras)
letras_adivinadas = []
intentos = 6
while intentos > 0:
    letra = input("Ingresa una letra: ").lower()
    if letra in letras_adivinadas:
        print("Ya has adivinado esa letra")
        continue
    letras_adivinadas.append(letra)
    if letra in palabra:
        print("¡Bien! La letra está en la palabra")
    else:
        intentos -= 1
        print(f"La letra no está en la palabra. Te quedan {intentos} intentos")
    palabra_mostrada = ""
    for l in palabra:
        if l in letras_adivinadas:
            palabra_mostrada += l + " "
        else:
            palabra_mostrada += "_ "
    print(palabra_mostrada)
    if "_" not in palabra_mostrada:
        print("¡Felicidades! Has adivinado la palabra")
        break