import time

# x = (5 - y)/2
# y = (4 - x)/2

x, y = 0.0, 0.0
inicio = time.time()

i = 0
while i < 5:
    x_new = round((5 - y)/2, 3)
    y_new = round((4 - x_new)/2, 3)

    error = round(abs(x_new - x) + abs(y_new - y), 3)

    print(i, "x:", x_new, "y:", y_new, "error:", error)

    x, y = x_new, y_new
    i += 1

print("Tiempo:", round(time.time() - inicio, 6))