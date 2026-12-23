frequences=[72,75,80,78,85,90,76,82]
#1
print(frequences)
#2
frequences.append(90)
#3
frequences.sort()
print(frequences)
#4
frequences.sort(reverse= True)
print(frequences)
#5
print(frequences.count(80))
#6
print(90 in frequences)
#7
sup80=[f for f in frequences if f>80]
print(sup80)
#8
print(sum(frequences)/len(frequences))

