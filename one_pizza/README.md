# One Pizza : glouton, recuit simulé et recherche tabou

Résolution du problème **One Pizza** (Google Hash Code 2022, Practice Round) avec trois méthodes : un algorithme glouton, un recuit simulé et une recherche tabou.

- **Module :** Problèmes complexes et recherche heuristique
- **Professeur :** Michel SYSKA
- **Formation :** Master MIAGE IA2, Université Côte d'Azur (EMSI Rabat), 2026-2027
- **Auteure :** Malak Bakhouti

## Le problème

Une pizzeria ne propose qu'une seule pizza. Il y a _C_ clients. Chacun donne _L_ ingrédients qu'il aime et _D_ ingrédients qu'il n'aime pas. Un client vient si tous les ingrédients qu'il aime sont sur la pizza et si aucun de ceux qu'il n'aime pas n'y est.

Il faut choisir les ingrédients qui satisfont le plus de clients.

## L'idée : un graphe de conflits

Deux clients sont **en conflit** si l'un aime un ingrédient que l'autre n'aime pas. On ne peut jamais les satisfaire tous les deux.

Choisir la pizza revient donc à choisir le plus grand groupe de clients sans aucun conflit entre eux. C'est le problème du **stable maximum** dans un graphe, qui est NP-difficile. La pizza est ensuite l'union des ingrédients aimés par les clients choisis.

Exemple avec `a_an_example.in` :

| Client | Aime | N'aime pas | En conflit avec |
|---|---|---|---|
| 1 | cheese, peppers | | personne |
| 2 | basil | pineapple | client 3 |
| 3 | mushrooms, tomatoes | basil | client 2 |

On garde les clients 1 et 3 : la pizza contient cheese, mushrooms, peppers, tomatoes et le score est 2.

## Algorithme 1 : glouton

1. Calculer le nombre de conflits de chaque client.
2. Trier les clients du moins de conflits au plus de conflits.
3. Parcourir la liste et garder un client s'il n'est en conflit avec aucun client déjà gardé.

Un choix n'est jamais remis en cause, donc l'algorithme est rapide mais peut rester loin de l'optimum.

## Algorithme 2 : recuit simulé

On part de la solution du glouton.

- **Voisinage :** on tire au hasard un client non choisi, on l'ajoute, et on retire tous les clients choisis qui sont en conflit avec lui. La nouvelle solution est toujours valide.
- **Variation du score :** `delta = 1 - nombre de clients retirés`.
- **Acceptation :** si `delta >= 0`, on accepte. Sinon, on accepte avec la probabilité `exp(delta / T)`.
- **Température :** décroissance géométrique de T = 1,5 à T = 0,1 sur 20 millions d'itérations.
- **Résultat :** on garde la meilleure solution rencontrée.

## Algorithme 3 : recherche tabou

On part aussi du glouton, avec le même voisinage que le recuit.

1. Tirer 300 clients au hasard et calculer `delta` pour ceux qui ne sont pas déjà choisis.
2. Prendre le meilleur voisin, même s'il fait baisser le score. Si un voisin avec `delta = 1` est trouvé, on le prend tout de suite.
3. Les clients retirés deviennent **tabous** : on ne peut pas les remettre pendant 10 itérations, ce qui évite de tourner en rond.
4. Exception : un client tabou est accepté s'il donne un score meilleur que le record.

Le recuit teste un seul voisin à chaque étape, alors que le tabou en compare plusieurs. Pour comparer équitablement, les deux testent au plus 20 millions de voisins.

## Représentation des conflits

Les conflits et les clients choisis sont stockés dans des entiers Python utilisés comme suites de bits. Trouver les clients à retirer se fait avec un seul `&`, ce qui permet de tester plus d'un million de voisins par seconde.

## Résultats

Le recuit et le tabou sont lancés avec 5 graines aléatoires (0 à 4).

| Instance | _C_ | Glouton | Recuit (moyenne) | Recuit (meilleur) | Tabou (moyenne) | Tabou (meilleur) |
|---|---|---|---|---|---|---|
| a_an_example | 3 | 2 | 2 | 2 (optimal) | 2 | 2 (optimal) |
| b_basic | 5 | 5 | 5 | 5 (optimal) | 5 | 5 (optimal) |
| c_coarse | 10 | 4 | 5 | 5 (optimal) | 5 | 5 (optimal) |
| d_difficult | 9368 | 1620 | 1759,8 | **1764** (+8,9 %) | 1720,8 | 1725 (+6,5 %) |
| e_elaborate | 4986 | 1921 | 2079,4 | **2081** (+8,3 %) | 2077,6 | 2079 (+8,2 %) |

Sur e, les deux méthodes sont presque à égalité. Sur d, le recuit est meilleur : son début à haute température lui permet de s'éloigner beaucoup plus de la solution de départ.

Pour a, b et c, l'optimum est vérifié par `exact.py`, qui teste toutes les pizzas possibles. Pour d et e, rien ne prouve que le score est optimal.

Le recuit et le tabou prennent environ 10 secondes par lancement sur d et e.

### Évolution du score

![Recuit et tabou sur d_difficult](IMG/d_difficult.png)

![Recuit et tabou sur e_elaborate](IMG/e_elaborate.png)

Pour le recuit, la température est élevée au début : le score descend sous celui du glouton car on accepte beaucoup de mauvais voisins. Quand la température baisse, le score remonte et dépasse le glouton. Avec cette température de départ, la solution du glouton est vite perdue : elle sert surtout de point de comparaison.

### Choix de la température du recuit

Avec 5 millions d'itérations et la graine 0 :

| T début | T fin | d_difficult | e_elaborate |
|---|---|---|---|
| 0,3 | 0,1 | 1639 | 2078 |
| 0,5 | 0,1 | 1667 | 2079 |
| 1,0 | 0,1 | 1734 | 2079 |
| 1,5 | 0,1 | 1749 | 2080 |
| 1,5 | 0,3 | 1747 | 2012 |

L'instance d a beaucoup de conflits (102 par client en moyenne, contre 7 pour e). Il lui faut une température de départ plus élevée pour sortir des optimums locaux.

### Choix des paramètres du tabou

Avec 20 millions de voisins testés au maximum et la graine 0 :

| Voisins | Durée tabou | d_difficult | e_elaborate |
|---|---|---|---|
| 100 | 10 | 1700 | 2077 |
| 300 | 10 | 1718 | 2079 |
| 300 | 100 | 1705 | 2078 |
| 300 | 1000 | 1626 | 2016 |
| 1000 | 10 | 1687 | 2074 |

Une durée tabou trop longue bloque trop de clients et le score s'améliore peu.

## Utilisation

Python 3.10 ou plus, sans bibliothèque externe (sauf `matplotlib` pour `courbe.py`).

```bash
python3 glouton.py data/d_difficult.in solutions/glouton/d_difficult.out
python3 recuit.py data/d_difficult.in solutions/recuit/d_difficult.out
python3 tabou.py data/d_difficult.in solutions/tabou/d_difficult.out
python3 score.py data/d_difficult.in solutions/recuit/d_difficult.out
python3 exact.py data/c_coarse.in
python3 courbe.py data/d_difficult.in IMG/d_difficult.png
```

La graine du recuit ou du tabou peut être ajoutée à la fin de la commande (0 par défaut). La solution du recuit fournie pour e_elaborate utilise la graine 2.

## Fichiers

| Fichier | Rôle |
|---|---|
| `pizza.py` | lecture, écriture, score et calcul des conflits |
| `glouton.py` | algorithme glouton |
| `recuit.py` | recuit simulé |
| `tabou.py` | recherche tabou |
| `score.py` | affiche le score d'une solution |
| `exact.py` | teste toutes les pizzas (petites instances) |
| `courbe.py` | trace l'évolution du score |
| `data/` | instances Google Hash Code 2022 |
| `solutions/` | solutions obtenues |

## Améliorations possibles

- Relancer le recuit depuis plusieurs graines et garder la meilleure solution.
- Remonter la température quand le score n'avance plus.
- Adapter la température de départ au nombre moyen de conflits de l'instance.

## Source

Énoncé et données : Google Hash Code 2022, Practice Round, « One Pizza ». Exercice proposé dans le cours de Michel SYSKA.
