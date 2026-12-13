numbers=[8,6,0,5,1,2,5,3,0,7]
largest=numbers[0]
for number in numbers:
    if number>largest:
        largest=number
print("Largest number in this list is :",largest)