import sys
from pizza import lire_clients, ecrire_pizza, calculer_conflits, construire_pizza


def glouton(conflits):
    ordre = sorted(range(len(conflits)), key=lambda i: conflits[i].bit_count())
    choisis = 0
    for i in ordre:
        if conflits[i] & choisis == 0:
            choisis |= 1 << i
    return choisis


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage : python3 glouton.py data/fichier.in solutions/fichier.out")
    clients = lire_clients(sys.argv[1])
    choisis = glouton(calculer_conflits(clients))
    ecrire_pizza(sys.argv[2], construire_pizza(clients, choisis))
