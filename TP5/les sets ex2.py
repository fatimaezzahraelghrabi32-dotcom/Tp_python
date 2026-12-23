ID = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005", "EQ003"]
#1.Convertir la liste en ensemble.
ensembles=set(ID)
#2.Afficher les identifiants uniques.
print(ensembles)
#3 déterminer le nombre d'identifiants uniques.
print(len(ensembles))
#4. Comparer le nombre d'éléments de la liste avec celui de l'ensembl
print(set(ID))
print(ensembles)
#5. Identifier les identifiants apparaissant plusieurs fois.
for x in ensembles:
    if ID.count(x)>1:
        print(x)