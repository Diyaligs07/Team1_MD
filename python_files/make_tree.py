import math

b = 0.97
edges = [(1,2), (1,3), (1,4), (2,5), (2,6), (3,7), (3,8), (4,9), (4,10)]
# direction (degrees) of each edge, named by its end vertex, so arms don't overlap
angle = {2:90, 3:210, 4:330, 5:150, 6:30, 7:270, 8:150, 9:30, 10:270}

for n in [6, 12, 24]:            # bonds per edge
    N = 9*n + 1
    pos = {1: (0, 0)}            # vertex 1 is at the centre
    bonds = []
    new_id = 11                  # ids 1-10 are the vertices

    for u, v in edges:
        a = math.radians(angle[v])
        previous = u
        for k in range(1, n+1):
            if k < n:            # a bead inside the edge
                bead = new_id
                new_id += 1
            else:                # last bead is the end vertex
                bead = v
            x = pos[u][0] + k*b*math.cos(a)
            y = pos[u][1] + k*b*math.sin(a)
            pos[bead] = (x, y)
            bonds.append((previous, bead))
            previous = bead

    f = open(f"tree_N{N}.data", "w")
    f.write("Branched tree\n\n")
    f.write(f"{N} atoms\n{len(bonds)} bonds\n1 atom types\n1 bond types\n\n")
    f.write("-200 200 xlo xhi\n-200 200 ylo yhi\n-200 200 zlo zhi\n\n")
    f.write("Masses\n\n1 1.0\n\nAtoms\n\n")
    for i in range(1, N+1):
        f.write(f"{i} 1 1 {pos[i][0]} {pos[i][1]} 0\n")
    f.write("\nBonds\n\n")
    for i, (p, q) in enumerate(bonds, 1):
        f.write(f"{i} 1 {p} {q}\n")
    f.close()
    print("Made tree with N =", N)