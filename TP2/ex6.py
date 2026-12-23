A = int(input("Donner A : "))
B = int(input("Donner B : "))

if A > 0 and B > 0:
    if A % B == 0:
        print("A est divisible par B")
    else:
        print("A n'est pas divisible par B")
else:
    print("Donner deux entiers positifs")