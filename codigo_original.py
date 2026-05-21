import time

# Función básica para verificar si un número es primo
def es_primo(n):
    if n < 2:
        return False
    # Itera desde 2 hasta n-1 (Muy lento)
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

# Medición de tiempo
inicio = time.time()

# Generar la lista de primos hasta 100,000
primos = []
for n in range(1, 100001):
    if es_primo(n):
        primos.append(n)

fin = time.time()

print(f"--- RESULTADOS CÓDIGO ORIGINAL ---")
print(f"Cantidad de primos encontrados: {len(primos)}")
print(f"Tiempo de ejecución: {fin - inicio:.4f} segundos")