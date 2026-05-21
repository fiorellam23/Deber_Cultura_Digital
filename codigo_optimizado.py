import time
import numpy as np # Biblioteca para optimización

def criba_numpy(limite):
    primos = np.ones(limite + 1, dtype=bool)
    primos[0:2] = False
    # Optimización: Solo iterar hasta la raíz cuadrada
    for i in range(2, int(limite**0.5) + 1):
        if primos[i]:
            primos[i*i : limite+1 : i] = False
    return np.where(primos)[0]

inicio = time.time()
resultado = criba_numpy(100000)
fin = time.time()

print(f"Tiempo optimizado: {fin - inicio} segundos")