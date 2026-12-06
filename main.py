import os
from function import *

DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "FICHIERS TEST-20261201")

while True:
    choix = input("\nEntrer le numéro du tableau à tester (q=quitter) : ").strip()
    if choix == "q":
        break
    chemin = os.path.join(DOSSIER, f"table {choix}.txt")
    if not os.path.isfile(chemin):
        print("Fichier introuvable :", chemin)
        continue

    print("\nTableau", choix, " : ")
    taches = lire_fichier(chemin)
    afficher_tableau(taches)

    matrice = construire_graphe(taches)
    afficher_arcs(matrice)
    afficher_matrice(matrice)

    afficher_entrees_sorties(matrice)
    rangs = calculer_rangs(matrice)
    sans_negatif = verifier_arcs_negatifs(matrice)

    if rangs is None or not sans_negatif:
        print("-> Ce n'est pas un graphe d'ordonnancement, veuillez choisir un autre tableau")
        continue

    print("-> C'est un graphe d'ordonnancement")
    afficher_rangs(rangs)
    tot = calendrier_plus_tot(matrice, rangs)
    tard = calendrier_plus_tard(matrice, rangs, tot)
    totale, libre = calculer_marges(matrice, tot, tard)
    afficher_calendriers(taches, rangs, tot, tard, totale, libre)
    afficher_chemins_critiques(chemins_critiques(matrice, tot, tard))

print("Fin du programme")
