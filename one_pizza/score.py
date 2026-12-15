import sys
from pizza import lire_clients, lire_pizza, calculer_score

if len(sys.argv) != 3:
    sys.exit("usage : python3 score.py data/fichier.in solutions/fichier.out")

clients = lire_clients(sys.argv[1])
pizza = lire_pizza(sys.argv[2])
ingredients = set()
for aime, deteste in clients:
    ingredients |= aime | deteste
if not pizza <= ingredients:
    sys.exit("solution invalide : ingredient inconnu")
print(calculer_score(clients, pizza))
