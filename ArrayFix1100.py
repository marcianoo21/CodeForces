t = int(input())


def split_int(liczba):
    return [int(cyfra) for cyfra in str(liczba)]


def is_non_descending(lista):
    for i in range(1, len(lista)):
        if lista[i] < lista[i - 1]:
            return False
    return True


def can_make_non_descending(a):
    new_a = []

    for liczba in a:
        cyfry = split_int(liczba)

        if (
            len(cyfry) > 1
            and is_non_descending(cyfry)
            and (not new_a or new_a[-1] <= cyfry[0])
        ):
            new_a.extend(cyfry)
        elif not new_a or new_a[-1] <= liczba:
            new_a.append(liczba)
        else:
            return False

    return is_non_descending(new_a)


for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    if can_make_non_descending(a):
        print("YES")
    else:
        print("NO")