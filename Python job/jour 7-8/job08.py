def my_sort(liste):
    coups = 0  # Compteur de coups nécessaires
    n = len(liste)
    est_triee = False

    # On répète le processus jusqu'à ce que la liste soit triée
    while not est_triee:
        est_triee = True  # On suppose que la liste est triée
        for i in range(n - 1):
            # Comparer chaque élément avec son voisin
            if liste[i] > liste[i + 1]:
                # Échanger si l'ordre est incorrect
                liste[i], liste[i + 1] = liste[i + 1], liste[i]
                coups += 1  # Incrémenter le compteur de coups
                est_triee = False  # La liste n'était pas encore triée
    # Affichage du résultat
    print(f"Liste triée : {liste}")
    print(f"Nombre total de coups nécessaires : {coups}")
    return liste

# Exemple d'utilisation
my_sort([5, 3, 8, 2, 1])