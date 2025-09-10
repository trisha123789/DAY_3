



def freq(str):
    dist = {}
    for i in str:
        if i in dist:
            dist[i] +=1
        else:
            dist[i] =1
    max = 0
    for i in dist.values():
        if i > max:
            max = i
    for (k,v) in dist.items():
        if v == max:
            print(k)
str = input()
freq(str)