patient={ "Id" : "P001",
    "Nom" : "Ahmed",
    "Age" : "25",
    "Taille" : "1.75 m",
    "Poids" : "70.5 kg",
    "groupe_sanguin":"O+" 
    }
#1. Afficher le dictionnaire complet.
print(patient)
#2.Afficher le nom du patient.
print(patient["Nom"])
#3. Afficher son âge.
print(patient["Age"])
#4.Afficher son groupe sanguin.
print(patient["groupe_sanguin"])
#5. Modifier son poids à 72.0
patient["poids"]=72.0
#6.Ajouter une clé "sexe" avec la valeur "M".
patient["sexe"]= "M"
#7.Supprimer la clé "taille".
print(patient.keys())
#8.Afficher toutes les clés.
print(patient.values())
