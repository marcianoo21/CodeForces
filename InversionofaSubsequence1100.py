def sum_from_diffs(a,b):
    return sum([x for x,y in zip(a,b) if x != y])


t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    
    if a == b:
        print(0)
    elif 1 not in a or 0 not in b:
        print(-1)
    else:
        if sum_from_diffs(a,b) % 2 != 0:
            print(1)
        else:
            print(2)
 