import time

A = [[2.0, 1.0, 5.0],
     [4.0, -6.0, -2.0]]

inicio = time.time()

i = 0
while i < 1:
    factor = round(A[1][0] / A[0][0], 3)

    j = 0
    while j < 3:
        A[1][j] = round(A[1][j] - factor * A[0][j], 3)
        j += 1

    print("Paso", i, "matriz:", A)
    i += 1

# Sustitución
y = round(A[1][2] / A[1][1], 3)
x = round((A[0][2] - A[0][1]*y) / A[0][0], 3)

# Error
error = round(abs(2*x + y - 5) + abs(4*x - 6*y + 2), 3)

print("Solución: x =", x, "y =", y)
print("Error:", error)
print("Tiempo:", round(time.time() - inicio, 6))