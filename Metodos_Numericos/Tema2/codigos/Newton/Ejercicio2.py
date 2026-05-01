f = lambda x: x**3 - 2
df = lambda x: 3*x**2

x = 1
i = 0

while i < 5:
    x_new = x - f(x)/df(x)
    error = abs(x_new - x)
    
    print("Iteración", i, "x:", x_new, "error:", error)
    
    x = x_new
    i += 1