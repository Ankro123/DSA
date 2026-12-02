def dupli(n):
    s = set()
    for x in n:
        if x in s:
            return True
        
        s.add(x)
    return False


n = input("Enter a series of numbers seperated by ' '").split(' ')
n = list(map(int, n))

print(dupli(n))