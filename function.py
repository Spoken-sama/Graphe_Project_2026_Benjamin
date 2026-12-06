def lire_fichier(chemin): # Fonction de lecture des fichier
    taches = {}
    with open(chemin) as fichier:
        for ligne in fichier:
            nombres = []
            for x in ligne.split():
                nombres.append(int(x))
            if nombres:
                taches[nombres[0]] = (nombres[1], nombres[2:])
    return taches


def afficher_tableau(taches): #Affiche le tableau (même que celui du fichier mais dans le terminal)
    print("Tableau de contraintes :")
    print("Tâche\tDurée\tPrédécesseurs")
    for t in sorted(taches):
        duree, preds = taches[t]
        ligne = str(t) + "\t" + str(duree) + "\t"
        for p in preds:
            ligne = ligne + str(p) + " "
        print(ligne)


def construire_graphe(taches): # Construit le graphe via une matrice n+2 (car il faut ajouté alpha et omega)
    n = len(taches)
    matrice = []
    for i in range(n + 2):
        matrice.append([None] * (n + 2))
    for t in taches:
        duree, preds = taches[t] # Prend les ligne de tache qui est un dictionaire avec en index le numéro de la tache et durée, [prédécesseur]
        if not preds:
            matrice[0][t] = 0   #Si prédécesseur vide on assigne 0
        for p in preds:
            matrice[p][t] = taches[p][0]    #Sinnon on assigne la durrée de p
    for t in taches:
        a_succ = False
        for v in matrice[t]:
            if v is not None:
                a_succ = True   # Une case remplie sur la ligne t donc un arc part de t
        if a_succ == False:
            matrice[t][n + 1] = taches[t][0]    # Pas de successeur donc on relie t à omega avec la durée de t
    return matrice


def afficher_arcs(matrice): # Affiche le graphe sous la forme départ -> arrivée = valeur
    taille = len(matrice)
    arcs = []
    for i in range(taille):
        for j in range(taille):
            if matrice[i][j] is not None:
                arcs.append((i, j, matrice[i][j]))  # Case remplie -> un arc de i vers j
    print("Graphe d'ordonnancement :")
    print(taille, "sommets")
    print(len(arcs), "arcs")
    for i, j, v in arcs:
        print(f"{i} -> {j} = {v}")


def afficher_matrice(matrice): # Affiche la matrice des valeurs avec * quand il n'y a pas d'arc
    taille = len(matrice)
    print("Matrice des valeurs :")
    ligne = "    "
    for j in range(taille):
        ligne = ligne + str(j).rjust(4)    # rjust(4) met chaque nombre sur 4 caractères pour aligner les colonnes
    print(ligne)
    for i in range(taille):
        ligne = str(i).rjust(4)    # Numéro de la ligne au début
        for v in matrice[i]:
            if v is None:
                ligne = ligne + "*".rjust(4)
            else:
                ligne = ligne + str(v).rjust(4)
        print(ligne)


def afficher_liste(texte, liste): # Affiche un texte donnée en entré puis une liste (utile que pour afffiché entrees,sortie)
    ligne = texte
    if not liste:
        ligne = ligne + " Aucun"
    for s in liste:
        ligne = ligne + " " + str(s)
    print(ligne)


def afficher_entrees_sorties(matrice): # Cherche les sommets sans prédécesseur (entrées) et sans successeur (sorties)
    taille = len(matrice)
    entrees = []
    sorties = []
    for s in range(taille):
        a_pred = False
        a_succ = False
        for k in range(taille):
            if matrice[k][s] is not None:
                a_pred = True   # Colonne de s : un arc arrive sur s
            if matrice[s][k] is not None:
                a_succ = True   # Ligne de s : un arc part de s
        if a_pred == False: #Il y'a une entrée
            entrees.append(s)
        if a_succ == False: #il y'a une sortie
            sorties.append(s)
    afficher_liste("Points d'entrée :", entrees)
    afficher_liste("Points de sortie :", sorties)


def verifier_arcs_negatifs(matrice): # Booleen qui verifie si il y'a au moins un arcs négatifs
    for ligne in matrice:
        for v in ligne:
            if v is not None and v < 0:
                print("Il y a au moins un arc négatif")
                return False    # On s'arrête dès le premier arc négatif
    print("Il n'y a pas d'arcs négatifs")
    return True


def calculer_rangs(matrice): # Détecte un circuit et calcule les rangs en supprimant les points d'entrée un par un
    print("Détection de circuit")
    print("Méthode d'élimination des points d'entrée")
    restants = []
    for s in range(len(matrice)):
        restants.append(s)  # Au début tous les sommets sont a tester ou "restant"
    rangs = {}
    rang = 0
    while restants:
        entrees = []
        for s in restants:
            a_pred = False
            for p in restants:
                if matrice[p][s] is not None:
                    a_pred = True   # s a encore un prédécesseur qui n'a pas été supprimé
            if a_pred == False:
                entrees.append(s)
        afficher_liste("Points d'entrée :", entrees)
        if not entrees:
            print("-> Il y a un circuit")   # Il reste des sommets mais plus de point d'entrée donc circuit
            return None
        for s in entrees:
            rangs[s] = rang     # Les points d'entrée de cette itération ont le rang actuel
            restants.remove(s)
        print("Suppression des points d'entrée")
        afficher_liste("Sommets restants :", restants)
        rang = rang + 1
    print("-> Il n'y a pas de circuit")
    return rangs


def afficher_rangs(rangs): # Affiche le rang de chaque sommet
    print("Rangs des sommets :")
    for s in rangs:     # Vu  que rang et trié a sa creation il est deja dans l'ordre
        print(f"Sommet {s} : rang {rangs[s]}")


def calendrier_plus_tot(matrice, rangs):
    taille = len(matrice)
    tot = {}
    for s in rangs:     # Par rang croissant
        tot[s] = 0
        for p in range(taille):
            if matrice[p][s] is not None:
                if tot[p] + matrice[p][s] > tot[s]:
                    tot[s] = tot[p] + matrice[p][s]     # On garde la plus grande valeur
    return tot


def calendrier_plus_tard(matrice, rangs, tot):
    taille = len(matrice)
    tard = {}
    ordre = list(rangs)
    ordre.reverse()     #rang décroissant
    for s in ordre:
        tard[s] = tot[taille - 1]   # On part de la date de la fin du projet
        for j in range(taille):
            if matrice[s][j] is not None:
                if tard[j] - matrice[s][j] < tard[s]:
                    tard[s] = tard[j] - matrice[s][j]   # On garde la plus petite des valeur
    return tard


def calculer_marges(matrice, tot, tard): # Calcule la marge totale et libre pour chaque sommet
    taille = len(matrice)
    totale = {}
    libre = {}

    for s in range(taille):
        totale[s] = tard[s] - tot[s]
        libre[s] = None
        for j in range(taille):
            if matrice[s][j] is not None:
                marge = tot[j] - tot[s] - matrice[s][j]     # Retard possible sans décaler le successeur j
                if libre[s] is None or marge < libre[s]:
                    libre[s] = marge    #la plus petite sur tous les successeurs
        if libre[s] is None:
            libre[s] = 0    # Pas de successeur donc marge libre=0
    return totale, libre


def afficher_calendriers(taches, rangs, tot, tard, totale, libre):
    print("Calendriers :")
    print("Sommet".rjust(7) + "Rang".rjust(6) + "Durée".rjust(7) + "Tôt".rjust(6) + "Tard".rjust(6)
          + "M.totale".rjust(10) + "M.libre".rjust(9))
    for s in rangs:
        if s in taches:
            duree = taches[s][0]
        else:
            duree = 0   # alpha et omega n'ont pas de durée
        print(str(s).rjust(7) + str(rangs[s]).rjust(6) + str(duree).rjust(7) + str(tot[s]).rjust(6)
              + str(tard[s]).rjust(6) + str(totale[s]).rjust(10) + str(libre[s]).rjust(9))
    print("Durée totale du projet :", tot[len(tot) - 1])    # Durée du projet = date au plus tôt de omega


def chemins_critiques(matrice, tot, tard): # Cherche tous les chemins de alpha à omega qui passent par des arcs critiques
    fin = len(matrice) - 1
    chemins = []

    def parcourir(s, chemin):
        if s == fin:
            chemins.append(chemin)  #On est a la fin donc chemin est complet
            return
        for j in range(len(matrice)):
            if matrice[s][j] is not None and tot[j] == tard[j] and tot[s] + matrice[s][j] == tot[j]:
                parcourir(j, chemin + [j])

    parcourir(0, [0])   # On part de alpha
    return chemins


def afficher_chemins_critiques(chemins):
    print("* Chemin(s) critique(s) :")
    for chemin in chemins:
        ligne = str(chemin[0])
        for s in chemin[1:]:
            ligne = ligne + " -> " + str(s)
        print(ligne)
