

def find(a):
    special = 0
    char = 0
    digit = 0
    for  i in a:
        if not i.isalpha() and not i.isdigit():
            special = special +1
        elif ord(i) >= 65 and ord(i) <=90 or ord(i) >= 97 and ord(i) <=122:
            char = char +1
        else:
            digit = digit +1
    print(special)
    print(char)
    print(digit)       


a = input()
find(a)