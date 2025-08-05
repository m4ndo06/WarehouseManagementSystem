def count_zeroes(n):
    zero_count = 0
    while n > 0:
        n // 2
        if n // 2 == 0:
            zero_count += 1
    return zero_count

print(count_zeroes(18))