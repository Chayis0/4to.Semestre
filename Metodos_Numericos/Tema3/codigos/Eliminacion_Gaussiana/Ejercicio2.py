import time

A = [[1.0, 2.0, 4.0],
     [3.0, 8.0, 10.0]]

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

y = round(A[1][2] / A[1][1], 3)
x = round((A[0][2] - A[0][1]*y) / A[0][0], 3)

error = round(abs(x + 2*y - 4) + abs(3*x + 8*y - 10), 3)

print("Solución: x =", x, "y =", y)
print("Error:", error)
print("Tiempo:", round(time.time() - inicio, 6))