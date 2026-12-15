def compatibles(a, b):
    return a[1] <= b[0] or b[1] <= a[0]


def choisir(creneaux, ordre):
    choix = []
    for i in ordre:
        if all(compatibles(creneaux[i], creneaux[j]) for j in choix):
            choix.append(i)
    return choix


def debut_plus_tot(creneaux):
    return choisir(creneaux, sorted(range(len(creneaux)), key=lambda i: creneaux[i][0]))


def plus_courts(creneaux):
    return choisir(creneaux, sorted(range(len(creneaux)), key=lambda i: creneaux[i][1] - creneaux[i][0]))


def moins_de_conflits(creneaux):
    conflits = [sum(not compatibles(a, b) for b in creneaux) for a in creneaux]
    return choisir(creneaux, sorted(range(len(creneaux)), key=lambda i: conflits[i]))


def fin_plus_tot(creneaux):
    choix = []
    libre = 0
    for i in sorted(range(len(creneaux)), key=lambda i: creneaux[i][1]):
        if creneaux[i][0] >= libre:
            choix.append(i)
            libre = creneaux[i][1]
    return choix


def force_brute(creneaux):
    meilleur = []
    for masque in range(2 ** len(creneaux)):
        choix = [i for i in range(len(creneaux)) if masque >> i & 1]
        if len(choix) > len(meilleur) and len(choisir(creneaux, choix)) == len(choix):
            meilleur = choix
    return meilleur
