def leap(year: int) -> int:
    if year % 4 == 0 and year % 100!=0 or year % 400 == 0:
        return 1
    else:
        return -1
    
leaps = int(input("leap"))
print(leap(leaps))