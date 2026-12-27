import matplotlib.pyplot as plt

N = 55

step = []
rg2 = []
temp = []
bond = []

# read the production file
f = open(f"prod_linear_N{N}.dat")
for line in f:
    if line.startswith("#"):       # skip the heading line
        continue
    a = line.split()               # cut the line into 4 pieces
    step.append(float(a[0]))
    rg2.append(float(a[1]))
    temp.append(float(a[2]))
    bond.append(float(a[3]))
f.close()

# split into 5 equal blocks and average each one
size = len(rg2) // 5
blocks = []
for i in range(5):
    block = rg2[i*size : (i+1)*size]
    blocks.append(sum(block) / size)

mean = sum(blocks) / 5

# error bar = standard deviation of the block averages / sqrt(5)
total = 0
for m in blocks:
    total = total + (m - mean)**2
error = (total / 4)**0.5 / 5**0.5

print("Number of samples:", len(rg2))
print("Block averages:", blocks)
print("Average Rg2:", mean, "+/-", error)
print("Average temperature:", sum(temp) / len(temp))
print("Largest bond length:", max(bond))

# plot Rg2 against time (time = step x 0.01)
time = [s * 0.01 for s in step]
plt.plot(time, rg2, linewidth=0.5)
plt.axhline(mean, color="red")
plt.xlabel("Time (LJ units)")
plt.ylabel("Rg^2")
plt.title(f"Linear chain, N = {N}")
plt.savefig(f"rg2_linear_N{N}.png", dpi=200)
plt.show()