#display second largest
def second(list):
    max = list[0]
    for i in list:
        if i > max:
            max = i
    sec_max = -1
    for j in  list:
        if j >sec_max and j != max:
            sec_max = j
    print(sec_max)
list = [12,54,23,45,6,8]
second(list)