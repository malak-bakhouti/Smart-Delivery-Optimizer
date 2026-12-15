# Smart Delivery Optimizer

Organiser la journée d'un livreur avec les algorithmes du cours : quels camions recevoir, quels colis charger, quel chemin prendre, dans quel ordre livrer et quelle monnaie rendre.

- **Module :** Problèmes complexes et recherche heuristique
- **Professeur :** Michel SYSKA
- **Formation :** Master MIAGE IA2, Université Côte d'Azur (EMSI Rabat), 2026-2027
- **Auteure :** Malak Bakhouti

![Tournée optimisée](IMG/tournee.png)

Le carré orange est le dépôt. Les numéros donnent l'ordre de livraison. Les traits gris épais sont les avenues rapides.

## Les étapes et les notions du cours

| Étape de la journée | Problème | Notions utilisées | Fichier |
|---|---|---|---|
| 1. Quai de chargement | accepter le plus de camions possible | ordonnancement d'intervalles, 4 gloutons dont un optimal | `creneaux.py` |
| 2. Choix des colis | gagner le plus sans dépasser le poids | sac à dos, gloutons, 2-approximation, force brute | `sac_a_dos.py` |
| 3. Chemins en ville | aller d'un point à un autre au plus vite | parcours en largeur, Dijkstra, A*, file de priorité | `chemins.py` |
| 4. Ordre de la tournée | voyageur de commerce (TSP) | glouton, recherche locale, GRASP, recuit simulé, tabou | `tournee.py` |
| 4. Qualité de la tournée | borne inférieure | arbre couvrant minimum, Prim et Kruskal | `arbres.py` |
| 5. Paiement | rendre le moins de pièces possible | rendu de monnaie | `monnaie.py` |
| Toutes | temps de calcul | complexité, notation O, problèmes NP-complets | `mesures.py` |

Le dossier [`one_pizza`](one_pizza) contient en plus l'exercice One Pizza du cours (Google Hash Code 2022), résolu avec un glouton, un recuit simulé et une recherche tabou.

La recherche arborescente pour les jeux (MiniMax, AlphaBeta, MCTS) et les algorithmes bio-inspirés, cités dans le cours, ne sont pas utilisés ici. City Plan n'est pas traité non plus.

## Installation

Python 3.10 ou plus.

```bash
pip install -r requirements.txt
streamlit run app.py
```

Sans l'interface :

```bash
python3 main.py
python3 mesures.py
python3 -m unittest tests.test_cours
```

`main.py` accepte un numéro de journée, par exemple `python3 main.py 7`.

## Résultats

La ville, les colis et les camions sont générés au hasard avec une graine fixe. Les données sont donc fictives, mais les résultats peuvent être reproduits.

### 1. Quai de chargement

Moyenne sur 100 journées de 14 camions.

| Règle du glouton | Camions acceptés | Journées où c'est optimal |
|---|---|---|
| Début le plus tôt | 3,63 | 52 / 100 |
| Plus courts d'abord | 4,12 | 90 / 100 |
| Moins de conflits | 4,18 | 96 / 100 |
| **Fin la plus tôt** | **4,22** | **100 / 100** |

Le résultat confirme la preuve du cours : choisir la fin la plus tôt est optimal, en O(n log n).

### 2. Choix des colis

Valeur obtenue par rapport à l'optimum, sur 100 journées de 40 colis et une capacité de 180 kg.

| Méthode | Moyenne | Pire cas mesuré |
|---|---|---|
| Plus grande valeur | 88,6 % | 75,7 % |
| Meilleur rapport prix/poids | 99,3 % | 97,3 % |
| 2-approximation | 99,3 % | 97,3 % |

Sur ces journées, la 2-approximation donne la même chose que le rapport prix/poids. Son intérêt est sa garantie : elle vaut toujours au moins la moitié de l'optimum, alors que les deux autres peuvent être aussi mauvaises que l'on veut.

L'optimum est calculé par programmation dynamique en O(nW), ajoutée pour pouvoir mesurer l'écart.

### 3. Chemins en ville

Moyenne sur 200 trajets dans une ville de 60 x 60 carrefours.

| Algorithme | Durée du trajet | Carrefours visités |
|---|---|---|
| Parcours en largeur | 127,4 min | 1873 |
| Dijkstra | 60,1 min | 1872 |
| **A\*** (distance de Manhattan) | **60,1 min** | **567** |
| A* avec une heuristique qui surestime (x4) | 91,5 min | 51 |

- Le parcours en largeur compte les rues et ignore leur durée, donc ses trajets sont plus longs.
- A* trouve les mêmes durées que Dijkstra en visitant environ 3 fois moins de carrefours. Chaque rue prend au moins 1 minute, donc la distance de Manhattan ne surestime jamais : l'heuristique est admissible.
- Si l'heuristique surestime, A* est très rapide mais le trajet n'est plus le meilleur.

### 4. Ordre de la tournée

80 arrêts, 5 graines, environ 5 millions de voisins testés par méthode. Le voisinage est le 2-opt : on inverse un morceau de la tournée.

| Méthode | Durée moyenne | Meilleure |
|---|---|---|
| Plus proche voisin (glouton) | 649 min | 649 min |
| Descente 2-opt | 572 min | 572 min |
| Recherche tabou | 567,0 min | 567 min |
| GRASP | 565,8 min | 565 min |
| **Recuit simulé** | **559,6 min** | **558 min** |

La borne inférieure donnée par l'arbre couvrant minimum est de 454 min. Aucune tournée ne peut être plus courte, mais l'optimum est sûrement au-dessus de cette borne. On sait donc que le recuit est au plus à 23 % de l'optimum.

![Convergence](IMG/convergence.png)

### Pourquoi utiliser des heuristiques

![Complexité](IMG/complexite.png)

Pour 10 arrêts, la force brute teste 9! = 362 880 tournées en 0,3 seconde environ. Pour 20 arrêts, il y en aurait 19!, soit environ 10¹⁷ : des milliers d'années au même rythme.

## Tests

Les 11 tests reprennent les exemples chiffrés du cours (sac à dos à 12 objets, graphe de Dijkstra de A à I) et vérifient sur des cas aléatoires :

- la garantie de la 2-approximation ;
- l'optimalité du glouton « fin la plus tôt » ;
- l'égalité entre A* et Dijkstra ;
- l'égalité entre Prim et Kruskal ;
- l'optimalité du rendu de monnaie en dirhams jusqu'à 399 DH.

## Limites et améliorations

- Le choix des colis et l'ordre de la tournée sont résolus séparément. Les résoudre ensemble serait plus réaliste, mais plus difficile.
- Il y a une seule camionnette et pas d'horaires de livraison.
- La ville est fictive. On pourrait utiliser une vraie carte de Rabat avec OpenStreetMap.
