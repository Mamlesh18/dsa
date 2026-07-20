def positiveorneg(number: int) -> int:
    if number == 0:
        return 0
    elif number < 0:
        return -1
    else:
        return 1
    
number = int(input("Enter a num:"))
print(positiveorneg(number))