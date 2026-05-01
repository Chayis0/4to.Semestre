x1, y1 = 2, 4
x2, y2 = 4, 8

x = 2
i = 0

while i < 5:
    y = y1 + (y2 - y1)*(x - x1)/(x2 - x1)
    print("x:", x, "y:", y)
    x += 2
    i += 1