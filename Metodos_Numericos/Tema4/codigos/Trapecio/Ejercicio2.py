import time

# ∫x dx de 0 a 4 → exacta = 8

f = lambda x: x

a, b = 0, 4
n = 2
h = round((b-a)/n, 3)

inicio = time.time()

i = 1
suma = 0

while i < n:
    suma += f(a + i*h)
    i += 1

resultado = round((h/2)*(f(a)+2*suma+f(b)), 3)

exacta = round((b**2/2 - a**2/2), 3)
error = round(abs(exacta-resultado), 3)

print(resultado, exacta, error, round(time.time()-inicio,6))