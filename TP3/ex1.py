
N = int(input("Donner N : "))
S = 0
i = 1
if N > 0:
    while i <= N:
        S = S + 1/i
        i = i + 1

    print("S =", S)
else:
    print("N doit etre positif")
