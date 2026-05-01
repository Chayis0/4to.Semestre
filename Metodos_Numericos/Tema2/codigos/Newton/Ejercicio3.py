f = lambda x: x - 5
df = lambda x: 1

x = 0
i = 0

while i < 5:
    x_new = x - f(x)/df(x)
    error = abs(x_new - x)
    
    print("Iteración", i, "x:", x_new, "error:", error)
    
    x = x_new
    i += 1