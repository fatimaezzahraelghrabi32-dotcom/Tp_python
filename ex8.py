x = int(input("Saisir x : "))
y = int(input("Saisir y : "))

print("Somme =", x + y)
print("Différence =", x - y)
print("Produit =", x * y)

if y != 0:
    print("Quotient =", x / y)
    print("Reste =", x % y)
else:
    print("Division impossible par zéro")