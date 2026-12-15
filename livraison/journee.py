import random
from livraison.ville import Ville

HAUTEUR = 21
LARGEUR = 31
DEPOT = (10, 15)


def creer_journee(graine=0, nb_colis=40, nb_camions=14):
    hasard = random.Random(graine)
    ville = Ville(HAUTEUR, LARGEUR, graine)
    lieux = [p for p in ville.voisins if p != DEPOT]
    adresses = hasard.sample(lieux, nb_colis)
    colis = []
    for i in range(nb_colis):
        poids = hasard.randint(2, 30)
        prix = poids * hasard.randint(3, 12) + hasard.randint(5, 40)
        colis.append({"id": i + 1, "adresse": adresses[i], "poids": poids, "prix": prix})
    creneaux = []
    for _ in range(nb_camions):
        debut = 360 + 5 * hasard.randint(0, 40)
        creneaux.append((debut, debut + 5 * hasard.randint(3, 18)))
    return ville, colis, creneaux
