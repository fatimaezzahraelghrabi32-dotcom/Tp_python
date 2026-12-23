groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"}
#1. Afficher les compétences communes.
print(groupe_A.intersection(groupe_B))
#2. Afficher les identifiants uniques.
print(groupe_A.difference(groupe_B))
#3. Afficher les compétences propres au groupe B.
print(groupe_B.difference(groupe_A))
#4. Afficher toutes les compétences disponibles.
print(groupe_A.union(groupe_B))
#5. Vérifier si le groupe A possède toutes les compétences du groupe B.
print(groupe_B.issubset(groupe_A))
