def dessiner_triangle(hauteur):
    for i in range(hauteur):
        espaces = ' ' * (hauteur - i - 1)
        gauche = '/'
        droite = '\\'
        underscore = '_' * (2 * i)
        print(espaces + gauche + underscore + droite)

# Exemple d'utilisation
hauteur = int(input("Entrez la hauteur du triangle : "))
dessiner_triangle(hauteur)