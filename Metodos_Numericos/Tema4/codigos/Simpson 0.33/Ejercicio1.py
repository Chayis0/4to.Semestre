import time

# ∫x^2 dx de 0 a 2

f = lambda x: x**2

a, b = 0, 2
n = 2
h = round((b-a)/n, 3)

inicio = time.time()

resultado = round((h/3)*(f(a) + 4*f(a+h) + f(b)), 3)

exacta = round((b**3/3), 3)
error = round(abs(exacta-resultado), 3)

print(resultado, exacta, error, round(time.time()-inicio,6))