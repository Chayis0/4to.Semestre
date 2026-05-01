import time

# ∫x^2 dx de 0 a 3

f = lambda x: x**2

a, b = 0, 3
h = round((b-a)/3, 3)

inicio = time.time()

resultado = round((3*h/8)*(f(a)+3*f(a+h)+3*f(a+2*h)+f(b)), 3)

exacta = round((b**3/3), 3)
error = round(abs(exacta-resultado), 3)

print(resultado, exacta, error, round(time.time()-inicio,6))