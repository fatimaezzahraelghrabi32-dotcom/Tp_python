equip=["ECG","irm","Scanner","échoghraphi","moniteur multipparamétrique"]
#1.afficher tous les équipement
print(equip)
#2.ajouter un équipement:"Défibrateur".
equip.append("Dédibrateur")
#3.supprimer "scanner"
equip.remove("Scanner")
#4.Vérifier si "ECG"existe dans la liste
print("ECG"in equip)
#5.afficher les équipement dans le nom contient plus de 8 caractère.
for e in equip:
    if len(e) > 8:
     print(e)
#6.afficher le nombre total d'equipements
print(len(equip))
#7.copier la liste dans une nouvelle variable
nouvelle_liste = equip.copy
#8.afficher les deux listes 
print(equip)
print(nouvelle_liste)




