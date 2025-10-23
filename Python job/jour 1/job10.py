montantinitial = 5000
rendementannuel = 40/100
print("le gain annuel est de",montantinitial*rendementannuel)
""" le gain annuel est de 2000 """
nouveaumontant = 10000
nouveautaux = 42/100
print("le nouveau gain annuel est de",nouveaumontant*nouveautaux)
""" le nouveau gain annuel est de 4200 """
nouveaugainannuel = 4200
tauxretraitinvestisseur = 10/100
print("le montant du retrait est de",nouveaugainannuel*tauxretraitinvestisseur)
""" le montant du retrait est de 420"""
gainapresretrait = 3780
tauxchuterendement = 1/100
print("la diminution du rendement est de",gainapresretrait*tauxchuterendement)
""" la diminution du rendement est de 37.8 """
totaldiminutionrendement = 37.8
totalmontantfinal = gainapresretrait - totaldiminutionrendement
print("le gain final est de",totalmontantfinal)
