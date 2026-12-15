import sys
import matplotlib.pyplot as plt
from pizza import lire_clients, calculer_conflits
from glouton import glouton
from recuit import recuit
from tabou import tabou, VOISINS

if len(sys.argv) != 3:
    sys.exit("usage : python3 courbe.py data/fichier.in IMG/fichier.png")

conflits = calculer_conflits(lire_clients(sys.argv[1]))
depart = glouton(conflits)
h_recuit = []
h_tabou = []
recuit(conflits, depart, historique=h_recuit)
tabou(conflits, depart, historique=h_tabou)

plt.figure(figsize=(8, 4.5))
plt.plot([h[0] / 1000000 for h in h_recuit], [h[1] for h in h_recuit], color="#2a78d6", linewidth=1.5, label="recuit simulé")
plt.plot([h[0] * VOISINS / 1000000 for h in h_tabou], [h[1] for h in h_tabou], color="#eb6834", linewidth=1.5, label="recherche tabou")
plt.axhline(depart.bit_count(), color="#6b6b6b", linestyle="--", linewidth=1.5, label="glouton")
plt.xlabel("voisins testés (millions)")
plt.ylabel("clients satisfaits (score courant)")
plt.title(sys.argv[1].split("/")[-1])
plt.grid(alpha=0.25)
plt.legend(frameon=False, loc="lower right")
plt.gca().spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig(sys.argv[2], dpi=150)
