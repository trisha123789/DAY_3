
#print unique elements of list 

def freq(list):
    dist = {}
    for i in list:
        if i in dist:
            dist[i] +=1
        else:
            dist[i] =1
    for i in dist:
        if dist[i] ==1:
            print(i)
list = [12,4,1,12,6,7,7,4,1,9]
freq(list)
