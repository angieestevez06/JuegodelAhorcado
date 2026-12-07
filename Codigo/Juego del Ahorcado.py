import random

# Lista de palabras posibles
palabras = ["beso", "casa", "perro", "gato", "comer"]

# La computadora elige una palabra al azar
palabra = random.choice(palabras)

letras_usadas = []
intentos = 6
gano = False

print("--- JUEGO DEL AHORCADO ---")
print("La palabra tiene", len(palabra), "letras")

while intentos > 0 and gano == False:

    # Mostrar la palabra con guiones
    texto = ""
    for letra in palabra:
        if letra in letras_usadas:
            texto = texto + letra + " "
        else:
            texto = texto + "_ "

    print("\nPalabra:", texto)
    print("Intentos que te quedan:", intentos)

    # Pedir una letra al jugador
    letra = input("Escribe una letra: ")

    if letra in letras_usadas:
        print("Esa letra ya la usaste")
    else:
        letras_usadas.append(letra)

        if letra in palabra:
            print("Bien, esa letra está")
        else:
            intentos = intentos - 1
            print("Esa letra no está")

    # Revisar si ya adivinó todas las letras
    gano = True
    for l in palabra:
        if l not in letras_usadas:
            gano = False

if gano == True:
    print("\n¡Ganaste! La palabra era:", palabra)
else:
    print("\nPerdiste. La palabra era:", palabra)