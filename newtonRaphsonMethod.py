import numpy as np

def newton_method(f, f_prime, initial_guess):
    tol = 0.000001
    a = f(initial_guess)
    b = f_prime(initial_guess)
    calc = (initial_guess) - (a/b)

    if(np.abs(calc - initial_guess) < tol):
        return initial_guess
    else:
        return newton_method(f, f_prime, calc)
    
# Testing
# Test case1
# f = lambda x: 5 - x**-1
# f_prime = lambda x: x**-2
# initial_guess = 1/4

# Test case 2
f = lambda x: x**3 - 2*x - 5
f_prime = lambda x: 3*x**2 - 2
initial_guess = 2.09

result = newton_method(f, f_prime, initial_guess)

print("result = ", result)

# from scipy.optimize import fsolve

# f = lambda x: 5 - x**-1
# print(fsolve(f, 1/4))
