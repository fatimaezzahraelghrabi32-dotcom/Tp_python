resultat=("ECG001","Patient A",78,"Normal")
#1
id,nom,fréquence,etat=resultat
#2
print(id)
print(nom)
print(fréquence)
print(etat)
#3
id,fréquence=fréquence,id
#4
new=(id,fréquence,etat)
print(new)
date=("26/11/2026")
final= new + (date,)
print(final)