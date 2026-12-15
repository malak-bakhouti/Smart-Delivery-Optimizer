import random
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from livraison import arbres, chemins, creneaux, sac_a_dos, tournee
from livraison.journee import creer_journee
from livraison.ville import Ville


def moyenne(valeurs):
    return sum(valeurs) / len(valeurs)


def chronometrer(f, *args):
    debut = time.perf_counter()
    f(*args)
    return time.perf_counter() - debut


def style(ax):
    ax.grid(alpha=0.25)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)


def mesurer_creneaux():
    print("\nCreneaux : 100 journees de 14 camions")
    methodes = [creneaux.debut_plus_tot, creneaux.plus_courts, creneaux.moins_de_conflits, creneaux.fin_plus_tot]
    cas = [creer_journee(g)[2] for g in range(100)]
    optimum = [len(creneaux.force_brute(c)) for c in cas]
    for m in methodes:
        tailles = [len(m(c)) for c in cas]
        print(f"| {m.__name__} | {moyenne(tailles):.2f} | {sum(a == b for a, b in zip(tailles, optimum))} |")
    print(f"| optimum | {moyenne(optimum):.2f} | 100 |")


def mesurer_sac():
    print("\nSac a dos : 100 journees de 40 colis, W = 180")
    cas = [[(c["prix"], c["poids"]) for c in creer_journee(g)[1]] for g in range(100)]
    optimum = [sac_a_dos.valeur_totale(o, sac_a_dos.programmation_dynamique(o, 180)) for o in cas]
    for m in [sac_a_dos.glouton_valeur, sac_a_dos.glouton_rapport, sac_a_dos.deux_approximation]:
        rapports = [100 * sac_a_dos.valeur_totale(o, m(o, 180)) / opt for o, opt in zip(cas, optimum)]
        print(f"| {m.__name__} | {moyenne(rapports):.1f} % | {min(rapports):.1f} % |")


def mesurer_chemins():
    print("\nChemins : 200 trajets sur une ville de 60 x 60")
    ville = Ville(60, 60, 0)
    hasard = random.Random(0)
    trajets = [hasard.sample(list(ville.voisins), 2) for _ in range(200)]
    methodes = {"largeur": lambda a, b: chemins.largeur(ville.voisins, a, b),
                "Dijkstra": lambda a, b: chemins.dijkstra(ville.voisins, a, b),
                "A*": lambda a, b: chemins.a_etoile(ville.voisins, a, b, chemins.manhattan),
                "A* surestime (x4)": lambda a, b: chemins.a_etoile(ville.voisins, a, b, lambda u, v: 4 * chemins.manhattan(u, v))}
    for nom, m in methodes.items():
        res = [m(a, b) for a, b in trajets]
        print(f"| {nom} | {moyenne([chemins.cout(ville.voisins, c) for c, _ in res]):.1f} | {moyenne([v for _, v in res]):.0f} |")


def mesurer_tournee():
    print("\nTournee : 80 arrets, 5 graines, 5 millions de voisins")
    ville = Ville(21, 31, 0)
    points = random.Random(0).sample(list(ville.voisins), 80)
    D = chemins.matrice(ville.voisins, points)
    glouton = tournee.plus_proche_voisin(D)
    print("borne", arbres.borne_inferieure(D))
    print("glouton", tournee.longueur(D, glouton))
    print("descente", tournee.longueur(D, tournee.descente(D, glouton)))
    fig, ax = plt.subplots(figsize=(8, 4.5))
    couleurs = {"grasp": "#1baf7a", "recuit": "#2a78d6", "tabou": "#eb6834"}
    for m in [tournee.grasp, tournee.recuit, tournee.tabou]:
        resultats = []
        for graine in range(5):
            historique = []
            resultats.append(tournee.longueur(D, m(D, graine, historique=historique)))
            if graine == 0:
                record = float("inf")
                y = []
                for _, v in historique:
                    record = min(record, v)
                    y.append(record)
                ax.plot([h[0] / 1000000 for h in historique], y, color=couleurs[m.__name__], linewidth=1.8, label=m.__name__)
        print(f"| {m.__name__} | {moyenne(resultats):.1f} | {min(resultats)} |", resultats)
    ax.set_xlabel("voisins testés (millions)")
    ax.set_ylabel("meilleure durée trouvée (min)")
    ax.set_title("Tournée de 80 arrêts")
    style(ax)
    fig.tight_layout()
    fig.savefig("IMG/convergence.png", dpi=150)


def mesurer_complexite():
    print("\nForce brute contre heuristique")
    ville = Ville(21, 31, 0)
    hasard = random.Random(0)
    tailles = list(range(4, 11))
    brute, voisin = [], []
    for n in tailles:
        points = hasard.sample(list(ville.voisins), n)
        D = chemins.matrice(ville.voisins, points)
        brute.append(chronometrer(tournee.force_brute, D))
        voisin.append(min(chronometrer(tournee.plus_proche_voisin, D) for _ in range(20)))
        print(f"| {n} | {brute[-1]:.5f} | {voisin[-1]:.6f} |")
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.semilogy(tailles, brute, color="#eb6834", marker="o", label="force brute : O(n!)")
    ax.semilogy(tailles, voisin, color="#2a78d6", marker="o", label="plus proche voisin : O(n² log n)")
    ax.set_xlabel("nombre d'arrêts")
    ax.set_ylabel("temps (secondes, échelle log)")
    ax.set_title("Pourquoi la force brute est impossible")
    style(ax)
    fig.tight_layout()
    fig.savefig("IMG/complexite.png", dpi=150)


if __name__ == "__main__":
    mesurer_creneaux()
    mesurer_sac()
    mesurer_chemins()
    mesurer_tournee()
    mesurer_complexite()
