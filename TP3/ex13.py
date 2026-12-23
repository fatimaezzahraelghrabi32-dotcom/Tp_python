ch = input("Donner une chaine : ")
res = ""
for i in ch:
    if i not in res:
        res = res + i

print(res)