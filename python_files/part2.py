import numpy as np

V = 10
edges = [(1,2), (1,3), (1,4), (2,5), (2,6), (3,7), (3,8), (4,9), (4,10)]

# adjacency matrix: 1 if two vertices are joined, otherwise 0
A = np.zeros((V, V))
for i, j in edges:
    A[i-1, j-1] = 1      # Python counts from 0, so subtract 1
    A[j-1, i-1] = 1      # the matrix is symmetric

# degree = number of edges at each vertex = sum of each row
d = A.sum(axis=1)

# normalized Laplacian
L = np.zeros((V, V))
for i in range(V):
    for j in range(V):
        delta = 1 if i == j else 0
        L[i, j] = delta - A[i, j] / np.sqrt(d[i] * d[j])

print("Degrees:", d)
print("Adjacency matrix:")
print(A)
print("Normalized Laplacian:")
print(np.round(L, 3))

# eigenvalues of L (eigvalsh is for symmetric matrices)
lam = np.linalg.eigvalsh(L)
print("Eigenvalues:", np.round(lam, 4))

# Tr L+ = sum of 1/eigenvalue, skipping the zero eigenvalue
trace = 0
for x in lam:
    if x > 1e-8:          # computers give a tiny number instead of exact zero
        trace = trace + 1/x
print("Tr L+ =", trace)

E = len(edges)
loops = E - V + 1
print("Loops =", loops)

g = (3 / E**2) * (trace + loops/3 - 1/6)
print("g =", g)