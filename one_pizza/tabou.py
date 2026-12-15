import random
import sys
from pizza import lire_clients, ecrire_pizza, calculer_conflits, construire_pizza
from glouton import glouton

VOISINS = 300
DUREE = 10
ITERATIONS = 66667


def tabou(conflits, depart, graine=0, iterations=ITERATIONS, historique=None):
    hasard = random.Random(graine)
    C = len(conflits)
    choisis = depart
    score = choisis.bit_count()
    meilleur = choisis
    meilleur_score = score
    interdit = [0] * C
    palier = max(1, iterations // 1000)

    for k in range(iterations):
        if historique is not None and k % palier == 0:
            historique.append((k, score, meilleur_score))

        choix = -1
        choix_delta = -C
        for _ in range(VOISINS):
            i = int(hasard.random() * C)
            if choisis >> i & 1:
                continue
            delta = 1 - (choisis & conflits[i]).bit_count()
            if interdit[i] > k and score + delta <= meilleur_score:
                continue
            if delta > choix_delta:
                choix = i
                choix_delta = delta
                if delta == 1:
                    break
        if choix == -1:
            continue

        exclus = choisis & conflits[choix]
        choisis = (choisis ^ exclus) | (1 << choix)
        score += choix_delta
        while exclus:
            bit = exclus & -exclus
            interdit[bit.bit_length() - 1] = k + DUREE
            exclus ^= bit
        if score > meilleur_score:
            meilleur = choisis
            meilleur_score = score
    return meilleur


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit("usage : python3 tabou.py data/fichier.in solutions/fichier.out [graine]")
    graine = int(sys.argv[3]) if len(sys.argv) == 4 else 0
    clients = lire_clients(sys.argv[1])
    conflits = calculer_conflits(clients)
    choisis = tabou(conflits, glouton(conflits), graine)
    ecrire_pizza(sys.argv[2], construire_pizza(clients, choisis))
