import matplotlib.pyplot as plt

BLEU = "#2a78d6"
ORANGE = "#eb6834"
GRIS = "#8a8a86"


def preparer(ville, titre):
    fig, ax = plt.subplots(figsize=(9, 6))
    for a, b, temps in ville.rues():
        epais = 2.4 if temps == 1 else 0.8
        ax.plot([a[1], b[1]], [a[0], b[0]], color="#d9d9d4", linewidth=epais, zorder=1)
    ax.set_title(titre)
    ax.set_aspect("equal")
    ax.invert_yaxis()
    ax.axis("off")
    return fig, ax


def tracer_chemin(ax, chemin, couleur=BLEU, label=None):
    ax.plot([p[1] for p in chemin], [p[0] for p in chemin], color=couleur, linewidth=2, zorder=2, label=label)


def carte_tournee(ville, depot, adresses, chemins, titre):
    fig, ax = preparer(ville, titre)
    for chemin in chemins:
        tracer_chemin(ax, chemin)
    for numero, p in enumerate(adresses, 1):
        ax.scatter(p[1], p[0], s=190, color="white", edgecolors=BLEU, linewidths=1.5, zorder=3)
        ax.text(p[1], p[0], str(numero), ha="center", va="center", fontsize=8, zorder=4)
    ax.scatter(depot[1], depot[0], s=230, marker="s", color=ORANGE, zorder=5)
    ax.text(depot[1], depot[0], "D", ha="center", va="center", color="white", fontsize=9, zorder=6)
    fig.tight_layout()
    return fig
