import random
import matplotlib.pyplot as plt

def calcular_resultados(num_canicas, niveles):
    contenedores = [0] * (niveles + 1)

    for _ in range(num_canicas):
        posicion = 0

        for _ in range(niveles):
            direccion = random.choice(["izquierda", "derecha"])

            if direccion == "derecha":
                posicion += 1

        contenedores[posicion] += 1

    return contenedores


def graficar_histograma(resultados):
    contenedores = list(range(len(resultados)))

    plt.bar(contenedores, resultados)
    plt.title("Simulación de Máquina de Galton")
    plt.xlabel("Contenedor")
    plt.ylabel("Cantidad de canicas")
    plt.xticks(contenedores)
    plt.show()


# Programa principal
num_canicas = 3000
niveles = 12

resultados = calcular_resultados(num_canicas, niveles)
graficar_histograma(resultados)

print("Mi repositorio en GitHub: https://gist.github.com/mendezguillensantonio-prog/e37f27e037acebde5c454d46ca49d165.js")

import os
os.system("pause") 