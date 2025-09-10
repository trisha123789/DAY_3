def freq(n):
    disct ={}
    str1 = ""
    for i in n:
        if i in disct:
            disct[i] +=1
        else:
            disct[i] =1
    for (k,v) in disct.items():
        str1 = str1 + k
        str1 = str1 + str(v)
    print(str1)
        
    
    



string = input()
freq(string)
