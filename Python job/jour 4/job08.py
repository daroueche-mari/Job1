def un_programme(type,saison):
    if type == "fruits" and saison == "hiver":
        print("orange,mandarine et kiwi")
    elif type == "fruits" and saison == "été":
        print("poire,fraise,cassis")
    elif type == "légume" and saison == "hiver":
        print("carotte,topinambour,endive")
    elif type == "légume" and saison == "été":
        print("artichaut,aubergine,navet")

un_programme("fruits","hiver")    
un_programme("fruits","été")  
un_programme("légume","hiver")  
un_programme("légume","été")      
 
