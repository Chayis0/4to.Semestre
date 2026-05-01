x1, y1 = 0, 0
x2, y2 = 2, 4

x = 0
i = 0

while i < 5:
    y = y1 + (y2 - y1)*(x - x1)/(x2 - x1)
    print("x:", x, "y:", y)
    x += 1
    i += 1