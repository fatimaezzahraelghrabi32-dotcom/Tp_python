CH = "aaabbcdddde"
i=0
RT=""
while i<len(CH):
    nb=1
    for c in CH[i+1::]:
        if CH [i]!=c:
            break
        nb=nb+1
    RT=RT+CH[i]+str(nb)
    i=i+nb
print(RT)