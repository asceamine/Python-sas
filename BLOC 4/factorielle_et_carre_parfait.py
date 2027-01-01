
def factorielle(n):

    z = 1

    while n != 0:
        z = z * n
        n = n - 1

    return z




def est_carre_parfait(m):
    x = 0
    z = 0

    while z < m:
        x += 1
        z = x * x

    return z == m
