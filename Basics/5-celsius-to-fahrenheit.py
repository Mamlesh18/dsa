def ctof(c: float) -> float:
    f = (c * 9/5) + 32
    return f

c = float(input("enter f:"))
print(ctof(c))