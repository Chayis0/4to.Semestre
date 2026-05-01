import time

# ∫x dx de 0 a 4

f = lambda x: x

a, b = 0, 4
h = round((b-a)/2, 3)

inicio = time.time()

resultado = round((h/3)*(f(a)+4*f(a+h)+f(b)), 3)

exacta = round((b**2/2), 3)
error = round(abs(exacta-resultado), 3)

print(resultado, exacta, error, round(time.time()-inicio,6))