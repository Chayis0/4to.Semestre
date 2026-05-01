f = lambda x: x**3 - 1

a, b = 0, 2
i = 0

while i < 5:
    m = (a + b) / 2
    error = abs(b - a)
    
    print("Iteración", i, "m:", m, "error:", error)
    
    if f(a)*f(m) < 0:
        b = m
    else:
        a = m
    
    i += 1