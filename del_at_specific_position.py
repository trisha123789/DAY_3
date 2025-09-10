#deleting at a partivular position of a list 
def delete(list):
    n = int(input("enter position to delete"))
    if n <0 and n >len(list):
        print("cannot delete")
        return -1
    else:
        del list[n]

list = [1,3,5,7,9]
delete(list)
print(list)