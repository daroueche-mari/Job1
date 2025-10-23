def cesar(message, decalage):
    resultat = ''
    for caractere in message:
        if caractere.isalpha():
            base = ord('A') if caractere.isupper() else ord('a')
            # Décalage circulaire dans l'alphabet
            nouvelle_lettre = chr((ord(caractere) - base + decalage) % 26 + base)
            resultat += nouvelle_lettre
        else:
            # On garde les caractères non alphabétiques tels quels
            resultat += caractere
    return resultat

# Exemple d'utilisation
message = input("Entrez le message à chiffrer : ")
decalage = int(input("Entrez le décalage : "))
print("Message chiffré :", cesar(message, decalage))