import time

# x = (4 - y)
# y = (2 - x)/(-1)

x, y = 0.0, 0.0
inicio = time.time()

i = 0
while i < 5:
    x_new = round(4 - y, 3)
    y_new = round((2 - x_new)/(-1), 3)

    error = round(abs(x_new - x) + abs(y_new - y), 3)

    print(i, "x:", x_new, "y:", y_new, "error:", error)

    x, y = x_new, y_new
    i += 1

print("Tiempo:", round(time.time() - inicio, 6))