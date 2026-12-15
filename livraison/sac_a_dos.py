def valeur_totale(objets, choix):
    return sum(objets[i][0] for i in choix)


def poids_total(objets, choix):
    return sum(objets[i][1] for i in choix)


def remplir(objets, W, ordre):
    choix = []
    poids = 0
    laisse = None
    for i in ordre:
        if poids + objets[i][1] <= W:
            choix.append(i)
            poids += objets[i][1]
        elif laisse is None:
            laisse = i
    return choix, laisse


def glouton_valeur(objets, W):
    ordre = sorted(range(len(objets)), key=lambda i: -objets[i][0])
    return remplir(objets, W, ordre)[0]


def glouton_rapport(objets, W):
    ordre = sorted(range(len(objets)), key=lambda i: -objets[i][0] / objets[i][1])
    return remplir(objets, W, ordre)[0]


def deux_approximation(objets, W):
    ordre = sorted(range(len(objets)), key=lambda i: -objets[i][0] / objets[i][1])
    A, laisse = remplir(objets, W, ordre)
    if laisse is not None and objets[laisse][0] > valeur_totale(objets, A):
        return [laisse]
    return A


def force_brute(objets, W):
    meilleur = []
    for masque in range(2 ** len(objets)):
        choix = [i for i in range(len(objets)) if masque >> i & 1]
        if poids_total(objets, choix) <= W and valeur_totale(objets, choix) > valeur_totale(objets, meilleur):
            meilleur = choix
    return meilleur


def programmation_dynamique(objets, W):
    n = len(objets)
    T = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        v, w = objets[i - 1]
        for c in range(W + 1):
            T[i][c] = T[i - 1][c]
            if w <= c and T[i - 1][c - w] + v > T[i][c]:
                T[i][c] = T[i - 1][c - w] + v
    choix = []
    c = W
    for i in range(n, 0, -1):
        if T[i][c] != T[i - 1][c]:
            choix.append(i - 1)
            c -= objets[i - 1][1]
    return choix[::-1]
