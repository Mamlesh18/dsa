def even(number:int)->int:
    if number%2==0:
        return 1
    else:
        return 0

number = int(input("Enter a num:"))
print(even(number))