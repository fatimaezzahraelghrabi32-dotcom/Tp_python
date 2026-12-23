q = int(input("Donner la quantite : "))
p = float(input("Donner le prix : "))

total = q * p
remise = total * 15 / 100
prix = total - remise

print("Prix total :", total)
print("Remise :", remise)
print("Prix a payer :", prix)