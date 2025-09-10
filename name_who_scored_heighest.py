



t1 = (["trisha",99],["leena",89],["mia",99])
max = t1[0][1]
for i,j in t1:
    if j > max:
        max = j
for i,j in t1:
    if j == max:
        print(i)