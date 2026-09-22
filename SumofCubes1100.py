import math

t = int(input())

for _ in range(t):
    x = int(input())
    
    boundry = math.ceil(x**(1/3))
    cubes = {i**3 for i in range(1, boundry)}
    result = False
    
    for a in range(1, boundry):
        if x - a**3 in cubes:
            result = True
            break
        
    if result:
        print("YES")
    else:
        print("NO")
