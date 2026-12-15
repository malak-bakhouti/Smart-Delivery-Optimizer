import heapq
from collections import deque


def reconstruire(parent, arrivee):
    chemin = [arrivee]
    while parent[chemin[-1]] is not None:
        chemin.append(parent[chemin[-1]])
    return chemin[::-1]


def cout(voisins, chemin):
    return sum(voisins[a][b] for a, b in zip(chemin, chemin[1:]))


def largeur(voisins, depart, arrivee):
    parent = {depart: None}
    file = deque([depart])
    visites = 0
    while file:
        u = file.popleft()
        visites += 1
        if u == arrivee:
            return reconstruire(parent, u), visites
        for v in voisins[u]:
            if v not in parent:
                parent[v] = u
                file.append(v)
    return None, visites


def a_etoile(voisins, depart, arrivee, heuristique):
    distance = {depart: 0}
    parent = {depart: None}
    file = [(heuristique(depart, arrivee), depart)]
    finis = set()
    while file:
        _, u = heapq.heappop(file)
        if u in finis:
            continue
        finis.add(u)
        if u == arrivee:
            return reconstruire(parent, u), len(finis)
        for v, temps in voisins[u].items():
            d = distance[u] + temps
            if v not in finis and d < distance.get(v, float("inf")):
                distance[v] = d
                parent[v] = u
                heapq.heappush(file, (d + heuristique(v, arrivee), v))
    return None, len(finis)


def zero(u, v):
    return 0


def manhattan(u, v):
    return abs(u[0] - v[0]) + abs(u[1] - v[1])


def dijkstra(voisins, depart, arrivee):
    return a_etoile(voisins, depart, arrivee, zero)


def distances_depuis(voisins, depart):
    distance = {depart: 0}
    file = [(0, depart)]
    finis = set()
    while file:
        d, u = heapq.heappop(file)
        if u in finis:
            continue
        finis.add(u)
        for v, temps in voisins[u].items():
            if d + temps < distance.get(v, float("inf")):
                distance[v] = d + temps
                heapq.heappush(file, (d + temps, v))
    return distance


def matrice(voisins, points):
    lignes = []
    for p in points:
        distance = distances_depuis(voisins, p)
        lignes.append([distance[q] for q in points])
    return lignes
