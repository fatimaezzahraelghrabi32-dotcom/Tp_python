temperatures=[36,37.1,37.5,38.2,37.9,37.9]
#1.afficher les listes des temperatures
print(temperatures)
#2.afficher la première et la dernière température 
print(temperatures[0])
print(temperatures[5])
#3.afficher la température enrigistrer a la troisième heure.
print(temperatures[2])
#4.ajouter une nouvelle temperaturespar 37.2
temperatures.append(37.2)
#5.modifier la deuxième temperatures par37.0
temperatures[2]=37.0
#6.supprimer la temperature 38.2
temperatures.remove(38.2)
#7.afficher le nombre de temperetures enrigistées
print(len(temperatures))
#8.calculer la température moyenne.
print(sum(temperatures)/len(temperatures))
#afficher la température maximale et minimale
print(max(temperatures))
print(min(temperatures))
#afficher les temperatures supérieures à 37.5°C
for i in temperatures:
    if i>37.5:
        print(i)



