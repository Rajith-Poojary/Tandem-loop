def get_count(numbers, divisors):
    out = {}
    for i in divisors:
        count = 0
        for j in numbers:
            if j % i == 0:
                count += 1
        out[i] = count
    print(out)

nums = [1, 2, 8, 9, 12, 46, 76, 82, 15, 20, 30]
divs = [1, 2, 3, 4, 5, 6, 7, 8, 9]
get_count(nums,divs)