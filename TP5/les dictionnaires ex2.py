equipements ={
    "ECG001": "Fonctionnel",
    "IRM001": "En maintenance",
    "SCN001": "Fonctionnel",
    "ECH001": "Hors service",
    }
# 1
print(equipements)
# 2
print(equipements["IRM001"])
# 3
equipements["DEF001"] = "Fonctionnel"
# 4
equipements["ECH001"] = "En maintenance"
# 5
del equipements["SCN001"]
# 6
for cle, valeur in equipements.items():
    if valeur == "Fonctionnel":
        print(cle)
# 7
print(len(equipements))
# 8
compteur = 0
for valeur in equipements.values():
    if valeur == "Fonctionnel":
        compteur += 1
print(compteur)