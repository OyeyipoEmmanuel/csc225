import numpy as np

print(np.sign(-4))
def bisection_method(f, a, b, tol):
    # Check if a and b bound a root
    if(np.sign(f(a)) == np.sign(f(b))):
        raise Exception("The scalers a and b do not bound the root")
    
    # Get the midpoint c
    c = (a + b) / 2

    if(np.abs(f(c)) < tol):
        # Stopping condition, return m as root
        return c
    elif(f(a) * f(c) < 0):
        # Make recursive call
        # set b = c

        return bisection_method(f, a, c, tol)
    elif(f(b) * f(c) < 0):
        # Make recursive call
        # set a = c

        return bisection_method(f, c, b, tol)
        
    
# Testing the functiion using f(x) = x**2 - 2

f = lambda x: x**2 - 2

r1 = bisection_method(f, 0, 2, 0.1)
print("r1=", r1)