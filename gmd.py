import numpy as np
import matplotlib.pyplot as plt

def analyse(filename):
    data = np.loadtxt(filename)[1:]     # skip the first row
    rg2 = data[:, 1]
    size = len(rg2) // 5
    blocks = [rg2[i*size : (i+1)*size].mean() for i in range(5)]
    mean = np.mean(blocks)
    error = np.std(blocks, ddof=1) / np.sqrt(5)
    return mean, error, data

g_theory = 49/81

for k, N in enumerate([55, 109, 217]):
    suffix = "_long" if N == 217 else ""
    tree, tree_err, data = analyse(f"prod_tree_N{N}.dat")
    lin, lin_err, _ = analyse(f"prod_linear_N{N}{suffix}.dat")

    g = tree / lin
    g_err = g * np.sqrt((tree_err/tree)**2 + (lin_err/lin)**2)

    print("N =", N)
    print(f"  tree Rg2   = {tree:.2f} +/- {tree_err:.2f}")
    print(f"  linear Rg2 = {lin:.2f} +/- {lin_err:.2f}")
    print(f"  g_MD       = {g:.4f} +/- {g_err:.4f}")
    print(f"  g_MD - g   = {g - g_theory:.4f}")
    print(f"  average T  = {data[:, 2].mean():.3f}, largest bond = {data[:, 3].max():.3f}")

# Rg2 against time for the tree
N_list = [55, 109, 217]

plt.figure(figsize=(8, 9))

for k in range(3):
    N = N_list[k]
    data = np.loadtxt(f"prod_tree_N{N}.dat")
    time = data[:, 0] * 0.01          # step x timestep
    rg2 = data[:, 1]

    plt.subplot(3, 1, k+1)            # 3 rows, 1 column, panel number k+1
    plt.plot(time, rg2, linewidth=0.5)
    plt.axhline(rg2.mean(), color="red")
    plt.title(f"Tree, N = {N}")
    plt.xlabel("Time (LJ units)")
    plt.ylabel("Rg^2")

plt.tight_layout()                    # these three lines are NOT indented
plt.savefig("rg2_tree.png", dpi=200)
plt.show()