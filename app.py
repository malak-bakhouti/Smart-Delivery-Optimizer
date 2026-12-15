import matplotlib.pyplot as plt
import streamlit as st
from livraison import arbres, chemins, creneaux, monnaie, sac_a_dos, tournee
from livraison.carte import BLEU, ORANGE, carte_tournee, preparer, tracer_chemin
from livraison.journee import DEPOT, creer_journee


def heure(minutes):
    return f"{minutes // 60:02d}h{minutes % 60:02d}"


st.set_page_config(page_title="Smart Delivery Optimizer", layout="wide")
st.title("Smart Delivery Optimizer")
st.write("La journée d'un livreur, optimisée avec les algorithmes du cours.")

graine = st.sidebar.number_input("Numéro de la journée", 0, 1000, 0)
capacite = st.sidebar.slider("Capacité de la camionnette (kg)", 50, 300, 180, 10)
ville, colis, camions = creer_journee(graine)
objets = [(c["prix"], c["poids"]) for c in colis]

quai, sac, trajet, tour_onglet, caisse = st.tabs(["1. Quai", "2. Colis", "3. Chemins", "4. Tournée", "5. Monnaie"])

with quai:
    REGLES = {"Fin la plus tôt (optimal)": creneaux.fin_plus_tot, "Début le plus tôt": creneaux.debut_plus_tot,
              "Plus courts": creneaux.plus_courts, "Moins de conflits": creneaux.moins_de_conflits}
    regle = st.selectbox("Règle du glouton", list(REGLES))
    choix = REGLES[regle](camions)
    st.metric("Camions acceptés", f"{len(choix)} / {len(camions)}")
    fig, ax = plt.subplots(figsize=(9, 4))
    for i, (debut, fin) in enumerate(camions):
        ax.barh(i + 1, fin - debut, left=debut, color=BLEU if i in choix else "#d0d0cb")
    ax.set_xticks(range(360, 661, 60), [heure(m) for m in range(360, 661, 60)])
    ax.set_ylabel("camion")
    ax.spines[["top", "right"]].set_visible(False)
    st.pyplot(fig)

with sac:
    METHODES = {"Optimal (programmation dynamique)": sac_a_dos.programmation_dynamique,
                "Plus grande valeur": sac_a_dos.glouton_valeur, "Meilleur rapport prix/poids": sac_a_dos.glouton_rapport,
                "2-approximation": sac_a_dos.deux_approximation}
    st.table([{"Méthode": nom, "Valeur (DH)": sac_a_dos.valeur_totale(objets, m(objets, capacite)),
               "Poids (kg)": sac_a_dos.poids_total(objets, m(objets, capacite))} for nom, m in METHODES.items()])
    nom = st.selectbox("Méthode utilisée pour charger la camionnette", list(METHODES))
    charges = [colis[i] for i in METHODES[nom](objets, capacite)]
    st.dataframe([{"Colis": c["id"], "Prix (DH)": c["prix"], "Poids (kg)": c["poids"]} for c in charges])

points = [DEPOT] + [c["adresse"] for c in charges]
D = chemins.matrice(ville.voisins, points)

with trajet:
    numero = st.selectbox("Aller du dépôt au colis", [c["id"] for c in charges])
    but = next(c["adresse"] for c in charges if c["id"] == numero)
    resultats = {"Parcours en largeur": chemins.largeur(ville.voisins, DEPOT, but),
                 "Dijkstra": chemins.dijkstra(ville.voisins, DEPOT, but),
                 "A*": chemins.a_etoile(ville.voisins, DEPOT, but, chemins.manhattan)}
    st.table([{"Algorithme": n, "Durée (min)": chemins.cout(ville.voisins, c), "Carrefours visités": v}
              for n, (c, v) in resultats.items()])
    fig, ax = preparer(ville, "Orange : largeur. Bleu : A*")
    tracer_chemin(ax, resultats["Parcours en largeur"][0], ORANGE)
    tracer_chemin(ax, resultats["A*"][0], BLEU)
    ax.scatter([DEPOT[1], but[1]], [DEPOT[0], but[0]], s=80, color="black", zorder=5)
    st.pyplot(fig)

with tour_onglet:
    glouton = tournee.plus_proche_voisin(D)
    ALGOS = {"Recuit simulé": lambda: tournee.recuit(D, graine, 300000), "Tabou": lambda: tournee.tabou(D, graine, 300000),
             "GRASP": lambda: tournee.grasp(D, graine, 300000), "Descente 2-opt": lambda: tournee.descente(D, glouton),
             "Plus proche voisin": lambda: glouton}
    algo = st.selectbox("Algorithme", list(ALGOS))
    tour = ALGOS[algo]()
    a, b, c = st.columns(3)
    a.metric("Durée de la tournée", f"{tournee.longueur(D, tour)} min")
    b.metric("Plus proche voisin", f"{tournee.longueur(D, glouton)} min")
    c.metric("Borne inférieure", f"{arbres.borne_inferieure(D)} min")
    trajets = [chemins.a_etoile(ville.voisins, points[i], points[j], chemins.manhattan)[0] for i, j in zip(tour, tour[1:] + [0])]
    st.pyplot(carte_tournee(ville, DEPOT, [points[i] for i in tour[1:]], trajets, algo))

with caisse:
    prix = st.number_input("Prix du colis (DH)", 1, 1000, 137)
    paye = st.number_input("Somme donnée par le client (DH)", 1, 2000, 200)
    if paye < prix:
        st.error("Le client n'a pas donné assez.")
    else:
        st.metric("À rendre", f"{paye - prix} DH")
        st.write("Pièces et billets :", " + ".join(str(p) for p in monnaie.glouton(paye - prix)) or "rien")
