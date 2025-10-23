L = [8, 24, 27, 48, 2,16, 9, 7, 84, 91]
long = len(L)

sommepair = 0

#somme des valeurs paires de L
for i in range(long):
    if L[i] %2 == 0:
        sommepair = sommepair + L[i]
        print("Sommes des valeurs pair est de:", sommepair)
        
