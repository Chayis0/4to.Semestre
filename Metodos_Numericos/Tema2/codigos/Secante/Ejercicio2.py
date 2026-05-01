f = lambda x: x**3 - 2

x0, x1 = 1, 2
i = 0

while i < 5:
    x2 = x1 - f(x1)*(x1 - x0)/(f(x1) - f(x0))
    error = abs(x2 - x1)
    
    print("Iteración", i, "x:", x2, "error:", error)
    
    x0, x1 = x1, x2
    i += 1