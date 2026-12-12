def twoSum(n, target):
    temps = {}
    for i, x in enumerate(n):
        temp = target - x
        if temp in temps:
            return [temps[temp], i]
        temps[x] = i
    return [None]


n = input("Enter a series of numbers seperated by ' '\n").split(' ')
t = int(input("Enter Target Value\n"))
n = list(map(int, n))

print(twoSum(n,t))


