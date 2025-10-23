def distance_parcourue_par_semaine(nb_marches, hauteur_marche_cm):
    # Convertir la hauteur d'une marche en mètres
    hauteur_marche_m = hauteur_marche_cm / 100

    # Distance pour un aller-retour (descente + montée)
    distance_aller_retour = nb_marches * hauteur_marche_m * 2

    # Nombre total d'aller-retours par semaine
    total_aller_retours = 5 * 7  # 5 fois par jour pendant 7 jours

    # Distance totale parcourue
    distance_totale = distance_aller_retour * total_aller_retours

    # Affichage du résultat avec 2 décimales
    print(f"Pour {nb_marches} marches de {hauteur_marche_cm} cm, le gardien parcourt {distance_totale:.2f} m par semaine.")

# Exemple d'utilisation
distance_parcourue_par_semaine(15, 18)