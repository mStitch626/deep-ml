def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    c = []
    na,ma, nb,mb = len(a), len(a[0]), len(b), len(b[0])
    if ma != nb:
        return -1
    for i_a in range(na):
        crow = []
        for j_b in range(mb):
            cij = 0
            for i_b in range(nb):
                cij += b[i_b][j_b] * a[i_a][i_b]
            crow.append(cij)
        c.append(crow)
    return c