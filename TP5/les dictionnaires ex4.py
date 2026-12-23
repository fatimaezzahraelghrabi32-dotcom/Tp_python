patients = { "P001": { "nom": "Ahmed", "age": 25, "temperature": 37.1 }, "P002": {
"nom": "Sara", "age": 30, "temperature": 36.8 }, "P003": { "nom": "Youssef",
"age": 40, "temperature": 37.5 }}
# 1
print(patients)
# 2
print(patients["P002"]["nom"])
# 3
print(patients["P003"]["temperature"])
# 4 Ajouter un patient
patients["P004"] = {
    "nom": "Salma",
    "age": 22,
    "temperature": 36.9
}
# 5 Modifier l'âge de P001
patients["P001"]["age"] = 26
# 6 Moyenne des températures
somme = 0
for p in patients.values():
    somme += p["temperature"]
moyenne = somme / len(patients)
print(moyenne)
# 7 Températures supérieures à 37.0
for id, p in patients.items():
    if p["temperature"] > 37.0:
        print(id, p["nom"])
# 8 Nombre total de patients
print(len(patients))