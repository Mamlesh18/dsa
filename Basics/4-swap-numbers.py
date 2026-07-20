def swap(a:int,b:int) -> tuple[int,int]:
    temp = a
    a = b
    b = temp
    return a,b

a = int(input("Enter a num:"))
b = int(input("Enter a num:"))
print(swap(a,b))