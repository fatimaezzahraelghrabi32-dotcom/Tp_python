n=int(input("un entier:"))
if n==0:
  nb = 1
else:
  nb=0
while n>0:
  n=n//10
  nb=nb+1
print("nombres de chiffres:",nb)