import random
import unittest
from livraison import arbres, chemins, creneaux, monnaie, sac_a_dos, tournee
from livraison.ville import Ville

VALEURS = [100, 20, 80, 120, 50, 40, 25, 110, 60, 70, 100, 20]
POIDS = [9, 2, 5, 10, 4, 4, 3, 11, 6, 6, 8, 3]
OBJETS = list(zip(VALEURS, POIDS))

RUES = [("A", "B", 6), ("A", "D", 3), ("B", "C", 3), ("B", "E", 1), ("C", "F", 1), ("D", "E", 1),
        ("D", "G", 9), ("E", "F", 7), ("E", "H", 4), ("F", "I", 7), ("G", "H", 2), ("H", "I", 5)]


def matrice_hasard(n, graine):
    hasard = random.Random(graine)
    points = [(hasard.randint(0, 50), hasard.randint(0, 50)) for _ in range(n)]
    return [[chemins.manhattan(p, q) for q in points] for p in points]


class TestSacADos(unittest.TestCase):
    def test_exemple_du_cours(self):
        self.assertEqual(sac_a_dos.valeur_totale(OBJETS, sac_a_dos.glouton_valeur(OBJETS, 12)), 140)
        self.assertEqual(sac_a_dos.valeur_totale(OBJETS, sac_a_dos.glouton_rapport(OBJETS, 12)), 150)
        self.assertEqual(sac_a_dos.valeur_totale(OBJETS, sac_a_dos.force_brute(OBJETS, 12)), 155)
        self.assertEqual(sac_a_dos.valeur_totale(OBJETS, sac_a_dos.programmation_dynamique(OBJETS, 12)), 155)

    def test_pire_cas_du_rapport(self):
        objets = [(100, 100), (2, 1)]
        self.assertEqual(sac_a_dos.glouton_rapport(objets, 100), [1])
        self.assertEqual(sac_a_dos.deux_approximation(objets, 100), [0])

    def test_garantie_deux_approximation(self):
        hasard = random.Random(1)
        for _ in range(200):
            W = hasard.randint(10, 40)
            objets = [(hasard.randint(1, 50), hasard.randint(1, W)) for _ in range(9)]
            choix = sac_a_dos.deux_approximation(objets, W)
            optimum = sac_a_dos.programmation_dynamique(objets, W)
            self.assertLessEqual(sac_a_dos.poids_total(objets, optimum), W)
            self.assertLessEqual(sac_a_dos.poids_total(objets, choix), W)
            self.assertEqual(sac_a_dos.valeur_totale(objets, optimum), sac_a_dos.valeur_totale(objets, sac_a_dos.force_brute(objets, W)))
            self.assertGreaterEqual(2 * sac_a_dos.valeur_totale(objets, choix), sac_a_dos.valeur_totale(objets, optimum))


class TestChemins(unittest.TestCase):
    def test_graphe_du_cours(self):
        voisins = {}
        for a, b, t in RUES:
            voisins.setdefault(a, {})[b] = t
            voisins.setdefault(b, {})[a] = t
        chemin, _ = chemins.dijkstra(voisins, "A", "I")
        self.assertEqual("".join(chemin), "ADEHI")
        self.assertEqual(chemins.cout(voisins, chemin), 13)

    def test_a_etoile_egal_dijkstra(self):
        for graine in range(20):
            ville = Ville(12, 15, graine)
            hasard = random.Random(graine)
            a, b = hasard.sample(list(ville.voisins), 2)
            c1, v1 = chemins.dijkstra(ville.voisins, a, b)
            c2, v2 = chemins.a_etoile(ville.voisins, a, b, chemins.manhattan)
            self.assertEqual(chemins.cout(ville.voisins, c1), chemins.cout(ville.voisins, c2))
            self.assertEqual(chemins.cout(ville.voisins, c1), chemins.distances_depuis(ville.voisins, a)[b])


class TestCreneaux(unittest.TestCase):
    def test_contre_exemples(self):
        self.assertEqual(len(creneaux.debut_plus_tot([(0, 10), (1, 2), (3, 4)])), 1)
        self.assertEqual(len(creneaux.plus_courts([(0, 5), (4, 7), (6, 11)])), 1)
        cas = [(0, 3), (3, 6), (6, 9), (9, 12), (2, 4), (2, 4), (2, 4), (5, 7), (8, 10), (8, 10), (8, 10)]
        self.assertEqual(len(creneaux.moins_de_conflits(cas)), 3)
        self.assertEqual(len(creneaux.fin_plus_tot(cas)), 4)

    def test_fin_plus_tot_optimal(self):
        hasard = random.Random(2)
        for _ in range(100):
            cas = []
            for _ in range(9):
                d = hasard.randint(0, 30)
                cas.append((d, d + hasard.randint(1, 12)))
            self.assertEqual(len(creneaux.fin_plus_tot(cas)), len(creneaux.force_brute(cas)))


class TestMonnaie(unittest.TestCase):
    def test_dirhams(self):
        for montant in range(400):
            self.assertEqual(len(monnaie.glouton(montant)), len(monnaie.optimal(montant)))

    def test_glouton_non_optimal(self):
        self.assertEqual(monnaie.glouton(6, [4, 3, 1]), [4, 1, 1])
        self.assertEqual(monnaie.optimal(6, [4, 3, 1]), [3, 3])


class TestTournee(unittest.TestCase):
    def test_arbres(self):
        D = matrice_hasard(15, 3)
        aretes = [(D[i][j], i, j) for i in range(15) for j in range(i)]
        self.assertEqual(sum(a[0] for a in arbres.kruskal(15, aretes)), arbres.borne_inferieure(D))

    def test_methodes(self):
        for graine in range(3):
            D = matrice_hasard(8, graine)
            optimum = tournee.longueur(D, tournee.force_brute(D))
            self.assertLessEqual(arbres.borne_inferieure(D), optimum)
            for methode in (tournee.grasp, tournee.recuit, tournee.tabou):
                tour = methode(D, budget=20000)
                self.assertEqual(sorted(tour), list(range(8)))
                self.assertEqual(tournee.longueur(D, tour), optimum)


if __name__ == "__main__":
    unittest.main()
