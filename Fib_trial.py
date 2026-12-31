fib_number = int(input('enter fib # here > '))

fib = [0,1]

a = 0
b = 1
c = 0

for x in range(fib_number):
    if b > a and b > c:
        c = a + b
        fib.append(c)

    elif c >= b and c >= a:
        a = c + b
        fib.append(a)

    elif a > c and a > b:
        b = a + c
        fib.append(b)

print(fib[fib_number-1])