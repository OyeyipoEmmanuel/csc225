def dooLittle(mat, n):
    lower = [[0.0] * n for _ in range(n)]
    upper = [[0.0] * n for _ in range(n)]

    for i in range(n):
        for k in range(i, n):
            total = sum(lower[i][j] * upper[j][k] for j in range(i))
            upper[i][k] = mat[i][k] - total

        for k in range(i, n):
            if i == k:
                lower[i][i] = 1.0
            else:
                total = sum(lower[k][j] * upper[j][i] for j in range(i))
                lower[k][i] = (mat[k][i] - total) / upper[i][i]

    return lower, upper

def forward_substitution(L, b):
    n = len(b)
    y = [0.0] * n
    for i in range(n):
        y[i] = b[i] - sum(L[i][j] * y[j] for j in range(i))
    return y

def backward_substitution(U, y):
    n = len(y)
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (y[i] - sum(U[i][j] * x[j] for j in range(i+1, n))) / U[i][i]
    return x

# Input matrix A and vector b
A = [
    [1, -1, 3, 2],
    [1,  5, -5, -2],
    [3, -5, 19, 3],
    [2, -2, 3, 21]
]

b = [15, -35, 94, 1]

# Perform LU Decomposition
L, U = dooLittle(A, len(A))

# Solve Ly = b
y = forward_substitution(L, b)

# Solve Ux = y
x = backward_substitution(U, y)

# Print result
print("\nSolution x:")
for i, val in enumerate(x):
    print(f"x{i+1} = {val:.4f}")
