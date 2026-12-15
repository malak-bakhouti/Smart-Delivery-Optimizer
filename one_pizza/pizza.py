def lire_clients(chemin):
    with open(chemin) as f:
        lignes = f.read().splitlines()
    C = int(lignes[0])
    clients = []
    for i in range(C):
        aime = set(lignes[1 + 2 * i].split()[1:])
        deteste = set(lignes[2 + 2 * i].split()[1:])
        clients.append((aime, deteste))
    return clients


def lire_pizza(chemin):
    with open(chemin) as f:
        mots = f.read().split()
    N = int(mots[0])
    if N != len(mots) - 1 or N != len(set(mots[1:])):
        raise ValueError("solution invalide : " + chemin)
    return set(mots[1:])


def ecrire_pizza(chemin, pizza):
    with open(chemin, "w") as f:
        f.write(" ".join([str(len(pizza))] + sorted(pizza)) + "\n")


def calculer_score(clients, pizza):
    score = 0
    for aime, deteste in clients:
        if aime <= pizza and not (deteste & pizza):
            score += 1
    return score


def calculer_conflits(clients):
    aime_par = {}
    deteste_par = {}
    for i, (aime, deteste) in enumerate(clients):
        for ing in aime:
            aime_par[ing] = aime_par.get(ing, 0) | (1 << i)
        for ing in deteste:
            deteste_par[ing] = deteste_par.get(ing, 0) | (1 << i)

    conflits = []
    for aime, deteste in clients:
        masque = 0
        for ing in aime:
            masque |= deteste_par.get(ing, 0)
        for ing in deteste:
            masque |= aime_par.get(ing, 0)
        conflits.append(masque)
    return conflits


def construire_pizza(clients, choisis):
    pizza = set()
    for i, (aime, deteste) in enumerate(clients):
        if choisis >> i & 1:
            pizza |= aime
    return pizza
