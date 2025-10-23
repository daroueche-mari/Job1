nom = "ananas"
prixunitaire = 2
quantitéenstock = 10
print(nom, prixunitaire, quantitéenstock)

ajoutarticle = 5
nouveaustock = quantitéenstock + ajoutarticle
print(nouveaustock)

achatclient = 3
stockapresachat = nouveaustock - achatclient
print(stockapresachat)

inflation = 0.10
resultatinflation = prixunitaire * inflation
print(resultatinflation)

prixavecinflation = prixunitaire + resultatinflation
print(prixavecinflation)
print(nom, prixavecinflation, stockapresachat)
