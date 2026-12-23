patient_A=[36.8,37.2,37.0,36.9]
patient_B=[37.1,38.0,37.5,37.3]
#1.fusionner les deux listes
mesures=patient_A+patient_B
print("mesure")
#2.calculer la moyenne des mesures des deux patients
print(sum(mesures)/len(mesures))
#3.trouver la valeur maximale
print(max(mesures))
#4.touver la valeur minimale
print(min(mesures))
#5.afficher les mesures supérieures à 37.5
for m in mesures:
    if m>37.5:
     print(m)
#6.créér une nouvelle liste contenant les mesures des deux patient triés par ordre croissant
mesures.sort()
print(mesures)
