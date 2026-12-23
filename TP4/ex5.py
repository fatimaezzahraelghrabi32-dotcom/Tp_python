N = int(input("Donner N : "))
S = 0
C = len(str(N))
for i in str(N):
    S = S + int(i)**C
if S == N:
    print("Armstrong")
else:
    print("Pas Armstrong")
