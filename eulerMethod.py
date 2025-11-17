# import numpy as np

# Algorithm
    # 1. Given - 
        # a. Initial condition: x0, y0
        # b. Step size: h
        # c. Number of steps: N

    # 2. Loop over n = 0, 1, .... N-1
        # Estimate slope k1, k2 at the start and end of the interval
        # a. Compare y(n+1) = yn + h * f(xn, yn)
        # b. Update xn+1 = xn + h

def eulerMethod(f, x, y, h, x_final):
    n = 0
    steps = int((x_final - x) / h)
    while(n <= steps - 1):
        n = n + 1
        print(f"{n}\t {x:.4f}\t {y:.4f}")
        k1 = f(x, y)
        k2 = f(x+h, y+h * k1)
        y = y + (h / 2) * (k1 + k2)
        x = x + h
    return y

# Testing
f= lambda x, y: x + y
x = 0
y = 1
h = 0.1
x_final = 0.5

result = eulerMethod(f, x, y, h, x_final)
print("result= ", result)

