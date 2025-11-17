import numpy as np

def _cubic_spline_coeffs_flat(x, y):
    """
    Internal helper: returns the cubic‐spline coefficient arrays
    a, b, c, d for the intervals [x[i], x[i+1]] with
    S'(x[0]) = S'(x[-1]) = 0  (flat / clamped endpoints).
    """
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    n  = len(x)                    # number of data points
    h  = np.diff(x)                # interval widths

    # ────────────────── assemble the RHS vector α ──────────────────
    alpha = np.zeros(n)
    alpha[0]   = 3*((y[1]-y[0])/h[0]          - 0.0)          # f′(x0)=0
    alpha[-1]  = 3*(0.0                       - (y[-1]-y[-2])/h[-1])
    for i in range(1, n-1):
        alpha[i] = 3/h[i]  *(y[i+1]-y[i])  - 3/h[i-1]*(y[i]-y[i-1])

    # ────────────────── solve the tridiagonal system ──────────────────
    l  = np.zeros(n)
    mu = np.zeros(n)
    z  = np.zeros(n)

    l[0] = 2*h[0]
    mu[0] = 0.5
    z[0] = alpha[0]/l[0]

    for i in range(1, n-1):
        l[i] = 2*(x[i+1]-x[i-1]) - h[i-1]*mu[i-1]
        mu[i] = h[i]/l[i]
        z[i]  = (alpha[i] - h[i-1]*z[i-1]) / l[i]

    l[-1] = h[-1]*(2 - mu[-2])
    z[-1] = (alpha[-1] - h[-1]*z[-2]) / l[-1]

    c = np.zeros(n)
    b = np.zeros(n-1)
    d = np.zeros(n-1)

    c[-1] = z[-1]
    for j in range(n-2, -1, -1):
        c[j] = z[j] - mu[j]*c[j+1]
        b[j] = (y[j+1]-y[j])/h[j] - h[j]*(c[j+1] + 2*c[j]) / 3
        d[j] = (c[j+1]-c[j]) / (3*h[j])

    a = y[:-1]
    return a, b, c[:-1], d          # c has one extra element

def my_cubic_spline_flat(x, y, X):
    """
    Piecewise-cubic spline interpolation with zero-slope (‘flat’) end-conditions.
    Parameters
    ----------
    x, y : 1-D arrays of experimental data (monotone x, same length).
    X    : 1-D array of query points (monotone, unique).
    Returns
    -------
    Y    : 1-D array, spline values at X (same shape as X).
    """
    a, b, c, d = _cubic_spline_coeffs_flat(x, y)

    # Search which interval each query point falls into
    idx = np.searchsorted(x, X, side='right') - 1
    idx = np.clip(idx, 0, len(a)-1)

    dx  = X - x[idx]
    Y   = a[idx] + b[idx]*dx + c[idx]*dx**2 + d[idx]*dx**3
    return Y

x = np.array([0. , 0.2, 0.4, 0.6, 0.8, 1. , 1.2, 1.4, 1.6, 1.8,
              2. , 2.2, 2.4, 2.6, 2.8])
y = np.array([10.   , 11.216, 11.728, 11.632, 11.024, 10.   ,  8.656,
              7.088 ,  5.392,  3.664,  2.   ,  0.496, -0.752, -1.648,
             -2.096])

# Interpolating exactly at the tabulated x–points:
Y = my_cubic_spline_flat(x, y, x)
print(np.allclose(Y, y))   # → True   (exact reproduction)