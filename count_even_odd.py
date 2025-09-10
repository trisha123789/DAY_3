#even and odd count
def count_even_odd(list):
    even = 0
    odd = 0
    for i in list:
        if i %2 ==0:
            even = even +1
        else:
            odd = odd+1
    print("even count ",even)
    print("odd count ",odd)




list = [12,4,2,3,56,7,13,8]
count_even_odd(list)