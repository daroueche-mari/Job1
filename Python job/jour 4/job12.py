def inverser_chaine(chaine):
    chaine_inversee = ''
    for caractere in range(len(chaine) - 1, -1, -1):
        chaine_inversee += chaine[caractere]
    return chaine_inversee

texte = "Bonjour le monde"
texte_inverse = inverser_chaine(texte)
print(texte_inverse)