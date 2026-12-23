n=int(input("entrer un entier:"))
s=0
for c in str(n):
    p=1
    for i in range (1,int(c)+1 ):
        p=p*i
    s=s+p
print(s)