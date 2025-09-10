#dynamically at run time adding elements
def add(list):
    n = int(input("enter -1 to exit"))
    while n != -1:
        g = int(input("enter an element"))
        list.append(g)
        n = int(input("enter -1 to exit"))
    
list = []
list.append(8)
print(list)
add(list)
print(list)