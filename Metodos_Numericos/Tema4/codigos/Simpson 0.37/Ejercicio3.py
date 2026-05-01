import time

# ∫(2x+1) dx de 0 a 3

f = lambda x: 2*x + 1

a, b = 0, 3
h = round((b-a)/3, 3)

inicio = time.time()

resultado = round((3*h/8)*(f(a)+3*f(a+h)+3*f(a+2*h)+f(b)), 3)

exacta = round((b**2 + b), 3)
error = round(abs(exacta-resultado), 3)

print(resultado, exacta, error, round(time.time()-inicio,6))