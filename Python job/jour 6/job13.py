L = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]

new_list = [] 
for i in L : 
    if i not in new_list: 
        new_list.append(i) 

print(new_list)

# Nous pouvons utiliser « not in » sur la liste pour trouver les doublons. 
# Nous créons une nouvelle liste et n’insérons que ceux qui ne le sont pas déjà.
