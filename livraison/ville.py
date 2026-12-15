import random


class Ville:
    def __init__(self, hauteur, largeur, graine=0, fermees=0.12):
        hasard = random.Random(graine)
        self.hauteur = hauteur
        self.largeur = largeur
        self.voisins = {(i, j): {} for i in range(hauteur) for j in range(largeur)}
        rues = []
        for i in range(hauteur):
            for j in range(largeur):
                if i + 1 < hauteur:
                    rues.append(((i, j), (i + 1, j)))
                if j + 1 < largeur:
                    rues.append(((i, j), (i, j + 1)))
        for a, b in rues:
            avenue = a[0] == b[0] and a[0] % 5 == 0 or a[1] == b[1] and a[1] % 5 == 0
            temps = 1 if avenue else hasard.randint(2, 5)
            self.voisins[a][b] = temps
            self.voisins[b][a] = temps
        hasard.shuffle(rues)
        for a, b in rues[:int(fermees * len(rues))]:
            temps = self.voisins[a].pop(b)
            self.voisins[b].pop(a)
            if not self.accessible(a, b):
                self.voisins[a][b] = temps
                self.voisins[b][a] = temps

    def accessible(self, depart, arrivee):
        vus = {depart}
        pile = [depart]
        while pile:
            u = pile.pop()
            if u == arrivee:
                return True
            for v in self.voisins[u]:
                if v not in vus:
                    vus.add(v)
                    pile.append(v)
        return False

    def rues(self):
        return [(a, b, t) for a in self.voisins for b, t in self.voisins[a].items() if a < b]
