
a = float(input("a = "))
b = float(input("b = "))
c = float(input("c = "))

if a == 0:
    print("Ce n'est pas une equation du second degre")

else:
    delta = b*b - 4*a*c

    if delta > 0:
        x1 = (-b - delta**0.5) / (2*a)
        x2 = (-b + delta**0.5) / (2*a)
        print(x1, x2)

    elif delta == 0:
        x = -b / (2*a)
        print(x)

    else:
        print("Pas de solution dans R")
