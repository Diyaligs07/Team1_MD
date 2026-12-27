import numpy as np
import matplotlib.pyplot as plt

N_list = [55, 109, 217]
rg2_list = []

for N in N_list:
    suffix = "_long" if N == 217 else ""                    # new
    data = np.loadtxt(f"prod_linear_N{N}{suffix}.dat")      # changed
    mean = data[:, 1].mean()
    rg2_list.append(mean)
    print("N =", N, " average Rg2 =", mean)
    
x = np.log(N_list)
y = np.log(rg2_list)

slope, intercept = np.polyfit(x, y, 1)   # best straight line
nu = slope / 2                           # because slope = 2*nu
print("slope =", slope)
print("nu =", nu)

plt.plot(x, y, "o", label="MD data")
plt.plot(x, slope*x + intercept, label=f"fit: slope = {slope:.3f}")
plt.xlabel("ln N")
plt.ylabel("ln <Rg^2>")
plt.title("Linear chain")
plt.legend()
plt.savefig("part1_loglog.png", dpi=200)
plt.show()