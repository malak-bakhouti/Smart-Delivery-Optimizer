import heapq


def kruskal(n, aretes):
    chef = list(range(n))

    def trouver(x):
        while chef[x] != x:
            chef[x] = chef[chef[x]]
            x = chef[x]
        return x

    arbre = []
    for poids, a, b in sorted(aretes):
        ra, rb = trouver(a), trouver(b)
        if ra != rb:
            chef[ra] = rb
            arbre.append((poids, a, b))
    return arbre


def prim(D):
    n = len(D)
    vus = {0}
    file = [(D[0][j], 0, j) for j in range(1, n)]
    heapq.heapify(file)
    arbre = []
    while len(vus) < n:
        poids, a, b = heapq.heappop(file)
        if b in vus:
            continue
        vus.add(b)
        arbre.append((poids, a, b))
        for j in range(n):
            if j not in vus:
                heapq.heappush(file, (D[b][j], b, j))
    return arbre


def borne_inferieure(D):
    return sum(poids for poids, a, b in prim(D))
