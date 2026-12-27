N = 55          # number of beads
b = 0.97        # distance between neighbouring beads

f = open("linear_N55.data", "w")

# header: tells LAMMPS how many things there are
f.write("Linear chain\n\n")
f.write("55 atoms\n")
f.write("54 bonds\n")
f.write("1 atom types\n")
f.write("1 bond types\n\n")

# simulation box
f.write("-200 200 xlo xhi\n")
f.write("-200 200 ylo yhi\n")
f.write("-200 200 zlo zhi\n\n")

# mass of bead type 1
f.write("Masses\n\n")
f.write("1 1.0\n\n")

# bead positions
f.write("Atoms\n\n")
for i in range(1, N+1):
    x = (i-1)*b - (N-1)*b/2
    f.write(f"{i} 1 1 {x} 0 0\n")

# which beads are connected
f.write("\nBonds\n\n")
for i in range(1, N):
    f.write(f"{i} 1 {i} {i+1}\n")

f.close()
print("Done")