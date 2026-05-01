import time

# ∫(x^2) dx de 0 a 2 → exacta = 8/3 ≈ 2.667

f = lambda x: x**2

a, b = 0, 2
n = 2
h = round((b - a)/n, 3)

inicio = time.time()

i = 1
suma = 0

while i < n:
    suma += f(a + i*h)
    i += 1

resultado = round((h/2)*(f(a) + 2*suma + f(b)), 3)

# exacta
exacta = round((b**3/3 - a**3/3), 3)
error = round(abs(exacta - resultado), 3)

print("Resultado:", resultado)
print("Exacta:", exacta)
print("Error:", error)
print("Tiempo:", round(time.time()-inicio, 6))