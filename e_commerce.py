#e_commerce
def add(e_comm):
    n = input("enter the product to add")
    e_comm.append(n)
def remove(e_comm):
    n = int(input("enter product to delete:"))
    del e_comm[n]


def search(e_comm):
    n = input("enter your product:")
    r = e_comm.index(n)
    print("element found at index",r)
    




def display(e_comm):
    print(e_comm)
def freq(e_comm):
    print(len(e_comm))
def sort(e_comm):
    
    e_comm.sort()
    print(e_comm)
    print("sorted successfully")
def clear(e_comm):
    e_comm.clear()
    print(e_comm)

e_comm = []

print("Cart Operations:\n1. Add Product\n2. Remove Product\n3. Search Product\n4. Display Cart\n5. Count Products\n6.sort\n7.clear\n8. Exit")

n = int(input("enter your choice :"))
while n != 8:
    if n ==1:
        add(e_comm)
        print("product added successfully")
    elif n ==2:
        remove(e_comm)
        print("product removed successfully")
    elif n ==3:
        search(e_comm)
    elif n==4:
        display(e_comm)
    elif n==5:
        freq(e_comm)
    elif n==6:
        sort(e_comm)
    elif n ==7:
        clear(e_comm)
    else:
        break
    
    n = int(input("enter your choice :"))
    
    