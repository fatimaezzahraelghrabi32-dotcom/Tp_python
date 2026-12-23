chaine = input("chaine:")
car = input("caractère:")
c = 0

for ch in chaine:
    if ch == car:
        c = c + 1

print("Nombre d'occurrences:", c)