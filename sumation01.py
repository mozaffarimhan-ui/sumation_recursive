n = int(input())

def sum_numb(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return n + sum_numb(n - 1)

y = sum_numb(n)
print(y)