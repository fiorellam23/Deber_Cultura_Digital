import time

def es_primo(n):
    if n < 2: return False
    for i in range(2, n): # Esto es lo lento: revisa todos los números
        if n % i == 0: return False
    return True

inicio = time.time()
# Busca primos hasta 100,000
primos = [n for n in range(1, 100001) if es_primo(n)]
fin = time.time()

print(f"Tiempo original: {fin - inicio} segundos")