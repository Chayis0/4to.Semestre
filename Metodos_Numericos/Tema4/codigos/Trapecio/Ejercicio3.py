import time

# ∫(2x+1) dx de 0 a 3

f = lambda x: 2*x + 1

a, b = 0, 3
n = 2
h = round((b-a)/n, 3)

inicio = time.time()

i = 1
suma = 0

while i < n:
    suma += f(a + i*h)
    i += 1

resultado = round((h/2)*(f(a)+2*suma+f(b)), 3)

exacta = round((x:=b, x**2 + x) - (0), 3)
error = round(abs(exacta-resultado), 3)

print(resultado, exacta, error, round(time.time()-inicio,6))