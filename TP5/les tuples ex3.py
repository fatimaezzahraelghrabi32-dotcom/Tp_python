appareil_1=(72,75,78,80) 
appareil_2=(74,76,79,82)
#1
print(appareil_1==appareil_2)
#2
appareil_3 = appareil_1+appareil_2
print(appareil_3)
#3
print("appareil_1")
print("appareil_2")
#4
moyenne1=sum(appareil_1)/len(appareil_1)
moyenne2=sum(appareil_2)/len(appareil_2)
print(moyenne1)
print(moyenne2)
#5
if moyenne1 > moyenne2:
    print(appareil_1)
else:
    print(appareil_2)