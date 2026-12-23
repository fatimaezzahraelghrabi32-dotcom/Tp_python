ch = input("Donner une chaine : ")
mot = input("Donner un mot : ")

for i in range(len(ch)):
    if ch[i:i+len(mot)] == mot:
        print("Mot trouve a la position", i)
        break
else:
    print("Mot non trouve")
