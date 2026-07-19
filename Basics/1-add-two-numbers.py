import sys


def add(a: int,b: int) -> int: 
    total = a + b
    return total

def sub(a: int,b: int) -> int:
    total = a - b
    return total

def mul(a:int, b:int) -> int:
    total = a * b
    return total

def div(a:int, b:int) -> float:
    total = a/b
    return total

a = int(input("Enter the 1st Number"))
b = int(input("Enter the 2nd Number"))
print(add(a,b))
print(sub(a,b))
print(mul(a,b))
print(div(a,b))
