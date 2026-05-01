f = lambda x: x**3 - 1

a, b = 0, 2
i = 0

while i < 5:
    c = b - f(b)*(b - a)/(f(b) - f(a))
    error = abs(c - b)
    
    print("Iteración", i, "c:", c, "error:", error)
    
    if f(a)*f(c) < 0:
        b = c
    else:
        a = c
    
    i += 1