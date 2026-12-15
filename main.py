import sys
import matplotlib
matplotlib.use("Agg")
from livraison import arbres, chemins, creneaux, monnaie, sac_a_dos, tournee
from livraison.carte import carte_tournee
from livraison.journee import DEPOT, creer_journee

CAPACITE = 180


def heure(minutes):
    return f"{minutes // 60:02d}h{minutes % 60:02d}"


def main(graine=0):
    ville, colis, camions = creer_journee(graine)

    print("1. Quai de chargement")
    choix = creneaux.fin_plus_tot(camions)
    print(f"   {len(camions)} demandes, {len(choix)} camions acceptes")
    for i in choix:
        print(f"   camion {i + 1} : {heure(camions[i][0])} - {heure(camions[i][1])}")

    print("2. Choix des colis")
    objets = [(c["prix"], c["poids"]) for c in colis]
    for nom, methode in [("plus grande valeur", sac_a_dos.glouton_valeur),
                         ("meilleur rapport", sac_a_dos.glouton_rapport),
                         ("2-approximation", sac_a_dos.deux_approximation),
                         ("optimal", sac_a_dos.programmation_dynamique)]:
        c = methode(objets, CAPACITE)
        print(f"   {nom} : {sac_a_dos.valeur_totale(objets, c)} DH, {sac_a_dos.poids_total(objets, c)} kg, {len(c)} colis")
    charges = [colis[i] for i in sac_a_dos.programmation_dynamique(objets, CAPACITE)]

    print("3. Chemins dans la ville")
    points = [DEPOT] + [c["adresse"] for c in charges]
    D = chemins.matrice(ville.voisins, points)
    loin = max(range(len(points)), key=lambda i: D[0][i])
    but = points[loin]
    for nom, (chemin, visites) in [("largeur", chemins.largeur(ville.voisins, DEPOT, but)),
                                   ("Dijkstra", chemins.dijkstra(ville.voisins, DEPOT, but)),
                                   ("A*", chemins.a_etoile(ville.voisins, DEPOT, but, chemins.manhattan))]:
        print(f"   {nom} : {chemins.cout(ville.voisins, chemin)} min, {visites} carrefours visites")

    print("4. Ordre de la tournee")
    print(f"   borne inferieure (arbre couvrant) : {arbres.borne_inferieure(D)} min")
    glouton = tournee.plus_proche_voisin(D)
    tours = {"plus proche voisin": glouton,
             "descente 2-opt": tournee.descente(D, glouton),
             "GRASP": tournee.grasp(D, graine, 1000000),
             "recuit simule": tournee.recuit(D, graine, 1000000),
             "tabou": tournee.tabou(D, graine, 1000000)}
    for nom, tour in tours.items():
        print(f"   {nom} : {tournee.longueur(D, tour)} min")
    tour = min(tours.values(), key=lambda t: tournee.longueur(D, t))

    print("5. Livraison et rendu de monnaie")
    for etape, i in enumerate(tour[1:], 1):
        c = charges[i - 1]
        billet = (c["prix"] // 100 + 1) * 100
        print(f"   {etape}. colis {c['id']} : {c['prix']} DH, paye {billet}, rendre {monnaie.glouton(billet - c['prix'])}")

    trajets = []
    for a, b in zip(tour, tour[1:] + [0]):
        trajets.append(chemins.a_etoile(ville.voisins, points[a], points[b], chemins.manhattan)[0])
    titre = f"Tournée : {len(charges)} colis, {tournee.longueur(D, tour)} minutes"
    fig = carte_tournee(ville, DEPOT, [points[i] for i in tour[1:]], trajets, titre)
    fig.savefig("IMG/tournee.png", dpi=150)
    print("Carte enregistree dans IMG/tournee.png")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
