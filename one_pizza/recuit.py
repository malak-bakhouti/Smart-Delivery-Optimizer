import math
import random
import sys
from pizza import lire_clients, ecrire_pizza, calculer_conflits, construire_pizza
from glouton import glouton

T_DEBUT = 1.5
T_FIN = 0.1
ITERATIONS = 20000000


def recuit(conflits, depart, graine=0, iterations=ITERATIONS, historique=None):
    hasard = random.Random(graine)
    C = len(conflits)
    choisis = depart
    score = choisis.bit_count()
    meilleur = choisis
    meilleur_score = score
    T = T_DEBUT
    palier = max(1, iterations // 1000)
    alpha = (T_FIN / T_DEBUT) ** (palier / iterations)

    for k in range(iterations):
        if k % palier == 0:
            if k > 0:
                T *= alpha
            if historique is not None:
                historique.append((k, score, meilleur_score))

        i = int(hasard.random() * C)
        if choisis >> i & 1:
            continue
        exclus = choisis & conflits[i]
        delta = 1 - exclus.bit_count()
        if delta >= 0 or hasard.random() < math.exp(delta / T):
            choisis = (choisis ^ exclus) | (1 << i)
            score += delta
            if score > meilleur_score:
                meilleur = choisis
                meilleur_score = score
    return meilleur


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit("usage : python3 recuit.py data/fichier.in solutions/fichier.out [graine]")
    graine = int(sys.argv[3]) if len(sys.argv) == 4 else 0
    clients = lire_clients(sys.argv[1])
    conflits = calculer_conflits(clients)
    choisis = recuit(conflits, glouton(conflits), graine)
    ecrire_pizza(sys.argv[2], construire_pizza(clients, choisis))
