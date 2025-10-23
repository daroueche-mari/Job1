a = [10, 5, 6, 9, 7]
n = len(a)

for i in range(n):
    for j in range(0, n - i - 1):
        if a[j] > a[j + 1]:  
            a[j], a[j + 1] = a[j + 1], a[j]

print(a)

# Bubble Sort

# Le tri à bulles est un algorithme de tri simple basé sur la comparaison. 
# Il fonctionne en intervertissant les éléments adjacents s'ils sont dans le mauvais ordre.
# Dans ce cas, il vérifie si l'élément de gauche est plus petit que celui de droite et les intervertit pour trier par ordre décroissant.

# Bubble Sort échange à plusieurs reprises les éléments adjacents pour pousser les plus grands vers l'avant.
# Le processus continue jusqu’à ce que la liste soit triée.

