import time

A = [[1.0, 2.0, 5.0],
     [3.0, 4.0, 11.0]]

inicio = time.time()
i = 0

while i < 2:
    pivote = A[i][i]

    j = 0
    while j < 3:
        A[i][j] = round(A[i][j] / pivote, 3)
        j += 1

    k = 0
    while k < 2:
        if k != i:
            factor = A[k][i]
            j = 0
            while j < 3:
                A[k][j] = round(A[k][j] - factor * A[i][j], 3)
                j += 1
        k += 1

    error = round(abs(A[0][0]-1) + abs(A[1][1]-1), 3)
    print("Paso", i, A, "error:", error)

    i += 1

print("Tiempo:", round(time.time() - inicio, 6))