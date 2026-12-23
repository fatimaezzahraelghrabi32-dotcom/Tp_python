constantes = {
    "temperature": 37.2,
    "frequence_cardiaque": 78,
    "frequence_respiratoire": 16,
    "saturation_oxygene": 98
}
# 1
print(constantes)
# 2
print(constantes["temperature"])
# 3
constantes["frequence_cardiaque"] = 82
# 4
constantes["pression_arterielle"] = "120/80"
# 5
for cle, valeur in constantes.items():
    print(cle, valeur)
# 6
valeurs = [v for v in constantes.values()
           if isinstance(v, (int, float))]
print(sum(valeurs) / len(valeurs))
# 7
noms = list(constantes.keys())
print(noms)