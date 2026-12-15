DIRHAMS = [200, 100, 50, 20, 10, 5, 2, 1]


def glouton(montant, pieces=DIRHAMS):
    rendu = []
    for p in sorted(pieces, reverse=True):
        while montant >= p:
            rendu.append(p)
            montant -= p
    return rendu


def optimal(montant, pieces=DIRHAMS):
    T = [[]]
    for m in range(1, montant + 1):
        T.append(min((T[m - p] + [p] for p in pieces if p <= m), key=len))
    return T[montant]
