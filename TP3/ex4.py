n=int(input("un entier naturel:"))
while n<=0:
    int(input("un entier est positif:"))
s=0
for i in range(1,n+1):
 if n%i==0:
    s=s+i
if s==0:
   print(n,"un nbr parfait")
else:
   print(n,"n'est pas parfait")
