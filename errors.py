import numpy as np

for N in [55, 109, 217]:
    suffix = "_long" if N == 217 else ""                    # new
    data = np.loadtxt(f"prod_linear_N{N}{suffix}.dat")      # changed
    rg2 = data[1:, 1]
    size = len(rg2) // 5

    blocks = []
    for i in range(5):
        blocks.append(rg2[i*size : (i+1)*size].mean())

    error = np.std(blocks, ddof=1) / np.sqrt(5)
    print("N =", N)
    print("  blocks:", np.round(blocks, 2))
    print("  Rg2 =", np.mean(blocks), "+/-", error)