service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}
#1 Afficher les patients du service A
print(service_A)
#2 Afficher les patients du service B.
print(service_B)
#3 Identifier les patients suivis par les deux services.
print(service_A.intersection(service_B))
#4 Identifier les patients suivis uniquement par le service A.
print(service_A.difference(service_B))
#5Identifier les patients suivis uniquement par le service B.
print(service_B.difference(service_A))
#6 Identifier tous les patients suivis par au moins un des deux services
tous=service_A.union(service_B)
print(tous)
#Calculer le nombre total de patients distincts
print(len(tous))




