x1, y1 = 1, 2
x2, y2 = 3, 6

x = 1
i = 0

while i < 4:
    y = y1 + (y2 - y1)*(x - x1)/(x2 - x1)
    print("x:", x, "y:", y)
    x += 0.5
    i += 1