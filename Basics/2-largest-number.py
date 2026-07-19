def larges(array: list[int]) -> int:
    if len(array)<0:
        return -1
    if len(array)==1:
        return array[0]
    large = array[0]
    i = 1
    while i < len(array):
        if large < array[i]:
            large = array[i]
        i+=1
    return large

large = list(map(int,input("array: ").split(',')))
print(larges(large))
