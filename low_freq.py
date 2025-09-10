

def freq(str):
    dist = {}
    for i in str:
        if i in dist:
            dist[i] +=1
        else:
            dist[i] =1
    min = 100
    for i in dist.values():
        if i < min:
            min = i
    for (k,v) in dist.items():
        if v == min:
            print(k)
str = input()
freq(str)