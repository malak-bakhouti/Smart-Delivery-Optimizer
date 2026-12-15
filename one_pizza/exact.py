import sys
from pizza import lire_clients, calculer_score

if len(sys.argv) != 2:
    sys.exit("usage : python3 exact.py data/fichier.in")

clients = lire_clients(sys.argv[1])
ingredients = set()
for aime, deteste in clients:
    ingredients |= aime
ingredients = sorted(ingredients)
if len(ingredients) > 20:
    sys.exit("trop d'ingredients pour tout tester")

meilleur = 0
for masque in range(2 ** len(ingredients)):
    pizza = {ing for j, ing in enumerate(ingredients) if masque >> j & 1}
    meilleur = max(meilleur, calculer_score(clients, pizza))
print(meilleur)
