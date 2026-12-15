number = [8, 6, 0, 5, 1, 2, 5, 3, 0, 7]
target = 0
count = 0

for numbers in number:
    if target == numbers:
        count = count + 1

print(target, "appears", count, "times")