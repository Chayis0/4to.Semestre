f = lambda x: x**2 - 4
df = lambda x: 2*x

x = 3
i = 0

while i < 5:
    x_new = x - f(x)/df(x)
    error = abs(x_new - x)
    
    print("Iteración", i, "x:", x_new, "error:", error)
    
    x = x_new
    i += 1