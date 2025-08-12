def get_odd(n):
    count = n if n % 2 == 1 else n - 1
    for i in range(1, 2 * count, 2):
        print(i, end=' ')

num = int(input("Enter a number: "))
get_odd(num)