b = 0.97

for N in [109, 217]:
    f = open(f"linear_N{N}.data", "w")

    f.write("Linear chain\n\n")
    f.write(f"{N} atoms\n")
    f.write(f"{N-1} bonds\n")
    f.write("1 atom types\n")
    f.write("1 bond types\n\n")

    f.write("-200 200 xlo xhi\n")
    f.write("-200 200 ylo yhi\n")
    f.write("-200 200 zlo zhi\n\n")

    f.write("Masses\n\n")
    f.write("1 1.0\n\n")

    f.write("Atoms\n\n")
    for i in range(1, N+1):
        x = (i-1)*b - (N-1)*b/2
        f.write(f"{i} 1 1 {x} 0 0\n")

    f.write("\nBonds\n\n")
    for i in range(1, N):
        f.write(f"{i} 1 {i} {i+1}\n")

    f.close()
    print("Made file for N =", N)