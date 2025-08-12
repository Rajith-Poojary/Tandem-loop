def get_odd(n):
    for i in range(1, 2 * n, 2):
        print(i, end=' ')

user = int(input("Enter a number: "))
get_odd(user)