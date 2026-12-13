number = int(input("Enter a number :"))
count = 1

while number >= 10:
    number = number // 10
    count = count + 1

print("Digit count:", count)