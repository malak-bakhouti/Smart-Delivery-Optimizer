import math
import random
from itertools import permutations


def longueur(D, tour):
    return sum(D[tour[i - 1]][tour[i]] for i in range(len(tour)))


def force_brute(D):
    return min(([0] + list(p) for p in permutations(range(1, len(D)))), key=lambda t: longueur(D, t))


def plus_proche_voisin(D, hasard=None, k=1):
    tour = [0]
    reste = set(range(1, len(D)))
    while reste:
        proches = sorted(reste, key=lambda j: (D[tour[-1]][j], j))[:k]
        choix = proches[0] if hasard is None else hasard.choice(proches)
        tour.append(choix)
        reste.remove(choix)
    return tour


def gain_2opt(D, tour, i, j):
    a, b = tour[i - 1], tour[i]
    c, d = tour[j], tour[(j + 1) % len(tour)]
    return D[a][c] + D[b][d] - D[a][b] - D[c][d]


def inverser(tour, i, j):
    tour[i:j + 1] = reversed(tour[i:j + 1])


class Compteur:
    def __init__(self, budget):
        self.budget = budget
        self.tests = 0

    def fini(self):
        return self.tests >= self.budget


def descente(D, depart, compteur=None):
    compteur = compteur or Compteur(float("inf"))
    tour = depart[:]
    n = len(tour)
    ameliore = True
    while ameliore and not compteur.fini():
        ameliore = False
        meilleur = (0, 0, 0)
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                delta = gain_2opt(D, tour, i, j)
                if delta < meilleur[0]:
                    meilleur = (delta, i, j)
        compteur.tests += (n - 1) * (n - 2) // 2
        if meilleur[0] < 0:
            inverser(tour, meilleur[1], meilleur[2])
            ameliore = True
    return tour


def grasp(D, graine=0, budget=5000000, k=3, historique=None):
    hasard = random.Random(graine)
    compteur = Compteur(budget)
    meilleur = None
    while meilleur is None or not compteur.fini():
        tour = descente(D, plus_proche_voisin(D, hasard, k), compteur)
        if meilleur is None or longueur(D, tour) < longueur(D, meilleur):
            meilleur = tour
        if historique is not None:
            historique.append((compteur.tests, longueur(D, meilleur)))
    return meilleur


def recuit(D, graine=0, budget=5000000, T_debut=10, T_fin=0.3, historique=None):
    hasard = random.Random(graine)
    n = len(D)
    tour = plus_proche_voisin(D)
    if n < 4:
        return tour
    actuel = longueur(D, tour)
    meilleur, record = tour[:], actuel
    palier = max(1, budget // 1000)
    alpha = (T_fin / T_debut) ** (palier / budget)
    T = T_debut
    for k in range(budget):
        if k % palier == 0:
            if k > 0:
                T *= alpha
            if historique is not None:
                historique.append((k, actuel))
        i = 1 + int(hasard.random() * (n - 1))
        j = 1 + int(hasard.random() * (n - 1))
        if i == j:
            continue
        if i > j:
            i, j = j, i
        delta = gain_2opt(D, tour, i, j)
        if delta <= 0 or hasard.random() < math.exp(-delta / T):
            inverser(tour, i, j)
            actuel += delta
            if actuel < record:
                meilleur, record = tour[:], actuel
    return meilleur


def tabou(D, graine=0, budget=5000000, duree=10, historique=None):
    hasard = random.Random(graine)
    n = len(D)
    tour = plus_proche_voisin(D)
    if n < 4:
        return tour
    actuel = longueur(D, tour)
    meilleur, record = tour[:], actuel
    interdit = {}
    tests = 0
    k = 0
    while tests < budget:
        choix = None
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                delta = gain_2opt(D, tour, i, j)
                if choix is not None and delta > choix[0]:
                    continue
                a, b, c, d = tour[i - 1], tour[i], tour[j], tour[(j + 1) % n]
                bloque = interdit.get((min(a, c), max(a, c)), 0) > k or interdit.get((min(b, d), max(b, d)), 0) > k
                if bloque and actuel + delta >= record:
                    continue
                if choix is None or delta < choix[0]:
                    choix = (delta, i, j)
        tests += (n - 1) * (n - 2) // 2
        k += 1
        if choix is None:
            continue
        delta, i, j = choix
        a, b, c, d = tour[i - 1], tour[i], tour[j], tour[(j + 1) % n]
        fin = k + duree + hasard.randint(0, duree)
        interdit[(min(a, b), max(a, b))] = fin
        interdit[(min(c, d), max(c, d))] = fin
        inverser(tour, i, j)
        actuel += delta
        if actuel < record:
            meilleur, record = tour[:], actuel
        if historique is not None:
            historique.append((tests, actuel))
    return meilleur
