n = int(input())

if n < 0:
    print(False)
else:
    original = n
    reverse = 0
    temp = n

    while temp > 0:
        reverse = reverse * 10 + temp % 10
        temp = temp // 10

    if original == reverse:
        print(True)
    else:
        print(False)