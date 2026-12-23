c = input("une chaine:")
n = ""

for i in c:
    if i != " ":
        n = i.lower() + n

propre = c.replace(" ", "").lower()

if propre == n:
    print("Palindrome")
else:
    print("Pas palindrome")
